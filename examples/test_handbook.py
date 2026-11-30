"""Check agent resource routing, molecular connectivity, gallery identities and prose boundaries."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from PIL import Image
from rdkit import Chem

from check_manuscript import article_sections, full_article_notes, inspect
from figure_style import palette
from resource_catalog import figure_rows, search
from reticular_drawing import chemistry

ROOT = Path(__file__).resolve().parents[1]


class Handbook(unittest.TestCase):
    def test_agent_can_go_from_question_to_input_and_implementation(self):
        self.assertEqual(search("paired CO NO loadings", "skill", 1)[0]["id"], "plot-figures")
        worked = search("paired CO NO loadings", "worked", 1)[0]
        self.assertEqual(worked["source"], "examples/paired-loadings.csv")
        self.assertTrue((ROOT / worked["procedure"]).is_file())
        self.assertIn("pore", search("COF pore cross-section", "published", 1)[0]["title"])
        board = search("COF building units", "design", 1)[0]
        self.assertTrue((ROOT / board["image"]).is_file())
        self.assertEqual(search("Zotero", "skill", 1)[0]["id"], "manage-references")

    def test_distributed_images_and_external_pages_are_distinguishable(self):
        rows = figure_rows("published") + figure_rows("design") + figure_rows("worked")
        self.assertEqual(len({r["id"] for r in rows}), len(rows))
        for row in rows:
            with self.subTest(figure=row["id"]):
                for key in ("skill", "procedure", "image", "source", "preview"):
                    if key in row:
                        self.assertTrue((ROOT / row[key]).is_file())
                if row["kind"] == "published":
                    self.assertTrue(row["doi"].startswith("10."))
                    self.assertGreater(row["page"], 0)
                    self.assertEqual("selector" in row, "image" in row)
                    if "image" in row:
                        with Image.open(ROOT / row["image"]) as im:
                            self.assertEqual(list(im.size), row["pixels"])
                            im.verify()

    def test_pore_keeps_fragment_identities_and_skeletal_vectors(self):
        _, _, pore, detail = chemistry()
        self.assertEqual(len(Chem.GetMolFrags(pore)), 1)
        self.assertTrue(detail.HasSubstructMatch(Chem.MolFromSmarts("[#6](=O)")))
        self.assertTrue(detail.HasSubstructMatch(Chem.MolFromSmarts("[NH]-[c]")))
        root = ET.parse(ROOT / "assets/gallery/molecular-graphs.svg").getroot()
        ids = Counter(e.get("id") for e in root.iter() if e.get("id"))
        self.assertEqual(ids["cofdraw-tppa"], 1)
        self.assertEqual(ids["incorporated-junction"], 1)
        self.assertFalse([name for name,count in ids.items() if count > 1])
        self.assertFalse(any(e.tag.endswith("}image") for e in root.iter()))
        self.assertEqual(root.get("width"), "468pt")

    def test_worked_pdf_keeps_full_resolution_figures(self):
        import fitz
        from PIL import Image

        with fitz.open(ROOT / "templates/worked-report.pdf") as proof:
            self.assertEqual(len(proof), 2)
            placed = proof[1].get_image_info()
            self.assertEqual(len(placed), 2)
            for image, filename in zip(placed, ("paired-loadings.png", "effect-thresholds.png")):
                with Image.open(ROOT / "examples" / filename) as original:
                    self.assertEqual((image["width"], image["height"]), original.size)
                left, _, right, _ = image["bbox"]
                self.assertAlmostEqual((right - left) / 72, 6.5, places=2)

    def test_registered_palettes(self):
        self.assertEqual(tuple(len(palette(i)) for i in range(1,8)), (8,5,5,7,7,7,7))
        self.assertEqual(palette(5)[0], "#DCE4F2")
        self.assertEqual(palette(7)[-1], "#414141")

    def test_article_architecture_checks_prose_in_its_own_section(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "article.md"
            p.write_text("## Abstract\n\nAn initial chemical premise connects two otherwise separate measurements.\n\n"
                         "Herein the second paragraph puts the premise in the wrong section.\n\n"
                         "## Introduction\n\nHitherto the mixture obscured individual contributions to the final spectrum.\n\n"
                         "Herein, we compare (i) species and (iii) their observed abundance.\n\n"
                         "## Concluding Remarks\n\nConceptually, the protocol resolves contributions from two populations.\n",
                         encoding="utf8")
            problems = [msg for _,msg in full_article_notes(article_sections(p)) + inspect(p)]
            for part in ("one continuous paragraph", "reserve Herein", "ordered (i)", "chemical finding", "include hitherto"):
                self.assertTrue(any(part in msg for msg in problems), part)
        for ext in ("md","docx"):
            self.assertFalse(full_article_notes(article_sections(ROOT/f"templates/worked-report.{ext}")))


if __name__ == "__main__":
    unittest.main()
