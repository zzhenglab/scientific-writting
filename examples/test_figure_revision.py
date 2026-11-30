"""Check manuscript figure regressions at composition and document placement."""
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

import fitz
import matplotlib.pyplot as plt
from PIL import Image

from check_artwork import revision_issues, placed_heading_issues
from document_proof import restore_figure_resolution
from figure_style import check_manuscript_titles


class ManuscriptFigures(unittest.TestCase):
    def test_titles_at_multiple_composition_levels(self):
        fig = plt.figure()
        self.addCleanup(plt.close, fig)
        sub = fig.subfigures(1, 1)
        ax = sub.subplots()
        ax.set_xlabel("MeOH")
        check_manuscript_titles(fig)
        for loc in ("left", "center", "right"):
            ax.set_title("A result", loc=loc, weight="normal")
            with self.assertRaisesRegex(ValueError, "panel heading"):
                check_manuscript_titles(fig)
            ax.set_title("", loc=loc)
        fig.suptitle("Plate title", weight="bold")
        with self.assertRaisesRegex(ValueError, "figure title"):
            check_manuscript_titles(fig)
        fig.suptitle("")
        sub.suptitle("Headline", weight="normal")
        with self.assertRaisesRegex(ValueError, "figure title"):
            check_manuscript_titles(fig)

    def test_molecular_scale_survives_placement(self):
        from rdkit import Chem
        from reticular_drawing import colored_graph

        molecule = Chem.MolFromSmiles("CCCCCCCCCC")
        colored_graph(molecule, (650, 280), lambda mol: [], nature_units_per_pt=350/72)
        with self.assertRaisesRegex(ValueError, "selected bond length"):
            colored_graph(molecule, (100, 100), lambda mol: [], nature_units_per_pt=350/72)

    def test_assembled_text_and_treatment_color(self):
        svg = ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg"><text>MeOH</text>'
                            '<g id="methanol"><path style="stroke: #56669E"/></g></svg>')
        record = {"required_text": ["MeOH"], "removed_text": ["Peak returns"],
                  "marks": [{"id":"methanol", "property":"stroke", "color":"#56669E"}]}
        self.assertEqual(revision_issues(svg, record), [])
        text = ET.SubElement(svg, "{http://www.w3.org/2000/svg}text")
        text.text = "Peak returns after exchange"
        svg[1][0].set("style", "stroke:#50B9AE")
        self.assertEqual(len(revision_issues(svg, record)), 2)

    def test_late_pdf_heading_excludes_caption(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "assembled.pdf"
            with fitz.open() as doc:
                page = doc.new_page()
                page.insert_text((50,70),"Peak returns")
                page.insert_text((50,100),"MeOH")
                page.insert_text((50,160),"The peak returns after treatment.")
                doc.save(path)
            self.assertTrue(placed_heading_issues(path,1,(45,50,300,130),["Peak returns"]))
            self.assertEqual(placed_heading_issues(path,1,(45,84,300,130),["Peak returns"]),[])

    def test_width_and_stretch_on_compiled_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            png = base / "figure.png"
            Image.new("RGB", (600, 200), "white").save(png)
            for width, height, message in ((400, 133, "width"), (468, 200, "stretched")):
                with fitz.open() as doc:
                    page = doc.new_page()
                    page.insert_image(fitz.Rect(0,0,width,height), filename=str(png), keep_proportion=False)
                    doc.save(base/"placed.pdf")
                with self.assertRaisesRegex(ValueError, message):
                    restore_figure_resolution(base/"placed.pdf", [png], base/"checked.pdf", 6.5)
