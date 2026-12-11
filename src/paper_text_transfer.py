"""Check that the LaTeX text of the paper is the author's text: paper/sections/*.tex against the Markdown export of the
author's Google Doc (paper/source/*.md); or against the LaTeX of an earlier revision.

  python -m src.paper_text_transfer [paper/source/<file>.md]   -> paper/TEXT_TRANSFER.md; exit 1 on an unexpected
                                                                  difference
  python -m src.paper_text_transfer --against <git rev>        -> paper/TEXT_CHANGES.md: the paper now against paper/
                                                                  of that revision (extracted and built in a temporary
                                                                  directory for its \\ref numbers). Insensitive to moves:
                                                                  sentences are matched wherever they stand; every other
                                                                  difference must be one of CHANGES (exit 1 otherwise).
                                                                  Also lists the changes of refs.bib.

Both sides are reduced to plain text and compared sentence by sentence, part by part (title, abstract, index terms,
each section and subsection, table and figure captions, table cells, footnotes):
- LaTeX: comments dropped; \\numsrc{key}{value} -> value; \\cite{a,b} -> [a, b] (keys); \\ref{x} -> the number LaTeX
  printed (paper/main.aux, so build first); \\footnote{x} -> a separate part; \\emph, \\texttt, \\mathrm -> their text;
  $ dropped, a minus in math -> "−"; ``'' -> quotes; --- and -- -> em and en dash; \\, and ~ -> space;
  \\TODO{x} -> [TODO: x]; accents (\\c{c}, \\~a) -> letters.
- Markdown: escapes (\\[, \\+, \\=, \\.) and emphasis markers dropped; [n], [m] -> [key_n, key_m], where key_n is the
  bibliography entry whose title is the title of reference [n] of the document's own list.
- Both: quotes made straight, every kind of space -> one space.
Allowed differences (exceptions agreed with the author) are listed in ALLOWED; any other difference is an error.
"""
from __future__ import annotations

import collections
import difflib
import io
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import unicodedata
from pathlib import Path

from src.common import ROOT
from src.paper_check import brace_end

PAPER = ROOT / "paper"
# (part, text in the document, text in LaTeX, label): differences agreed with the author. Text as reduced (see above).
# Item 7 of the IEEE DG 2027 task (2026-12-10, final fields): the author block, the repository URL and no TODO are set
# in LaTeX; the author's copy of the document of 2026-12-10 still has the placeholders. Formatting (the conference
# header above the title) is not compared at all.
ALLOWED: list[tuple[str, str, str, str]] = [
    ("Authors", "[TODO: authors — 1st author: given name surname, dept., Astana IT University, Astana, Kazakhstan, "
                "email, ORCID; 2nd author: the same]",
     "Kirill Selivankin, Assel Yerbolova School of Artificial Intelligence and Data Science Astana IT University "
     "Astana, Kazakhstan 263063@astanait.edu.kz, a.yerbolova@astanait.edu.kz",
     "п. 7, авторы; ф2, один блок с общей аффилиацией"),
    ("III. Methods / C. Evaluation Protocol",
     "The project repository contains the analysis code, protocols committed before the corresponding analyses, "
     "reports, and feature tables. [TODO: repository URL, anonymized if the review is double-blind]",
     "The project repository contains the analysis code, protocols committed before the corresponding analyses, "
     "reports, and feature tables: https://github.com/Kiruha667/agent-completion-veracity.", "п. 7, URL репозитория"),
    ("Acknowledgment", "[TODO: align with the conference AI policy]", "", "п. 7, пометка о политике ИИ удалена"),
]

# (item, in the document, in LaTeX): spelling set by the template (formatting task of 2026-12-11, item ф1; DG 2027
# Common Mistakes: the prefix "non" takes no hyphen). Applied to the document, and to an earlier revision of the
# LaTeX, before the comparison; every sentence or table cell it changes is listed in the report.
FORMAT: list[tuple[str, str, str]] = [
    ("ф1", "non-empty", "nonempty"),
]

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]


def fmt(s: str, used: list) -> str:
    """s with the FORMAT spellings; (item, before, after, s) appended to used for each rule that changed s."""
    for item, a, b in FORMAT:
        if a in s:
            used.append((item, a, b, s))
            s = s.replace(a, b)
    return s


def fmt_report(used: list) -> list[str]:
    out = ["## Замены оформления (до сравнения)", ""]
    for item, a, b in FORMAT:
        hits = [s for i, _, _, s in used if i == item]
        out.append(f"- **{item}: «{a}» → «{b}»** — предложений и ячеек: {len(hits)}")
        out += [f"  - «{s}»" for s in hits]
    return out + [""]


# ---------------------------------------------------------------- common normalisation
def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s)
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("\u00a0", " "), ("\u2009", " "), ("\u202f", " "),
                 ("\u2002", " "), ("\u2003", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def sentences(par: str) -> list[str]:
    par = norm(par)
    return [s for s in re.split(r"(?<=[.?!])\s+(?=[A-Z(\"\[])", par) if s] if par else []


# ---------------------------------------------------------------- bibliography
def bib_titles(bib: Path) -> dict[str, str]:
    out, text = {}, bib.read_text(encoding="utf-8")
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,", text):
        key, start = m.group(1), m.end()
        nxt = re.search(r"\n@\w+\s*\{", text[start:])
        body = text[start:start + nxt.start()] if nxt else text[start:]
        t = re.search(r"\btitle\s*=\s*\{", body)
        if t:
            j = brace_end(body, t.end() - 1)
            out[key] = body[t.end():j - 1]
    return out


def title_key(s: str) -> str:
    s = s.replace("{$R^2$}", "R2").replace("$R^2$", "R2").replace("²", "2")
    s = re.sub(r"\\[a-zA-Z]+|[{}]", "", s)
    return re.sub(r"[^0-9a-z]", "", unicodedata.normalize("NFKD", s).lower())


def bbl_order(bbl: Path) -> list[str]:
    return re.findall(r"\\bibitem\{([^}]+)\}", bbl.read_text(encoding="utf-8")) if bbl.exists() else []


# ---------------------------------------------------------------- the document (Markdown)
def md_unescape(s: str) -> str:
    s = re.sub(r"\\([\\`*_{}\[\]()#+\-.!=|~<>:])", r"\1", s)
    return s.replace("*", "")


def parse_md(path: Path) -> tuple[dict[str, list], dict[int, str], list[str]]:
    """part -> list of ('par', text) / ('caption', label, text) / ('table', label, rows); reference titles; footnotes.
    Two export layouts of Google Docs: sections as '# **I. ...**' and subsections as '## *A. ...*' (diss1), or the
    title as '# **...**', sections as '## **I. ...**', subsections as '### **A. ...**', list items as '> * ', a
    footnote as a paragraph '1 text' with the mark '1' glued after the punctuation in the text (the copy of
    2026-12-10). Lines above the title (the conference header, set in main.tex) are layout and are skipped."""
    lines = [re.sub(r"^>\s?", "", ln) for ln in path.read_text(encoding="utf-8").splitlines()]
    # footnotes of the second layout: '1 The structure analysis ...' (outside the references and tables)
    in_refs, plain_notes = False, {}
    for ln in lines:
        if re.match(r"^#+\s+\*\*References\*\*", ln):
            in_refs = True
        m = re.match(r"^(\d{1,2}) (\S.*)$", ln.rstrip())
        if m and not in_refs:
            plain_notes[m.group(1)] = m.group(2)
    parts: dict[str, list] = {}
    refs: dict[int, str] = {}
    notes: list[str] = []
    cur, sub = "Title", None
    table_label, rows = None, []
    seen_title = False

    def add(item):
        parts.setdefault(cur if sub is None else f"{cur} / {sub}", []).append(item)

    def flush_table():
        nonlocal rows
        if rows:
            add(("table", table_label, rows))
            rows = []

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("[image") or line.startswith("![]"):
            continue
        if line.startswith("|"):
            cells = [md_unescape(c).strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
                continue
            rows.append([norm(c) for c in cells])
            continue
        flush_table()
        if not line.strip():
            continue
        m = re.match(r"^\[\^(\d+)\]:\s*(.*)$", line)
        if m:
            notes.append(md_unescape(m.group(2)))
            continue
        m = re.match(r"^(\d{1,2}) (\S.*)$", line)
        if m and cur != "References" and m.group(1) in plain_notes:
            notes.append(md_unescape(m.group(2)))
            continue
        h1 = re.match(r"^#\s+\*\*(.+?)\*\*\s*$", line)
        hsec = re.match(r"^##\s+\*\*(.+?)\*\*\s*$", line)
        hsub = re.match(r"^###\s+\*\*(.+?)\*\*\s*$", line) or re.match(r"^##\s+\*(?!\*)(.+?)\*\s*$", line)
        if not seen_title and not h1:
            continue                                                # the conference header above the title
        if h1 or hsec:
            title = norm(md_unescape((h1 or hsec).group(1)))
            if not seen_title:
                parts["Title"] = [("par", title)]
                cur, seen_title = "Front", True
                continue
            cur, sub = title, None
            continue
        if hsub:
            sub = norm(md_unescape(hsub.group(1)))
            continue
        if cur == "References":
            r = re.match(r"^\\\[(\d+)\\\]\s*(.*)$", line)
            if r:
                t = re.search(r"“(.+?),”", r.group(2)) or re.search(r"“(.+?)”", r.group(2))
                refs[int(r.group(1))] = t.group(1) if t else r.group(2)
            continue
        text = md_unescape(re.sub(r"\[\^\d+\]", "", line))          # footnote marks: notes are a part of their own
        for mark in plain_notes:                                    # second layout: '... answers.1 On the 595 ...'
            text = re.sub(r"(?<=[.,;:)])" + mark + r"(?=\s|$)", "", text)
        cap = re.match(r"^(TABLE [IVX]+|Fig\. \d+)\.\s*(.*)$", text)
        if cap:
            table_label = cap.group(1)
            add(("caption", cap.group(1), cap.group(2)))
            continue
        ab = re.match(r"^Abstract—(.*)$", text)
        it = re.match(r"^(?:Index Terms|Keywords)—(.*)$", text)
        if ab:
            parts.setdefault("Abstract", []).append(("par", ab.group(1)))
            continue
        if it:
            parts.setdefault("Index Terms", []).append(("par", it.group(1)))
            continue
        if text.startswith("[TODO: authors"):
            parts.setdefault("Authors", []).append(("par", text))
            continue
        if re.match(r"^\* ", line):
            text = md_unescape(line[2:])
        add(("par", text))
    flush_table()
    return parts, refs, notes


def md_cites(s: str, num2key: dict[int, str]) -> str:
    def rep(m):
        nums = [int(x) for x in re.findall(r"\d+", m.group(0))]
        return "[" + ", ".join(num2key.get(n, f"?{n}") for n in nums) + "]"
    return re.sub(r"\[\d+\](?:,\s*\[\d+\])*", rep, s)


# ---------------------------------------------------------------- the paper (LaTeX)
def strip_comments(t: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in t.splitlines())


def aux_labels(aux: Path) -> dict[str, str]:
    out = {}
    if aux.exists():
        text = aux.read_text(encoding="utf-8")
        for m in re.finditer(r"\\newlabel\{([^}]+)\}\{(?=\{)", text):
            value = text[m.end() + 1:brace_end(text, m.end()) - 1]           # nested braces: \mbox {IV-A}
            out[m.group(1)] = re.sub(r"\\mbox\s*\{([^{}]*)\}", r"\1", value).strip()
    return out


class Tex:
    def __init__(self, labels: dict[str, str], key_order: dict[str, int]):
        self.labels, self.key_order, self.notes = labels, key_order, []

    def arg(self, s: str, i: int) -> tuple[str, int]:
        while i < len(s) and s[i] in " \t\n":
            i += 1
        if i < len(s) and s[i] == "[":
            i = s.index("]", i) + 1
        j = brace_end(s, i)
        return s[i + 1:j - 1], j

    def math(self, s: str) -> str:
        s = s.replace("\\,", " ").replace("\\;", " ").replace("\\%", "%").replace("\\tau", "τ").replace("-", "−")
        s = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", s)
        return s.replace("{", "").replace("}", "")

    def text(self, s: str) -> str:
        out, i = [], 0
        while i < len(s):
            c = s[i]
            if c == "$":
                j = s.index("$", i + 1)
                out.append(self.math(s[i + 1:j]))
                i = j + 1
            elif c == "\\":
                m = re.match(r"\\([a-zA-Z]+)\*?|\\(.)", s[i:])
                name = m.group(1) or m.group(2)
                i += m.end()
                if name == "numsrc":
                    _, i = self.arg(s, i)
                    v, i = self.arg(s, i)
                    out.append(self.text(v))
                elif name in ("cite",):
                    v, i = self.arg(s, i)
                    keys = sorted((k.strip() for k in v.split(",")), key=lambda k: self.key_order.get(k, 999))
                    out.append("[" + ", ".join(keys) + "]")
                elif name == "ref":
                    v, i = self.arg(s, i)
                    out.append(self.labels.get(v, f"??{v}"))
                elif name == "footnote":
                    v, i = self.arg(s, i)
                    self.notes.append(self.text(v))
                elif name in ("emph", "texttt", "textbf", "textit", "mathrm"):
                    v, i = self.arg(s, i)
                    out.append(self.text(v))
                elif name == "TODO":
                    v, i = self.arg(s, i)
                    out.append(f"[TODO: {self.text(v)}]")
                elif name == "textquotesingle":
                    out.append("'")
                elif name == "c":
                    v, i = self.arg(s, i)
                    out.append(unicodedata.normalize("NFC", v + "\u0327"))
                elif name == "~":
                    out.append(unicodedata.normalize("NFC", s[i] + "\u0303"))
                    i += 1
                elif name in (",", ";"):
                    out.append(" ")
                elif name in ("%", "&", "#", "_"):
                    out.append(name)
                elif name in ("label",):
                    _, i = self.arg(s, i)
                # other commands (\centering, \small, ...) print nothing
            elif s.startswith("---", i):
                out.append("—")
                i += 3
            elif s.startswith("--", i):
                out.append("–")
                i += 2
            elif s.startswith("``", i) or s.startswith("''", i):
                out.append('"')
                i += 2
            elif c == "`":
                out.append("'")
                i += 1
            elif c == "~":
                out.append(" ")
                i += 1
            elif c in "{}":
                i += 1
            else:
                out.append(c)
                i += 1
        return "".join(out)


def env_blocks(s: str, env: str) -> list[tuple[int, int, str]]:
    out = []
    for m in re.finditer(r"\\begin\{" + re.escape(env) + r"\}", s):
        e = s.index("\\end{" + env + "}", m.end())
        out.append((m.start(), e + len("\\end{" + env + "}"), s[m.end():e]))
    return out


def tex_table_rows(body: str, tx: Tex) -> list[list[str]]:
    body = re.sub(r"^\{[^\n]*\}", "", body.lstrip())          # column spec
    body = re.sub(r"^\{[^\n]*\}", "", body.lstrip())          # second argument of tabular*
    rows = []
    for row in re.split(r"\\\\", body):
        row = re.sub(r"\\(toprule|midrule|bottomrule)", "", row).strip()
        while row.startswith("\\noalign"):                       # a group heading spanning the table, no \\ after it
            j = brace_end(row, row.index("{"))
            head = re.sub(r"^\\hbox\{\\strut(.*)\}$", r"\1", row[len("\\noalign") + 1:j - 1].strip(), flags=re.S)
            rows.append([norm(tx.text(head)), ""])
            row = row[j:].strip()
        if row:
            rows.append([norm(tx.text(c)) for c in row.split("&")])
    return rows


def parse_tex(labels: dict[str, str], key_order: dict[str, int],
              paper: Path = PAPER) -> tuple[dict[str, list], list[str]]:
    main = (paper / "main.tex").read_text(encoding="utf-8")
    files = re.findall(r"^\\input\{([^}]+)\}", main, flags=re.M)
    src = "\n\n".join(strip_comments((paper / f"{f}.tex").read_text(encoding="utf-8").replace("\r\n", "\n"))
                      for f in files)
    tx = Tex(labels, key_order)
    parts: dict[str, list] = {}
    # front matter
    t, _ = tx.arg(src, src.index("\\title") + len("\\title"))
    parts["Title"] = [("par", tx.text(t))]
    a, _ = tx.arg(src, src.index("\\author") + len("\\author"))
    parts["Authors"] = [("par", tx.text(a))]
    parts["Abstract"] = [("par", tx.text(b)) for _, _, b in env_blocks(src, "abstract")]
    parts["Index Terms"] = [("par", tx.text(b)) for _, _, b in env_blocks(src, "IEEEkeywords")]
    body = src[src.index("\\end{IEEEkeywords}") + len("\\end{IEEEkeywords}"):]
    n_sec, n_sub = 0, 0
    cur = None
    for chunk in re.split(r"(\\(?:sub)?section\*?\{[^}]*\})", body):
        h = re.match(r"\\(sub)?section(\*?)\{([^}]*)\}", chunk)
        if h:
            if h.group(1):
                n_sub += 1
                cur = f"{cur.split(' / ')[0]} / {'ABCDEFGH'[n_sub - 1]}. {h.group(3)}"
            elif h.group(2):
                cur, n_sub = h.group(3), 0
            else:
                n_sec += 1
                cur, n_sub = f"{ROMAN[n_sec - 1]}. {h.group(3)}", 0
            continue
        if cur is None:
            continue
        items = []
        for env in ("table*", "table", "figure*", "figure"):
            for s0, s1, b in env_blocks(chunk, env):
                lab = re.search(r"\\label\{([^}]+)\}", b)
                num = labels.get(lab.group(1), "?") if lab else "?"
                name = f"TABLE {num}" if env.startswith("table") else f"Fig. {num}"
                c = b.index("\\caption")
                cap, _ = tx.arg(b, c + len("\\caption"))
                items.append((s0, ("caption", name, tx.text(cap))))
                for tab in ("tabular*", "tabular"):
                    for _, _, tb in env_blocks(b, tab):
                        items.append((s0 + 1, ("table", name, tex_table_rows(tb, tx))))
                        break
                chunk = chunk[:s0] + " " * (s1 - s0) + chunk[s1:]
        chunk = chunk.replace("\\begin{itemize}", "\n\n").replace("\\end{itemize}", "\n\n")
        chunk = re.sub(r"\\label\{[^}]*\}", "", chunk)
        pos = 0
        for par in re.split(r"\n\s*\n|\\item\s", chunk):
            k = chunk.find(par, pos)
            pos = k + len(par)
            if par.strip():
                items.append((k, ("par", tx.text(par))))
        parts[cur] = [it for _, it in sorted(items, key=lambda x: x[0])]
    return parts, tx.notes


# ---------------------------------------------------------------- comparison
def flat(items: list, num2key: dict[int, str] | None) -> tuple[list[str], list[tuple[str, list[list[str]]]]]:
    sents, tables = [], []
    for it in items:
        if it[0] == "par":
            t = md_cites(it[1], num2key) if num2key is not None else it[1]
            sents += sentences(t)
        elif it[0] == "caption":
            t = md_cites(it[2], num2key) if num2key is not None else it[2]
            sents += [f"[{it[1]}] " + s for s in sentences(t)]
        else:
            tables.append((it[1], [[norm(c) for c in r if c is not None] for r in it[2]]))
    return sents, tables


def diff(a: list[str], b: list[str]) -> list[tuple[list[str], list[str]]]:
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op != "equal":
            out.append((a[i1:i2], b[j1:j2]))
    return out


# ---------------------------------------------------------------- against an earlier revision of the LaTeX
# (item of the task, label, sentences before, sentences now): the changes made on purpose, text as reduced (see the
# module docstring; headings as "§ <title>", captions as "[TABLE I] <sentence>"). Items: the IEEE DG 2027 task of
# 2026-12-10 - 1 layout, 2 title, 3 abstract and the M+S sentence, 4 abbreviations, 5 structure; 7 final fields
# (authors, repository URL, no TODO left), the same day. Task of 2026-12-11: 11.12/1 - the author's edits in
# paper/source/doc_copy_2026-12-11.md.
CHANGES: list[tuple[str, str, list[str], list[str]]] = [
    ("1, 7; ф2", "авторы: блок шаблона, заполнен (без ORCID); один блок с общей аффилиацией", ["[TODO: authors]"],
     ["Kirill Selivankin, Assel Yerbolova School of Artificial Intelligence and Data Science Astana IT University "
      "Astana, Kazakhstan 263063@astanait.edu.kz, a.yerbolova@astanait.edu.kz"]),
    ("7", "доступность данных и кода: URL репозитория вместо TODO",
     ["The project repository contains the analysis code, protocols committed before the corresponding analyses, "
      "reports, and feature tables.", "[TODO: repository URL, anonymized if the review is double-blind]"],
     ["The project repository contains the analysis code, protocols committed before the corresponding analyses, "
      "reports, and feature tables: https://github.com/Kiruha667/agent-completion-veracity."]),
    ("7", "благодарность: удалена пометка о политике ИИ", ["[TODO: align with the conference AI policy]"], []),
    ("1", "ключевые слова через точку с запятой (Keywords вместо Index Terms)",
     ["Coding agents, trajectories, triage, self-assessment, transfer"],
     ["coding agents; trajectories; triage; self-assessment; transfer"]),
    ("2; 11.12/1", "название без символов; затем название из документа автора",
     ["Can We Trust 'Done'?", "What a Coding Agent's Trajectory Says About Its Submitted Patch—and What It Does Not"],
     ["Predicting Patch Outcomes from Coding Agent Trajectories on SWE-bench Verified"]),
    ("3", "аннотация, второе предложение: добавлен AUROC M+S; precision и лифт — обычными числами",
     ["In the highest-risk tenth, a score based on model identity and trajectory structure reaches precision 0.603 "
      "[0.542; 0.658], a lift of 1.89 over the base rate."],
     ["A score based on model identity and trajectory structure reaches a pooled area under the receiver operating "
      "characteristic curve (AUROC) of 0.678; in the highest-risk tenth, its precision is 0.603, 1.89 times the base "
      "rate."]),
    ("3", "аннотация: интервал и знаки убраны; AUROC расшифрован в предыдущем предложении",
     ["With model identity kept, replacing length with structure changes the area under the receiver operating "
      "characteristic curve (AUROC) by +0.003 [−0.003; +0.009]."],
     ["With model identity kept, replacing length with structure changes AUROC by 0.003."]),
    ("3; 11.12/1", "аннотация: интервал убран; затем два предложения из документа автора (Qwen3-32B назван)",
     ["With a separate predictor trained for each agent model, AUROC for finished retries of the same task is 0.510 "
      "[0.459; 0.557] for devstral-2512, and both models' intervals include chance."],
     ["When we trained a separate predictor for each agent model, the intervals for ranking finished retries of the "
      "same task included chance for both devstral-2512 and Qwen3-32B.", "For devstral-2512, AUROC was 0.510."]),
    ("3", "аннотация: интервал убран",
     ["Asked how likely its patch was to pass, devstral-2512 reached AUROC 0.551 [0.520; 0.584] on all finished pairs."],
     ["Asked how likely its patch was to pass, devstral-2512 reached AUROC 0.551 on all finished pairs."]),
    ("3", "результаты (IV-A): предложение об AUROC M+S перед «For a reviewer who can inspect a tenth of submissions»",
     [], ["M+S, the main model, reaches a pooled AUROC of 0.678 [0.653; 0.701] (Table I)."]),
    ("4", "AUROC расшифрован при первом упоминании в тексте (введение, Findings)",
     ["In the highest-risk tenth, the failure rate is 1.89 times the base rate (precision 0.603 [0.542; 0.658]), yet "
      "replacing length with structure changes pooled AUROC by just +0.003 [−0.003; +0.009] when model identity is "
      "kept."],
     ["In the highest-risk tenth, the failure rate is 1.89 times the base rate (precision 0.603 [0.542; 0.658]), yet "
      "replacing length with structure changes the pooled area under the receiver operating characteristic curve "
      "(AUROC) by just +0.003 [−0.003; +0.009] when model identity is kept."]),
    ("4", "TF-IDF расшифрован при первом упоминании",
     ["We also added TF-IDF features [salton1988tfidf] to M+S."],
     ["We also added term frequency–inverse document frequency (TF-IDF) features [salton1988tfidf] to M+S."]),
    ("5", "введение: абзац о Shi и Assunção и EsfandyariDoulabi et al. — одно предложение (первые два соединены) со "
          "ссылкой на Related Work; ASSERT-KTH цитируется в III-A",
     ["Shi and Assunção [shi2026hardissue] study how much of a prediction made during a run comes from the task, the "
      "model, or the run itself.", "EsfandyariDoulabi et al.",
      "[esfandyaridoulabi2026disentangling] show why a score that works across tasks may tell us little about retries "
      "within a unit.", "We score the trajectory after submission.",
      "Repeated runs from ASSERT-KTH [assertkth2026artifacts] then let us compare attempts on the same issue even after "
      "we restrict attention to those the agent finished."],
     ["Shi and Assunção [shi2026hardissue] study how much of a prediction made during a run comes from the task, the "
      "model, or the run itself, and EsfandyariDoulabi et al.",
      "[esfandyaridoulabi2026disentangling] show why a score that works across tasks may tell us little about retries "
      "within a unit (Section II)."]),
    ("5", "ссылка на раздел через \\ref, номер новой структуры",
     ["The success-claim audit in Section V draws from all 7 864 submitted runs."],
     ["The success-claim audit in Section IV-C draws from all 7 864 submitted runs."]),
    ("5", "ссылка на раздел через \\ref, номер новой структуры",
     ["Our pooled comparison also finds no measurable gain from replacing length with structure when model identity "
      "is kept (Section III)."],
     ["Our pooled comparison also finds no measurable gain from replacing length with structure when model identity "
      "is kept (Section IV-A)."]),
    ("5", "подпись к таблице I: «Section II.B» текстом → \\ref на III-B",
     ["[TABLE I] M identifies the model, N is the log-transformed step count defined in Section II.B, LEN contains "
      "length features, and S describes trajectory structure."],
     ["[TABLE I] M identifies the model, N is the log-transformed step count defined in Section III-B, LEN contains "
      "length features, and S describes trajectory structure."]),
    ("5", "заголовки новой структуры (прежние Introduction, Problem Formulation and Data, The Agent's Words, Related "
          "Work, Conclusion, Acknowledgment сохранены)",
     ["§ Data and protocol", "§ Methodology", "§ Decomposition", "§ Attempt Level", "§ Transfer and Limitations",
      "§ Discussion", "§ Data and Code Availability"],
     ["§ Methods", "§ Features and Predictors", "§ Evaluation Protocol", "§ Results and Discussion",
      "§ Sources of the Pooled Signal", "§ Attempt-Level Discrimination", "§ Transfer to New Models and Log Formats",
      "§ Interpretation, Limitations, and Future Work"]),
    ("5", "заголовки абзацев: «Features and models.» стал заголовком III-B; бывший раздел Data and Code Availability — "
          "абзац III-C с заголовком в строку", ["Features and models."], ["Data and code availability."]),
    ("5", "NEW-LINK: связка перед ограничениями в IV-E", [], ["Several limitations qualify these results."]),
    ("11.12/1", "III-C: D — ориентир сложности задачи, не потолок",
     ["It serves as a diagnostic ceiling and requires outcomes that would be unavailable on an unseen task."],
     ["We use D as a reference for task difficulty.",
      "Computing it requires outcomes that would be unavailable on an unseen task."]),
    ("11.12/1", "III-C: правило выбора в сравнении с законченной попыткой", [],
     ["In the finished-attempt comparison, both rules choose among finished submissions whenever the subset contains "
      "one."]),
    ("11.12/1", "IV-A: что показывает D",
     ["This is a diagnostic ceiling because those outcomes would be unavailable for a new issue."],
     ["This comparison shows how much ranking information other models' outcomes provide about task difficulty.",
      "Those outcomes would be unavailable for a new issue."]),
    ("11.12/1", "подпись к таблице I: без «serves as a ceiling»",
     ["[TABLE I] D estimates task difficulty from other models' outcomes on that task and serves as a ceiling."],
     ["[TABLE I] D estimates task difficulty from other models' outcomes on that task."]),
    ("11.12/1", "подпись к рис. 1 сокращена",
     ["[Fig. 1] Within-unit AUROC for repeated attempts in the two ASSERT-KTH settings.",
      "[Fig. 1] On all devstral-2512 pairs, the interval for the gain over the unfinished-attempt flag includes zero.",
      "[Fig. 1] Across both settings, the gain clears zero only with pooled training.",
      "[Fig. 1] On finished pairs, neither setting on its own rules out chance for structure alone (devstral-2512, "
      "within-setting training, 0.510 [0.459; 0.557]).",
      "[Fig. 1] Across both settings, AUROC is 0.534 [0.503; 0.563] with pooled training and 0.503 [0.471; 0.533] "
      "with within-setting training.",
      "[Fig. 1] Including the agent's check outcomes gives S+O an AUROC of 0.549 [0.502; 0.593] on finished "
      "devstral-2512 pairs under within-setting training."],
     ["[Fig. 1] Within-unit AUROC for repeated attempts by devstral-2512 and Qwen3-32B on ASSERT-KTH.",
      "[Fig. 1] Finished pairs contain two attempts that ended with a final agent message and no tool call.",
      "[Fig. 1] Across both settings, structure alone gave an AUROC of 0.534 [0.503; 0.563] on finished pairs with "
      "pooled training and 0.503 [0.471; 0.533] with within-setting training."]),
    ("11.12/1", "IV-C: что могла обнаружить проверка",
     ["The audit could detect only differences larger than 24 pp, leaving the corrected association uncertain."],
     ["The audit could detect only large differences, above about 24 pp, and both corrected intervals included zero."]),
    ("11.12/1", "благодарность: аннотирование и метки",
     ["The first author was the sole human annotator and personally reviewed every message in the success-claim audit.",
      "The main audit used the labels proposed by Claude, which the first author subsequently reviewed and retained."],
     ["The first author carried out all human annotation for the success-claim audit.",
      "Section IV-C describes the labels used for the corrected estimates in Table II."]),
    ("11.12/1", "благодарность: перечень разделов",
     ["During writing, the first author used both tools to develop and revise draft passages."],
     ["The first author used both tools to draft and revise passages in the Abstract, Introduction, Related Work, "
      "Methods, Results and Discussion, and Conclusion."]),
]
# (item, label, table, row before, row now): changed table cells, made on purpose.
CELL_CHANGES: list[tuple[str, str, str, list[str], list[str]]] = [
    ("11.12/1", "таблица I: подпись строки D", "TABLE I",
     ["D (ceiling)", "0.926 [0.912; 0.936]", "—", "0.972 [0.957; 0.983]", "0.305"],
     ["D (task difficulty)", "0.926 [0.912; 0.936]", "—", "0.972 [0.957; 0.983]", "0.305"]),
]


def bib_entries(bib: Path) -> dict[str, dict[str, str]]:
    out, text = {}, bib.read_text(encoding="utf-8")
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,", text):
        key, start = m.group(1), m.end()
        nxt = re.search(r"\n@\w+\s*\{", text[start:])
        body = text[start:start + nxt.start()] if nxt else text[start:]
        fields = {}
        for f in ("title", "author"):
            t = re.search(r"\b" + f + r"\s*=\s*\{", body)
            if t:
                fields[f] = norm(body[t.end():brace_end(body, t.end() - 1) - 1])
        out[key] = fields
    return out


def n_authors(author: str) -> int:
    return len(re.split(r"\s+and\s+", author)) if author else 0


def old_paper(rev: str, dest: Path) -> Path:
    """paper/ of a git revision, extracted into dest and built there (latexmk) for its main.aux."""
    tar = subprocess.run(["git", "-C", str(ROOT), "archive", "--format=tar", rev, "paper"], capture_output=True,
                         check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as tf:
        tf.extractall(dest, filter="data")
    paper = dest / "paper"
    from src.paper_build import latexmk
    exe = latexmk()
    env = {**os.environ, "PATH": str(Path(exe).parent) + os.pathsep + os.environ.get("PATH", "")}
    subprocess.run([exe, "-pdf", "-interaction=nonstopmode", "main.tex"], cwd=paper, env=env, capture_output=True)
    return paper


def heading(part: str) -> str:
    last = part.split(" / ")[-1]
    return "§ " + re.sub(r"^(?:[IVX]+|[A-H])\. ", "", last)


def sequence(parts: dict[str, list], notes: list[str]) -> tuple[list[tuple[str, str]], dict[str, list]]:
    """(part, sentence) in reading order, headings included; tables by caption name."""
    seq, tables = [], {}
    for name, items in parts.items():
        if name not in ("Title", "Authors", "Abstract", "Index Terms"):
            seq.append((name, heading(name)))
        sents, tabs = flat(items, None)
        seq += [(name, s) for s in sents]
        for lab, rows in tabs:
            tables[lab] = rows
    seq += [("Footnotes", s) for x in notes for s in sentences(x)]
    return seq, tables


def against(rev: str) -> int:
    bib_now, labels_now = bib_entries(PAPER / "refs.bib"), aux_labels(PAPER / "main.aux")
    with tempfile.TemporaryDirectory() as tmp:
        old = old_paper(rev, Path(tmp))
        bib_old, labels_old = bib_entries(old / "refs.bib"), aux_labels(old / "main.aux")
        key_order = {k: i for i, k in enumerate(sorted(set(bib_now) | set(bib_old)))}  # cites compared as key sets
        parts_old, notes_old = parse_tex(labels_old, key_order, old)
    parts_now, notes_now = parse_tex(labels_now, key_order)
    seq_old, tab_old = sequence(parts_old, notes_old)
    seq_now, tab_now = sequence(parts_now, notes_now)
    fmt_used: list = []
    seq_old = [(p, fmt(s, fmt_used)) for p, s in seq_old]
    tab_old = {lab: [[fmt(c, fmt_used) for c in r] for r in rows] for lab, rows in tab_old.items()}
    # sentences found on both sides, wherever they stand
    left = collections.Counter(s for _, s in seq_now)
    only_old, moved = [], collections.Counter()
    where_now = {}
    for p, s in seq_now:
        where_now.setdefault(s, p)
    for p, s in seq_old:
        if left[s] > 0:
            left[s] -= 1
            if not s.startswith("§ ") and where_now[s] != p:
                moved[(p, where_now[s])] += 1
        else:
            only_old.append((p, s))
    only_now = []
    for p, s in seq_now:
        if left[s] > 0:
            left[s] -= 1
            only_now.append((p, s))
    # the changes made on purpose
    rest_old, rest_now = [s for _, s in only_old], [s for _, s in only_now]
    hits, missing = [], []
    for item, label, a, b in CHANGES:
        if all(rest_old.count(x) >= a.count(x) for x in a) and all(rest_now.count(x) >= b.count(x) for x in b):
            for x in a:
                rest_old.remove(x)
            for x in b:
                rest_now.remove(x)
            hits.append((item, label, a, b))
        else:
            missing.append((item, label))
    cells = [(lab, r1, r2) for lab in sorted(set(tab_old) | set(tab_now))
             for r1, r2 in zip(tab_old.get(lab, []), tab_now.get(lab, [])) if r1 != r2]
    for item, label, lab, r1, r2 in CELL_CHANGES:
        if (lab, r1, r2) in cells:
            cells.remove((lab, r1, r2))
            hits.append((item, label, [f"{lab}: {' | '.join(r1)}"], [f"{lab}: {' | '.join(r2)}"]))
        else:
            missing.append((item, label))
    cells += [(lab, "строк", f"{len(tab_old.get(lab, []))} → {len(tab_now.get(lab, []))}")
              for lab in sorted(set(tab_old) | set(tab_now)) if len(tab_old.get(lab, [])) != len(tab_now.get(lab, []))]
    errors = len(rest_old) + len(rest_now) + len(missing) + len(cells)

    out = [f"# Текст статьи: изменения против `{rev}`", "",
           f"Сгенерировано `python -m src.paper_text_transfer --against {rev}`. Сравнивается текст `paper/sections/*.tex` "
           f"(в порядке `\\input`) с `paper/` ревизии `{rev}` (извлечена `git archive` и собрана во временной папке "
           "ради номеров `\\ref`). Обе стороны приводятся к тексту так же, как в `paper/TEXT_TRANSFER.md`; `\\cite` → "
           "ключи по алфавиту (номера литературы сменились вместе с порядком разделов). Предложения сопоставляются "
           "независимо от раздела, поэтому перенос текста расхождением не считается; заголовки — строки «§ …». "
           "Каждое оставшееся расхождение должно быть одним из намеренных изменений (`CHANGES` в "
           "`src/paper_text_transfer.py`) с номером пункта задачи IEEE DG 2027 от 10.12.2026: 1 — оформление, "
           "2 — название, 3 — аннотация и предложение об AUROC `M+S`, 4 — сокращения, 5 — структура; 7 — финальные "
           "поля (авторы, URL репозитория, ни одного TODO); задача от 11.12.2026: 11.12/1 — правки автора по документу "
           "`paper/source/doc_copy_2026-12-11.md` (`refs.bib` — в таблице литературы ниже); задача об оформлении от "
           "11.12.2026: ф1 — «nonempty» без дефиса (замена применяется к прежнему тексту до сравнения, см. «Замены "
           "оформления»), ф2 — один блок авторов с общей аффилиацией. Сверка с документом автора — "
           "`paper/TEXT_TRANSFER.md`.", "",
           f"**Итог: {'всё сходится' if errors == 0 else f'неучтённых расхождений: {errors}'}.**", "",
           f"- Предложений и заголовков: было {len(seq_old)}, стало {len(seq_now)}; общих {len(seq_old) - len(only_old)}"
           f"; перенесено в другой раздел (предложений): {sum(moved.values())}.",
           f"- Намеренных изменений: {len(hits)} из {len(CHANGES) + len(CELL_CHANGES)}; не найдено в тексте: "
           f"{len(missing)}; "
           f"неучтённых: было {len(rest_old)}, стало {len(rest_now)}; ячеек таблиц изменено: {len(cells)}.", "",
           "## Перенос между разделами", "", "| было | стало | предложений |", "|---|---|---|"]
    out += [f"| {a} | {b} | {n} |" for (a, b), n in moved.items()] + [""]
    out += fmt_report(fmt_used)
    out += ["## Намеренные изменения", ""]
    for item, label, a, b in hits:
        out += [f"- **п. {item}, {label}**", "  было: " + (" ".join(f"«{x}»" for x in a) or "—"),
                "  стало: " + (" ".join(f"«{x}»" for x in b) or "—")]
    out += [""]
    if missing:
        out += ["## Намеренные изменения, не найденные в тексте", ""] + [f"- п. {i}, {lab}" for i, lab in missing] + [""]
    if rest_old or rest_now or cells:
        out += ["## Неучтённые расхождения", ""] + [f"- было: «{x}»" for x in rest_old] \
               + [f"- стало: «{x}»" for x in rest_now] + [f"- {lab}: {r1} → {r2}" for lab, r1, r2 in cells] + [""]
    # bibliography
    out += ["## Литература (`paper/refs.bib`): название и авторы", "",
            "| ключ | авторов | авторы | название было → стало |", "|---|---|---|---|"]
    bib_err = 0
    for k in sorted(set(bib_old) | set(bib_now)):
        o, n = bib_old.get(k, {}), bib_now.get(k, {})
        na = n_authors(n.get("author", ""))
        auth = "без изменений" if o.get("author") == n.get("author") else f"{o.get('author')} → {n.get('author')}"
        others = "and others" in n.get("author", "")
        if others and na < 6:
            bib_err += 1
        title = "без изменений" if o.get("title") == n.get("title") else f"{o.get('title')} → {n.get('title')}"
        out.append(f"| `{k}` | {na} | {auth}{' (and others!)' if others else ''} | {title} |")
    out += ["", f"Записей: было {len(bib_old)}, стало {len(bib_now)}; изменено названий: "
            f"{sum(1 for k in bib_now if bib_old.get(k, {}).get('title') != bib_now[k].get('title'))}; изменено списков "
            f"авторов: {sum(1 for k in bib_now if bib_old.get(k, {}).get('author') != bib_now[k].get('author'))}; "
            f"неполных списков при числе авторов меньше шести: {bib_err}.", ""]
    errors += bib_err
    (PAPER / "TEXT_CHANGES.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"sentences {len(seq_old)} -> {len(seq_now)}; moved {sum(moved.values())}; formatting {len(fmt_used)}; "
          f"changes {len(hits)}/"
          f"{len(CHANGES) + len(CELL_CHANGES)}"
          f"; unexplained {len(rest_old)}/{len(rest_now)}; cells {len(cells)}; bib titles changed "
          f"{sum(1 for k in bib_now if bib_old.get(k, {}).get('title') != bib_now[k].get('title'))}; errors {errors}")
    return 0 if errors == 0 else 1


def main(argv: list[str]) -> int:
    if argv[:1] == ["--against"]:
        return against(argv[1])
    srcs = sorted((PAPER / "source").glob("*.md"))
    md_path = Path(argv[0]) if argv else srcs[-1]
    md_parts, md_refs, md_notes = parse_md(md_path)
    titles = bib_titles(PAPER / "refs.bib")
    by_title = {title_key(t): k for k, t in titles.items()}
    num2key = {n: by_title.get(title_key(t), f"?{n}") for n, t in md_refs.items()}
    order = bbl_order(PAPER / "main.bbl")
    key_order = {k: n for n, k in num2key.items()}
    labels = aux_labels(PAPER / "main.aux")
    tex_parts, tex_notes = parse_tex(labels, key_order)

    rel = md_path.relative_to(ROOT).as_posix() if md_path.is_relative_to(ROOT) else md_path.as_posix()
    out = ["# Перенос авторского текста в LaTeX", "",
           f"Сгенерировано `python -m src.paper_text_transfer`. Документ автора — `{rel}`; текст статьи — "
           "`paper/sections/*.tex` (в порядке `\\input` в `paper/main.tex`); номера `\\ref` — из `paper/main.aux`, "
           "порядок литературы в PDF — из `paper/main.bbl`.", "",
           "Обе стороны приводятся к тексту: в LaTeX `\\numsrc` → значение, `\\cite` → ключи, `\\ref` → номер, "
           "команды оформления (`\\emph`, `\\texttt`, `$…$`, `\\,`, `~`, ``` `` '' ```, `---`, `--`) → текст, сноска — "
           "отдельной частью; в Markdown убираются экранирование и пометки курсива, `[n]` → ключ записи "
           "`refs.bib` с тем же названием. Кавычки выпрямляются, пробелы любого вида — один пробел. Затем текст каждой "
           "части сравнивается по предложениям, ячейки таблиц — по одной.", ""]
    errors, allowed_hit = 0, []
    # references
    out += ["## Литература: номер в документе — ключ (по названию) — номер в PDF", "",
            "| [n] в документе | ключ `refs.bib` по названию | [n] в PDF | название |", "|---|---|---|---|"]
    ref_err = 0
    for n in sorted(md_refs):
        k = num2key[n]
        pdf = order.index(k) + 1 if k in order else "—"
        if k.startswith("?"):
            ref_err += 1
        mark = "" if pdf == n else " ←"
        out.append(f"| {n} | `{k}` | {pdf}{mark} | {md_refs[n][:70]} |")
    moved = [n for n in sorted(md_refs) if num2key[n] in order and order.index(num2key[n]) + 1 != n]
    out += ["", f"Записей в документе: {len(md_refs)}; найдено по названию: {len(md_refs) - ref_err}; "
            f"номер в PDF другой: {len(moved)}" + (f" ({', '.join(f'[{n}]' for n in moved)})" if moved else "") + ".",
            "Ссылки сравниваются по ключам, не по номерам: IEEEtran нумерует литературу по первому упоминанию в "
            "тексте, поэтому номер в PDF (←) может отличаться от номера в документе.", ""]
    errors += ref_err
    # parts
    names = list(dict.fromkeys(list(md_parts) + list(tex_parts)))
    summary, details, fmt_used = [], [], []
    for name in names:
        a, ta = flat(md_parts.get(name, []), num2key)
        a = [fmt(s, fmt_used) for s in a]
        ta = [(lab, [[fmt(c, fmt_used) for c in r] for r in rows]) for lab, rows in ta]
        b, tb = flat(tex_parts.get(name, []), None)
        if not a and not b and not ta and not tb:
            continue
        d = diff(a, b)
        left = []
        for x, y in d:
            hit = [al for al in ALLOWED if al[0] == name and norm(" ".join(x)) == norm(al[1])
                   and norm(" ".join(y)) == norm(al[2])]
            if hit:
                allowed_hit.append((name, x, y, hit[0][3]))
            else:
                left.append((x, y))
        cell_d = []
        for (la, ra), (lb, rb) in zip(ta, tb):
            if ra != rb:
                for i in range(max(len(ra), len(rb))):
                    r1 = ra[i] if i < len(ra) else []
                    r2 = rb[i] if i < len(rb) else []
                    if r1 != r2:
                        cell_d.append((la, r1, r2))
        if len(ta) != len(tb):
            cell_d.append(("таблицы", [str(len(ta))], [str(len(tb))]))
        n_ok = sum(1 for h in allowed_hit if h[0] == name)
        status = ("совпало" if not left and not cell_d else "расхождения") + (f" (кроме {n_ok} допустимых)"
                                                                              if n_ok else "")
        summary.append(f"| {name} | {len(a)} | {len(b)} | {sum(len(r) for _, t in ta for r in t)} | "
                       f"{status} |")
        if left or cell_d:
            errors += len(left) + len(cell_d)
            details += [f"### {name}", ""]
            for x, y in left:
                details += ["- в документе: " + (" ".join(f"«{s}»" for s in x) or "—"),
                            "  в LaTeX: " + (" ".join(f"«{s}»" for s in y) or "—")]
            for lab, r1, r2 in cell_d:
                details += [f"- {lab}, строка таблицы: документ {r1} / LaTeX {r2}"]
            details.append("")
    # footnotes
    fa = [fmt(md_cites(x, num2key), fmt_used) for x in md_notes]
    fb = tex_notes
    fn_ok = [norm(x) for x in fa] == [norm(x) for x in fb]
    summary.append(f"| Сноски | {len(fa)} | {len(fb)} | — | {'совпало' if fn_ok else 'расхождения'} |")
    if not fn_ok:
        errors += 1
        details += ["### Сноски", ""] + [f"- документ: «{x}»" for x in fa] + [f"- LaTeX: «{x}»" for x in fb] + [""]
    out += fmt_report(fmt_used)
    out += ["## Части", "", "| часть | предложений в документе | предложений в LaTeX | ячеек таблиц | итог |",
            "|---|---|---|---|---|"] + summary + [""]
    out += ["## Допустимые расхождения (согласованы с автором)", ""]
    out += ([f"- {lab}, {name}: документ «{' '.join(x)}» → LaTeX «{' '.join(y) or '—'}»"
             for name, x, y, lab in allowed_hit] or ["- нет"]) + [""]
    out += ["## Прочие расхождения", ""] + (details or ["- нет", ""])
    out.insert(4, f"**Итог: {'текст совпадает' if errors == 0 else f'расхождений: {errors}'}"
                  f"{f'; допустимых: {len(allowed_hit)}' if allowed_hit else ''}.**")
    out.insert(5, "")
    (PAPER / "TEXT_TRANSFER.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"parts {len(names)}; references {len(md_refs)} (by title {len(md_refs) - ref_err}, renumbered in PDF "
          f"{len(moved)}); formatting {len(fmt_used)}; allowed {len(allowed_hit)}; differences {errors}")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
