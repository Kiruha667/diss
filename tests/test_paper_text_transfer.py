from src import paper_text_transfer as tt


def test_fmt_records_every_changed_sentence():
    used = []
    assert tt.fmt("on 7 732 submissions with non-empty patches.", used) == "on 7 732 submissions with nonempty patches."
    assert tt.fmt("nonzero return codes", used) == "nonzero return codes"
    assert [u[:3] for u in used] == [("ф1", "non-empty", "nonempty")]


def test_parse_md_copy_layout(tmp_path):
    """The export of the document copy of 2026-12-10: conference header above the title, '##'/'###' headings, list
    items in '> * ', a footnote as a paragraph '1 text' with its mark glued after the punctuation."""
    md = tmp_path / "doc.md"
    md.write_text(
        "2027 IEEE 4th International Student Conference on Digital Generation  \n"
        "24-26 February, 2027, Astana, Kazakhstan\n\n"
        "# **A Title on SWE-bench Verified**\n\n"
        "\\[TODO: authors — 1st author: the same\\]  \n"
        "**Abstract—**First sentence. For devstral-2512, AUROC was 0.510.  \n"
        "**Keywords—**coding agents; transfer\n\n"
        "## **I. Introduction**\n\n"
        "Text with C \\= 1 and \\+0.003 \\[−0.003; \\+0.009\\].  \n"
        "> * We compare things.  \n"
        "> * We test transfer.\n\n"
        "### **C. The Agent’s Words**\n\n"
        "The plain question gave a weak signal over all 1 475 finished pairs.1 On the 595 pairs, chance.  \n"
        "1 The structure analysis defines finishing.\n\n"
        "## **References**\n\n"
        "\\[1\\] A. Author, “A paper title,” 2026\\.  \n",
        encoding="utf-8")
    parts, refs, notes = tt.parse_md(md)
    assert parts["Title"] == [("par", "A Title on SWE-bench Verified")]
    assert parts["Authors"][0][1].startswith("[TODO: authors")
    assert parts["Abstract"] == [("par", "First sentence. For devstral-2512, AUROC was 0.510.")]
    assert parts["Index Terms"] == [("par", "coding agents; transfer")]
    intro = [it[1].strip() for it in parts["I. Introduction"]]
    assert intro == ["Text with C = 1 and +0.003 [−0.003; +0.009].", "We compare things.", "We test transfer."]
    words = [it[1].strip() for it in parts["I. Introduction / C. The Agent's Words"]]
    assert words == ["The plain question gave a weak signal over all 1 475 finished pairs. On the 595 pairs, chance."]
    assert notes == ["The structure analysis defines finishing."]
    assert refs == {1: "A paper title"}
