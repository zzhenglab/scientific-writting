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
from word_templates import native_field, master, start_pair
from word_pair_check import check_pair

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

    def test_immutable_masters_and_distinct_document_roles(self):
        from hashlib import sha256
        before = [sha256(master(k).read_bytes()).hexdigest() for k in ("main", "si")]
        with TemporaryDirectory() as td:
            main, si = start_pair(Path(td) / "new")
            self.assertEqual(main.read_bytes(), master("main").read_bytes())
            self.assertEqual(si.read_bytes(), master("si").read_bytes())
            with self.assertRaises(FileExistsError):
                start_pair(main.parent)
            delivered = ROOT / "examples/word"
            article = delivered / "Main_Text.docx"
            supplement = delivered / "Supporting_Information.docx"
            self.assertEqual(check_pair(article, supplement, proofs=True), [])
            self.assertTrue(check_pair(supplement, article))
            self.assertEqual(before, [sha256(master(k).read_bytes()).hexdigest() for k in ("main", "si")])

    def test_pair_catches_damage_hidden_by_good_looking_pdf(self):
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.shared import Pt
        saved = ROOT / "examples/word"
        with TemporaryDirectory() as td:
            article, supplement = start_pair(td, saved / "Main_Text.docx", saved / "Supporting_Information.docx")
            a = Document(article)
            title = next(p for p in a.paragraphs if p.style.style_id == "BATitle")
            title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            title.runs[0].font.size = Pt(8)
            byline = next(p for p in a.paragraphs if p.style.style_id == "BBAuthorName")
            byline._p.getparent().remove(byline._p)
            a.save(article)
            si = Document(supplement)
            entry = next(p for p in si.paragraphs if p.style.style_id == "SIContentsEntry")
            entry.text = entry.text
            si.save(supplement)
            issues = check_pair(article, supplement)
            for expectation in ("title size", "BBAuthorName", "native title and page references"):
                self.assertTrue(any(expectation in issue for issue in issues), issues)

    def test_author_copy_and_second_pass_preserve_fields_and_art(self):
        with TemporaryDirectory() as td:
            folder = Path(td)
            example = ROOT / "examples/word"
            src = example / "Main_Text.docx"
            src_si = example / "Supporting_Information.docx"
            edited = folder / "author.docx"
            doc = Document(src)
            p = next(p for p in doc.paragraphs if p.text.startswith("At a relative pressure"))
            p.add_run(" The pressure grid contains 22 sampled conditions per configuration.")
            native_field(p, 'ADDIN ZOTERO_ITEM CSL_CITATION {"citationID":"synthetic-regression"}', "1")
            doc.save(edited)
            main, si = start_pair(folder / "revision", edited, src_si)
            self.assertEqual(main.read_bytes(), edited.read_bytes())
            main2, si2 = start_pair(folder / "polish", main, si)
            format_doc(main2, main2, "main")
            self.assertEqual(si2.read_bytes(), src_si.read_bytes())
            for tag in ("instrText", "t", "drawing"):
                a, b = (list(part(path).iter(W+tag)) for path in (edited, main2))
                self.assertEqual([n.text for n in a], [n.text for n in b])
            with ZipFile(edited) as a, ZipFile(main2) as b:
                for name in a.namelist():
                    if name.startswith("word/media/") or name=="word/styles.xml":
                        self.assertEqual(a.read(name), b.read(name))
            self.assertEqual(check_pair(main2, si2), [])

    def test_templates_have_real_fields_and_end_matter(self):
        si_path = ROOT / "templates/supporting-information.docx"
        si = part(si_path)
        codes = [n.text.strip() for n in si.iter(W+"instrText")]
        for n in range(1, 11):
            self.assertIn(f"REF SISection{n} \\h", codes)
            self.assertIn(f"PAGEREF SISection{n} \\h", codes)
        self.assertIn("PAGE", " ".join(n.text or "" for n in part(si_path, "word/footer1.xml").iter(W+"instrText")).split())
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
