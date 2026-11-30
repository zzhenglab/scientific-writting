"""Build an editable teaching article and SI from the published MOF-LA2-1 archive."""
import argparse
from pathlib import Path
from copy import deepcopy

import gemmi
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Inches

from document_proof import compile_pdf
from figure_style import frame, panel, save, set_style
from graphic_atlas import DATA, bracket, coordination, intervals, isotherm, water_records
from word_references import format_doc
from word_templates import bookmark, clear_scaffold, master, native_field, start_pair

TITLE = "Water filling in two linker configurations of MOF-LA2-1"
AUTHOR = "Scientific Writing Teaching Collection"
AFFILIATION = "Zheng Lab, Washington University in St. Louis"
CONTACT = "Correspondence for the teaching collection: z.z@wustl.edu"
REFERENCE = ("Hanikel, N. et al. MOF Linker Extension Strategy for Enhanced Atmospheric Water "
             "Harvesting. ACS Cent. Sci. 2023, 9, 551–557. https://doi.org/10.1021/acscentsci.3c00018")
SOURCE = "https://doi.org/10.1021/acscentsci.3c00018.s002"


def cite_source(paragraph):
    first = len(paragraph.runs)
    native_field(paragraph, r"REF WaterReference \h", "1")
    for run in paragraph.runs[first:]:
        run.font.superscript = True


def bibliography(doc):
    p = doc.add_paragraph(style="Bibliography")
    bookmark(p, "WaterReference", 50, "1")
    p.add_run(". " + REFERENCE)


def cover(doc, role):
    if role == "si":
        doc.add_paragraph("Supporting Information", "SI Title")
    title = doc.add_paragraph(TITLE, "BA_Title" if role == "main" else "SI Title")
    author = doc.add_paragraph(AUTHOR, "BB_Author_Name" if role == "main" else "SI Authors")
    author.add_run("1,*").font.superscript = True
    aff_style = "BC_Author_Address" if role == "main" else "SI Affiliations"
    aff = doc.add_paragraph(style=aff_style)
    aff.add_run("1").font.superscript = True
    aff.add_run(AFFILIATION)
    if role == "main":
        # The Perspective overrides its centered named styles on the actual title block.
        patterns = Document(master(role)).paragraphs
        for target, source in zip((title, author, aff), patterns[:3]):
            target._p.replace(target._p.pPr, deepcopy(source._p.pPr))
    doc.add_paragraph(CONTACT, "FA_Corresponding_Author_Footnote" if role == "main" else aff_style)


def caption(doc, identifier, description, style):
    p = doc.add_paragraph(style=style)
    p.add_run(identifier + ".").bold = True
    p.add_run(" " + description).bold = False
    p.paragraph_format.keep_together = True
    return p


def figure(doc, image, identifier, description, role):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(image), width=Inches(6.5))
    style_id = "VAFigureCaption0" if role == "main" else "SIFigureCaption"
    style = next(s for s in doc.styles if s.style_id == style_id)
    caption(doc, identifier, description, style)


def plate(folder, records):
    set_style()
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.15), gridspec_kw={"width_ratios": [0.87, 1.13]})
    fig.subplots_adjust(left=.08, right=.985, top=.90, bottom=.26, wspace=.32)
    coordination(a, gemmi.read_small_structure(str(DATA / "zus.cif")))
    frame(b)
    isotherm(b, records)
    for ax, letter in zip((a, b), "ab"):
        panel(ax, letter)
    save(fig, folder / "water-filling", pdf=False)
    fig, ax = plt.subplots(figsize=(6.5, 1.75))
    fig.subplots_adjust(left=.15, right=.94, top=.88, bottom=.34)
    frame(ax)
    intervals(ax, records)
    save(fig, folder / "pressure-intervals", pdf=False)


def article(doc, folder, records):
    clear_scaffold(doc)
    cover(doc, "main")

    def heading(title):
        p = doc.add_paragraph(style="BD_Abstract")
        p.add_run(title).bold = True
        p.paragraph_format.keep_with_next = True
        return p

    def body(text):
        return doc.add_paragraph(text, "TA_Main_Text")

    limits = {name: bracket(r) for name, r in records.items()}
    ranges = {name: f"{v[0]:.3f}–{v[1]:.3f}" for name, v in limits.items()}
    doc.add_paragraph("Keywords: water adsorption, linker configuration, pore filling", "FA_Corresponding_Author_Footnote")
    heading("Abstract").paragraph_format.page_break_before = True
    body("The amount of water retained near saturation gives limited information about the pressure "
         "required to fill a pore. We reexamined deposited water adsorption simulations for two "
         "linker configurations of the aluminum framework MOF-LA2-1. At 298 K, the ENT configuration "
         f"reached 0.30 g of water per gram of framework between relative pressures of {ranges['ent']}, "
         f"whereas ZUS reached the same loading between {ranges['zus']}. The mean-loading pressure "
         "intervals distinguish the two calculated filling profiles at a common loading.")
    heading("Introduction").paragraph_format.page_break_before = True
    intro = body("A water adsorption isotherm records both the amount confined within a framework and the "
         "pressure required to reach that loading. Examining the highest sampled pressure alone "
         "leaves the onset of pore filling unresolved. Published simulations of MOF-LA2-1 provide "
         "two linker configurations with which to examine that distinction at fixed temperature.")
    cite_source(intro)
    body("Herein, we compare the two deposited configurations through (i) their water inventories "
         "at a common upper pressure, (ii) their filling pressures at a common loading, and "
         "(iii) the resolution with which the pressure grid distinguishes those crossings.")
    heading("Results and Discussion")
    body(f"At a relative pressure of {records['ent'][0][-1]:.3f}, the absolute loadings were "
         f"{records['ent'][1][-1]:.3f} and {records['zus'][1][-1]:.3f} g per gram for ENT and ZUS, "
         "respectively. At the lower loading of 0.30 g per gram, ENT reached the threshold first "
         "(Figure 1). The intervals derived from the archived mean loadings remain separated even when each crossing is allowed "
         "to lie anywhere between its two sampled endpoints (Table S1 and Figure S1).")
    figure(doc, folder / "water-filling.png", "Figure 1",
           "Aluminum coordination and simulated water adsorption in MOF-LA2-1. (a) The six nearest "
           "oxygen atoms (pink) surround aluminum (teal) in the deposited ZUS coordinates. "
           "(b) Simulated absolute loadings at 298 K with archived uncertainties and shading over "
           "the two pressure intervals containing the threshold.", "main")
    heading("Concluding Remarks")
    body("Comparing the two isotherms at a common loading distinguishes a pressure interval that "
         "the upper-pressure comparison had hitherto left unresolved. Measurements on specimens "
         "with independently assigned linker configurations could test the predicted ordering.")
    heading("■ ASSOCIATED CONTENT")
    doc.add_paragraph("Supporting Information", "FA_Author_Info_Subtitle")
    body("Source structures, simulation conditions, and sampled pressure intervals (PDF).")
    doc.add_paragraph("Data Availability Statement", "FA_Author_Info_Subtitle")
    body("The original structure coordinates and adsorption records are available in the "
         "authors’ deposited archive. " + SOURCE)
    heading("■ AUTHOR INFORMATION")
    doc.add_paragraph("Correspondence", "FA_Author_Info_Subtitle")
    body(CONTACT)
    doc.add_paragraph("Notes", "FA_Author_Info_Subtitle")
    body("This editable teaching article reanalyzes publicly deposited simulation data.")
    heading("■ REFERENCES")
    bibliography(doc)


def supplement(doc, folder, records):
    clear_scaffold(doc)
    cover(doc, "si")
    doc.add_paragraph("Table of Contents", "SI Contents Title")
    titles = ("Source Structures and Simulation Conditions", "Pressure Intervals and Reference")
    for idx, title in enumerate(titles, 1):
        p = doc.add_paragraph(style="SI Contents Entry")
        native_field(p, f"REF SISection{idx} \\h", f"Section S{idx}. {title}")
        p.add_run("\tS")
        native_field(p, f"PAGEREF SISection{idx} \\h", idx + 1)

    def section(index):
        p = doc.add_paragraph(style="Heading 1")
        p.paragraph_format.page_break_before = True
        bookmark(p, f"SISection{index}", index, f"Section S{index}. {titles[index-1]}")

    section(1)
    doc.add_paragraph("Framework and guest identities", "Heading 2")
    origin = doc.add_paragraph("ZUS and ENT identify two coordinate models of MOF-LA2-1 in the supplementary "
                      "archive of Hanikel and colleagues. The coordination view uses the six nearest "
                      "oxygen sites around the first listed aluminum atom of the ZUS model, including "
                      "neighbors across periodic boundaries. The projection preserves their deposited coordinates.")
    cite_source(origin)
    doc.add_paragraph("Simulated water loadings", "Heading 2")
    doc.add_paragraph("Each adsorption information file reports absolute mass uptake in an isothermal, "
                      "isobaric Gibbs ensemble simulation at 298 K. The records specify the TIP4P water "
                      "model, UFF/TraPPE framework parameters, and Lorentz–Berthelot mixing. We divided "
                      "each recorded pressure by its corresponding saturation pressure and retained "
                      "the archived uncertainty for each loading. The sampled pressures within one "
                      "isotherm describe successive conditions for the same model.")
    section(2)
    ent_p, ent_q, ent_err = records["ent"]
    lower = list(ent_p).index(bracket(records["ent"])[0])
    doc.add_paragraph("For each configuration we selected the adjacent pressures whose loadings "
                      "first straddle 0.30 g per gram. Their separation records the spacing of the "
                      "sampled pressures. Locating a crossing more precisely requires another pressure "
                      "point or an interpolation model. At the lower ENT endpoint the archived mean "
                      f"is {ent_q[lower]:.3f} "
                      f"± {ent_err[lower]:.3f} g per gram. "
                      "The reported uncertainty at that point spans the threshold. The bracket describes "
                      "the sampled means and does not quantify uncertainty in a fitted crossing pressure.")
    p = caption(doc, "Table S1", "Relative pressures bracketing a water loading of 0.30 g per gram.", "Caption")
    p.paragraph_format.keep_with_next = True
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    for cell, text in zip(table.rows[0].cells, ("Configuration", "Pressure points", "Lower P/P₀", "Upper P/P₀")):
        cell.text = text.replace("₀", "")
        if "₀" in text:
            cell.paragraphs[0].add_run("0").font.subscript = True
    for key in ("ent", "zus"):
        lo, hi = bracket(records[key])
        for cell, text in zip(table.add_row().cells, (key.upper(), str(len(records[key][0])), f"{lo:.3f}", f"{hi:.3f}")):
            cell.text = text
    bibliography(doc)
    figure(doc, folder / "pressure-intervals.png", "Figure S1",
           "Adjacent simulated pressures bracketing the same absolute water loading in each configuration.", "si")


def build(folder, pdf=False):
    paths = start_pair(folder)
    folder = paths[0].parent
    records = water_records()
    plate(folder, records)
    for path, writer, role in zip(paths, (article, supplement), ("main", "si")):
        doc = Document(path)
        writer(doc, folder, records)
        doc.save(path)
        format_doc(path, path, role)
        if pdf:
            art = "water-filling.png" if role == "main" else "pressure-intervals.png"
            compile_pdf(path, [folder / art], placed_width=6.5)
    return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()
    print(*build(args.folder, args.pdf), sep="\n")
