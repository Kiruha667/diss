"""Build of the paper (paper/main.tex) with latexmk and a report of the build -> paper/BUILD.md.

  python -m src.paper_build   -> latexmk -gg -pdf in paper/ (clean full build), then BUILD.md: pages, overfull and
                                 underfull boxes, undefined references and citations, BibTeX warnings, LaTeX errors;
                                 layout of the IEEE DG 2027 template: A4 pages, no text outside the type area except
                                 the conference header on page 1 (so no page numbers), balanced columns on the last page

latexmk is taken from PATH, else from the directory in the environment variable TEXLIVE_BIN. The layout is read from
the PDF with Ghostscript (rungs of TeX Live next to latexmk, else gswin64c or gs on PATH); without it the layout is
reported as not checked. The PDF and the intermediate files are not committed (.gitignore). Exit code 1 if the build
failed, a reference or a citation is undefined, a box is overfull, there are more than MAX_PAGES pages, or the layout
check fails.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

from src.common import ROOT

PAPER = ROOT / "paper"
PLAN_PAGES = "6.0"  # paper_kit/11_paper_outline.md: the page budget including title, abstract and references
MAX_PAGES = 6  # IEEE DG 2027 template (paper/source/IEEE-DG-2027-paper-requirements.doc): 4 to 6 pages
A4 = (0, 0, 595, 842)  # MediaBox in pt, rounded
TYPE_AREA = (50, 730)  # baselines of the type area, pt from the top of the page (Ghostscript txtwrite coordinates)
HEADER_LINES = 2  # the conference header on page 1: two lines above the type area
COLUMN_TOLERANCE = 12  # pt: the bottoms of the last page's columns may differ by at most about one line


def latexmk() -> str:
    exe = shutil.which("latexmk")
    if not exe and os.environ.get("TEXLIVE_BIN"):
        exe = shutil.which("latexmk", path=os.environ["TEXLIVE_BIN"])
    if not exe:
        raise SystemExit("latexmk not found: put TeX Live's bin directory on PATH or into TEXLIVE_BIN")
    return exe


def run(exe: str) -> tuple[int, str]:
    env = {**os.environ, "max_print_line": "10000"}  # unwrapped log lines
    env["PATH"] = str(Path(exe).parent) + os.pathsep + env.get("PATH", "")
    p = subprocess.run([exe, "-gg", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=PAPER,
                       env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout + p.stderr


def version(exe: str, prog: str) -> str:
    try:
        out = subprocess.run([str(Path(exe).parent / prog), "--version"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace").stdout
        # on Windows latexmk first prints the console code pages; take the line with the program name
        lines = [x.strip() for x in out.splitlines() if re.search(r"pdfTeX|Latexmk|Version", x)]
        return lines[0] if lines else "?"
    except OSError:
        return "?"


def ghostscript(exe: str) -> str | None:
    for name in ("rungs", "gswin64c", "gswin32c", "gs"):
        found = shutil.which(name, path=str(Path(exe).parent)) or shutil.which(name)
        if found:
            return found
    return None


def gs_run(gs: str, args: list[str]) -> str:
    return subprocess.run([gs, "-q", *args], capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stdout


def layout(gs: str | None, pdf: Path) -> dict | None:
    """Page sizes, the lines of text outside the type area and the columns of the last page, read from the PDF with
    Ghostscript. None without Ghostscript or without a PDF."""
    if not gs or not pdf.exists():
        return None
    ps = f"({pdf.as_posix()}) (r) file runpdfbegin 1 1 pdfpagecount {{pdfgetpage /MediaBox pget pop ==}} for quit"
    sizes = [tuple(round(float(v)) for v in box.split())
             for box in re.findall(r"\[([^\]]*)\]", gs_run(gs, ["-dNODISPLAY", "-dNOSAFER", "-c", ps]))]
    xml = gs_run(gs, ["-dNOPAUSE", "-dBATCH", "-sDEVICE=txtwrite", "-dTextFormat=0", "-sOutputFile=-", str(pdf)])
    pages = xml.split("<page>")[1:]
    outside, columns = [], None
    for i, page in enumerate(pages, 1):
        spans = [(int(m.group(1)), int(m.group(2)), html.unescape("".join(re.findall(r'c="([^"]*)"', m.group(3)))))
                 for m in re.finditer(r'<span bbox="(\d+) (\d+) \d+ \d+"[^>]*>(.*?)</span>', page, flags=re.S)]
        lines: dict[int, list[tuple[int, str]]] = {}
        for x, y, t in spans:
            lines.setdefault(y, []).append((x, t))
        outside += [(i, y, " ".join(t for _, t in sorted(lines[y]))) for y in sorted(lines)
                    if not TYPE_AREA[0] <= y <= TYPE_AREA[1]]
        if i == len(pages):
            mid = (sizes[-1][2] if sizes else A4[2]) / 2
            left = {y for x, y, _ in spans if x < mid}
            right = {y for x, y, _ in spans if x >= mid}
            columns = {"left": (max(left), len(left)) if left else None,
                       "right": (max(right), len(right)) if right else None}
    header = [o for o in outside if o[0] == 1][:HEADER_LINES]
    other = [o for o in outside if o not in header]
    return {"sizes": sizes, "header": header, "other": other,
            "page_numbers": [o for o in other if re.fullmatch(r"\d+", o[2].replace(" ", ""))], "columns": columns}


def layout_ok(lay: dict | None) -> bool:
    if lay is None:
        return True  # not checked: reported, does not fail the build
    c = lay["columns"]
    balanced = bool(c and c["left"] and c["right"] and abs(c["left"][0] - c["right"][0]) <= COLUMN_TOLERANCE)
    return bool(lay["sizes"]) and all(s == A4 for s in lay["sizes"]) and not lay["other"] and balanced


def layout_lines(lay: dict | None) -> list[str]:
    if lay is None:
        return ["- Вёрстка (A4, номера страниц, колонки последней страницы): не проверена — нет Ghostscript или PDF."]
    sizes = sorted(set(lay["sizes"]))
    c = lay["columns"] or {}
    if c.get("left") and c.get("right"):
        diff = abs(c["left"][0] - c["right"][0])
        cols = (f"левая — {c['left'][1]} строк, низ на {c['left'][0]} pt; правая — {c['right'][1]} строк, низ на "
                f"{c['right'][0]} pt; разница {diff} pt — {'выровнены' if diff <= COLUMN_TOLERANCE else 'НЕ выровнены'}"
                f" (допуск {COLUMN_TOLERANCE} pt)")
    else:
        cols = "одна из колонок пуста — НЕ выровнены"
    return [f"- Формат страниц (MediaBox, pt): {'; '.join(' '.join(map(str, s)) for s in sizes)} — "
            f"{'A4' if sizes == [A4] else 'НЕ A4'}.",
            f"- Текст вне полосы набора: шапка на стр. 1 — {len(lay['header'])} строк(и); прочих строк — "
            f"{len(lay['other'])}; номеров страниц — {len(lay['page_numbers'])}.",
            f"- Колонки последней страницы: {cols}."]


def where(log: str, pos: int) -> str:
    """The input file at log offset pos: the last section file (or main.bbl, the bibliography) opened before it."""
    files = list(re.finditer(r"\((\./[^\s()]+\.(?:tex|bbl))", log[:pos]))
    return files[-1].group(1)[2:] if files else "main.tex"


def parse(log: str, blg: str) -> dict:
    boxes = {"Overfull": [], "Underfull": []}
    for m in re.finditer(r"^(Overfull|Underfull) \\([hv]box) \(([^)]*)\) (.*)$", log, flags=re.M):
        boxes[m.group(1)].append((where(log, m.start()), m.group(2), m.group(3), m.group(4).strip()))
    pages = re.search(r"Output written on \S+ \((\d+) pages?, (\d+) bytes\)", log)
    return {
        "pages": int(pages.group(1)) if pages else None,
        "bytes": int(pages.group(2)) if pages else None,
        "boxes": boxes,
        "refs": re.findall(r"LaTeX Warning: Reference `([^']+)' on page (\d+) undefined", log),
        "cites": re.findall(r"LaTeX Warning: Citation `([^']+)' on page (\d+) undefined", log),
        "rerun": bool(re.search(r"Label\(s\) may have changed|Rerun to get", log)),
        "errors": re.findall(r"^! (.*)$", log, flags=re.M),
        "bib_warn": re.findall(r"^Warning--(.*)$", blg, flags=re.M),
        "bib_err": int(m.group(1)) if (m := re.search(r"\(There (?:were|was) (\d+) error message", blg)) else 0,
        "other_warn": [w for w in re.findall(r"^((?:LaTeX|Package \w+) Warning: .*)$", log, flags=re.M)
                       if "undefined" not in w and "Label(s) may have changed" not in w],
    }


def report(code: int, r: dict, tools: list[str], lay: dict | None = None) -> list[str]:
    ok = (code == 0 and r["pages"] and r["pages"] <= MAX_PAGES and not r["errors"] and not r["refs"]
          and not r["cites"] and not r["bib_err"] and not r["boxes"]["Overfull"] and layout_ok(lay))
    out = ["# Сборка статьи", "",
           f"Сгенерировано `python -m src.paper_build` {date.today().isoformat()}: `latexmk -gg -pdf` в `paper/` "
           f"(полная сборка с нуля). Инструменты: {'; '.join(tools)}. PDF (`paper/main.pdf`) в git не добавляется.", "",
           f"**Итог: {'собрано, замечаний нет' if ok else 'есть замечания'}.**", "",
           f"- Код выхода latexmk: {code}.",
           f"- Страниц: {r['pages'] if r['pages'] is not None else '— (PDF не создан)'}"
           + (f" ({r['bytes'] / 1024:.0f} КБ)" if r["bytes"] else "")
           + f"; объём по плану — {PLAN_PAGES} с. вместе с заголовком, аннотацией и литературой "
             f"(`paper_kit/11_paper_outline.md`); предел шаблона IEEE DG 2027 — {MAX_PAGES} с.",
           *layout_lines(lay),
           f"- Переполнения боксов (Overfull): {len(r['boxes']['Overfull'])}; недозаполнения (Underfull): "
           f"{len(r['boxes']['Underfull'])}.",
           f"- Неразрешённые ссылки (\\ref): {len(r['refs'])}; цитаты (\\cite): {len(r['cites'])}; нужен повторный "
           f"проход: {'да' if r['rerun'] else 'нет'}.",
           f"- BibTeX: ошибок {r['bib_err']}, предупреждений {len(r['bib_warn'])}.",
           f"- Ошибки LaTeX: {len(r['errors'])}; прочие предупреждения LaTeX и пакетов: {len(r['other_warn'])}.", ""]
    for title, items in (
            ("Ошибки LaTeX", r["errors"]),
            ("Overfull", [f"`{f}`: \\{b} ({amount}) {what}" for f, b, amount, what in r["boxes"]["Overfull"]]),
            ("Underfull", [f"`{f}`: \\{b} ({amount}) {what}" for f, b, amount, what in r["boxes"]["Underfull"]]),
            ("Неразрешённые ссылки", [f"`{k}` (стр. {p})" for k, p in r["refs"]]),
            ("Неразрешённые цитаты", [f"`{k}` (стр. {p})" for k, p in r["cites"]]),
            ("BibTeX", r["bib_warn"]),
            ("Прочие предупреждения", r["other_warn"]),
            ("Текст вне полосы набора (кроме шапки на стр. 1)",
             [f"стр. {p}, y = {y} pt: {t}" for p, y, t in (lay or {}).get("other", [])])):
        if items:
            out += [f"## {title}", ""] + [f"- {x}" for x in items] + [""]
    return out


def main() -> int:
    exe = latexmk()
    code, _ = run(exe)
    log = (PAPER / "main.log").read_text(encoding="utf-8", errors="replace") if (PAPER / "main.log").exists() else ""
    blg = (PAPER / "main.blg").read_text(encoding="utf-8", errors="replace") if (PAPER / "main.blg").exists() else ""
    r = parse(log, blg)
    tools = [version(exe, "pdflatex"), version(exe, "latexmk").replace("Latexmk, ", "latexmk ")]
    tools = [t for t in tools if t != "?"]
    gs = ghostscript(exe)
    lay = layout(gs, PAPER / "main.pdf") if code == 0 else None
    if gs:
        tools.append("Ghostscript " + (gs_run(gs, ["--version"]).strip() or "?"))
    out = report(code, r, tools, lay)
    (PAPER / "BUILD.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(out[4:14]))
    ok = out[4].startswith("**Итог: собрано")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
