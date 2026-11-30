"""Regression tests for scientific section checks, cross-reference colors and editable templates."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import RGBColor
from lxml import etree

from check_manuscript import inspect
from word_references import audit_doc, format_doc, W
from word_templates import native_field

ROOT = Path(__file__).resolve().parents[1]


def part(path, name="word/document.xml"):
    with ZipFile(path) as archive:
        return etree.fromstring(archive.read(name))


class DocumentRules(unittest.TestCase):
    def test_hitherto_is_required_in_body_of_closing_section(self):
        with TemporaryDirectory() as td:
            path = Path(td) / "article.md"
            before = "## Introduction\n\nThe crystals hitherto analyzed as powders were also measured individually.\n\n"
            closing = "## Concluding Remarks\n\nOne separate crystal resolved the contribution from the smaller domains.\n"
            path.write_text(before + closing + "\n## References\n\nHitherto.\n", encoding="utf8")
            self.assertTrue(any("include hitherto" in s for _, s in inspect(path)))
            path.write_text(before + closing.replace("the smaller domains", "domains hitherto combined in the powder"), encoding="utf8")
            self.assertFalse(any("include hitherto" in s for _, s in inspect(path)))
            path.write_text(before, encoding="utf8")
            self.assertFalse(any("include hitherto" in s for _, s in inspect(path)))

    def test_word_cross_references_across_runs_and_fields(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            src, main, si = (root / f"{stem}.docx" for stem in ("source", "main", "si"))
            doc = Document()
            p = doc.add_paragraph()
            p.add_run("See Fig").italic = True
            p.add_run("ure S100, ")
            p.add_run("Tables 2 and S3, and ")
            p.add_run("(Supporting Information, Section ")
            p.add_run("S1). ")
            native_field(p, "ADDIN ZOTERO_ITEM CSL_CITATION {}", "Figure 8")
            p.add_run(" See Figure ")
            native_field(p, "REF figure_four \\h", "4")
            p = doc.add_paragraph()
            p.add_run("Figure S2.").bold = True
            p.add_run(" A sample title. Compare Figure 4.")
            table = doc.add_table(rows=1, cols=1)
            table.cell(0, 0).text = "Table S6"
            doc.add_heading("References", 1)
            doc.add_paragraph("Reference title concerning Figure 12.")
            doc.save(src)
            for dest, kind, expected in ((main,"main","294FA4"), (si,"si","000000")):
                self.assertEqual(format_doc(src, dest, kind), 6)
                self.assertEqual(list(audit_doc(dest, kind)), [])
                orig, revised = part(src), part(dest)
                def content(tree, tag):
                    return "".join(node.text or "" for node in tree.iter(W + tag))
                self.assertEqual(content(orig, "t"), content(revised, "t"))
                self.assertEqual(content(orig, "instrText"), content(revised, "instrText"))
                results = [node.getparent() for node in revised.iter(W + "t") if node.text in ("Figure 8", "Figure S2.", "Reference title concerning Figure 12.")]
                self.assertEqual(len(results), 3)
                self.assertTrue(all(r.find(W+"rPr/"+W+"color") is None for r in results))
                first = next(t for t in revised.iter(W+"t") if t.text == "Fig").getparent()
                self.assertIsNotNone(first.find(W+"rPr/"+W+"i"))
                self.assertEqual(first.find(W+"rPr/"+W+"color").get(W+"val"), expected)
                self.assertEqual(format_doc(dest, dest, kind), 6)
                self.assertEqual(content(revised, "t"), content(part(dest), "t"))

    def test_inherited_colors_match_their_display(self):
        with TemporaryDirectory() as td:
            path = Path(td) / "references.docx"
            doc = Document()
            p = doc.add_paragraph("Figure S2")
            doc.save(path)
            self.assertEqual(list(audit_doc(path, "si")), [])
            self.assertTrue(list(audit_doc(path, "main")))
            st = doc.styles.add_style("Article Figure Reference", WD_STYLE_TYPE.CHARACTER)
            st.font.color.rgb = RGBColor.from_string("294FA4")
            p.runs[0].style = st
            doc.save(path)
            self.assertEqual(list(audit_doc(path, "main")), [])
            self.assertTrue(list(audit_doc(path, "si")))

    def test_bare_section_in_main_is_flagged(self):
        with TemporaryDirectory() as td:
            path = Path(td) / "bare.docx"
            doc = Document()
            doc.add_paragraph("See Section S10 for the instrumental conditions.")
            doc.save(path)
            format_doc(path, path, "main")
            self.assertTrue(any("Supporting Information, Section S10" in s for s in audit_doc(path, "main")))

    def test_templates_have_real_fields_and_end_matter(self):
        si_path = ROOT / "templates/supporting-information.docx"
        si = part(si_path)
        codes = [n.text.strip() for n in si.iter(W+"instrText")]
        for n in range(1, 11):
            self.assertIn(f"REF SISection{n} \\h", codes)
            self.assertIn(f"PAGEREF SISection{n} \\h", codes)
        self.assertEqual([n.text.strip() for n in part(si_path, "word/footer1.xml").iter(W+"instrText")], ["PAGE"])
        self.assertEqual(len(list(si.iter(W+"bookmarkStart"))), 10)
        self.assertFalse(list(audit_doc(si_path, "si")))
        article_path = ROOT / "templates/acs-manuscript.docx"
        article = part(article_path)
        texts = "".join(t.text or "" for t in article.iter(W+"t"))
        for label in ["■ ASSOCIATED CONTENT", "(PDF)", "(ZIP)", "Data Availability Statement", "Author Contributions", "Notes", "■ ACKNOWLEDGMENT", "■ REFERENCES"]:
            self.assertIn(label, texts)
        self.assertIn("hitherto", texts)
        self.assertFalse(list(audit_doc(article_path, "main")))


if __name__ == "__main__":
    unittest.main()
