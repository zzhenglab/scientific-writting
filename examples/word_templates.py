"""Build the editable ACS article and MOFinder-style SI with native Word fields."""
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = Path(__file__).resolve().parents[1] / "templates"
BLACK = RGBColor.from_string("000000")
BLUE = RGBColor.from_string("294FA4")
SECTIONS = [
    ("General Methods and Materials", None),
    ("Synthetic Procedures", "[Identify the reagents, quantities, order of addition, workup, activation and yield for each preparation. Give the material identity used in subsequent measurements.]"),
    ("Computational Study of [Framework]", "[Identify the structural model, unit cell, guest and charge state. Give the Hamiltonian or force field, boundary conditions, sampling protocol, independent unit, uncertainty estimate and convergence criterion.]"),
    ("Scanning Electron Microscopy", "[Report the specimen preparation, instrument, beam conditions and scale calibration. State how the imaged fields were selected.]"),
    ("Single-Crystal X-Ray Diffraction Analysis", "[Identify the crystal, temperature, wavelength, integration, absorption correction and refinement. Describe disorder, occupancies, restraints and the deposition record applicable to this structure.]"),
    ("Powder X-Ray Diffraction Analysis", "[Identify the specimen state, radiation, angular range and step size. Specify comparison patterns, background treatment and any refinement.]"),
    ("Thermogravimetric Analysis", "[State sample pretreatment, initial mass, atmosphere, gas flow, ramp and temperature range. Identify how the mass baseline and reported transitions were determined.]"),
    ("Nitrogen Sorption Analysis", "[Give the activation procedure, sample mass, measurement temperature, pressure interval, equilibration rule and basis for any derived quantity.]"),
    ("Water Sorption Analysis", "[Give temperature, humidity calibration, equilibration criterion and the order of adsorption, desorption and regeneration. Specify how the returned mass or uptake was normalized.]"),
    ("References", "[Insert the bibliography from the sources cited in this Supporting Information and refresh it in Zotero before final pagination.]"),
]


def xml(tag, **attrs):
    element = OxmlElement("w:" + tag)
    for key, value in attrs.items():
        element.set(qn("w:" + key), str(value))
    return element


def native_field(p, instruction, cached):
    p.add_run()._r.append(xml("fldChar", fldCharType="begin"))
    code = xml("instrText")
    code.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    code.text = " " + instruction + " "
    p.add_run()._r.append(code)
    p.add_run()._r.append(xml("fldChar", fldCharType="separate"))
    p.add_run(str(cached))
    p.add_run()._r.append(xml("fldChar", fldCharType="end"))


def bookmark(p, name, identifier, text):
    p._p.append(xml("bookmarkStart", id=identifier, name=name))
    p.add_run(text)
    p._p.append(xml("bookmarkEnd", id=identifier))


def add_style(doc, name, size=12, bold=False, italic=False):
    st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    st.base_style = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(size)
    st.font.color.rgb = BLACK
    st.font.bold, st.font.italic = bold, italic
    return st


def setup(kind):
    doc = Document()
    doc.core_properties.title = "ACS manuscript template" if kind == "main" else "Supporting Information template"
    doc.core_properties.author = "Zheng Lab"
    doc.core_properties.comments = ""
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)
    s.footer_distance = Inches(.5)
    base = doc.styles["Normal"]
    base.font.name = "Times New Roman"
    base.font.size, base.font.color.rgb = Pt(12), BLACK
    fmt = base.paragraph_format
    fmt.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    fmt.space_after = Pt(12 if kind == "main" else 6)
    fmt.line_spacing = 2 if kind == "main" else 1.15
    return doc


def line(doc, style, text=""):
    return doc.add_paragraph(text, style=style)


def identity(doc, kind):
    main = kind == "main"
    title = add_style(doc, "BA Title" if main else "SI Title", 22 if main else 14, bold=not main)
    title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT if main else WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(36 if main else 0)
    title.paragraph_format.space_after = Pt(18 if main else 6)
    line(doc, title, "[Manuscript title]" if main else "Supporting Information")
    if not main:
        line(doc, title, "[Manuscript title]")
    author = add_style(doc, "BB Author Name" if main else "SI Authors", italic=main)
    aff = add_style(doc, "BC Author Address" if main else "SI Affiliations")
    for style in (author, aff):
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if main else WD_ALIGN_PARAGRAPH.CENTER
        if not main:
            style.paragraph_format.line_spacing = 1
            style.paragraph_format.space_after = Pt(4)
    p = line(doc, author)
    p.add_run("[First author]")
    p.add_run("1").font.superscript = True
    p.add_run(", [Corresponding author]")
    p.add_run("1,2,*").font.superscript = True
    for n in (1, 2):
        p = line(doc, aff)
        p.add_run(str(n)).font.superscript = True
        p.add_run("[Department or institute, institution, city, postal code, country]")
    line(doc, aff, "*Corresponding author: [email address]")


def make_article():
    doc = setup("main")
    identity(doc, "main")
    h = add_style(doc, "ACS Section", bold=True)
    h.paragraph_format.space_before = Pt(18)
    h.paragraph_format.space_after = Pt(18)
    h.paragraph_format.keep_with_next = True
    h._element.get_or_add_pPr().append(xml("outlineLvl", val="0"))
    sub = add_style(doc, "ACS Subheading", bold=True)
    sub.paragraph_format.keep_with_next = True
    sub.paragraph_format.space_after = Pt(0)
    body = add_style(doc, "TA Main Text")
    body.paragraph_format.first_line_indent = Pt(10.1)
    line(doc, h, "ABSTRACT")
    doc.add_paragraph("[Introduce the chemical opportunity, give the decisive comparison under its conditions, and state what the finding makes possible.]")
    doc.add_paragraph("Keywords: [keyword], [keyword], [keyword]")
    line(doc, h, "INTRODUCTION")
    line(doc, body, "[Introduce the chemical system, the observation that existing measurements leave unresolved, and the consequence of resolving it.]")
    line(doc, body, "Herein, we examine [scientific relationship] through (i) [first comparison], (ii) [second comparison], and (iii) [discriminating test].")
    line(doc, h, "RESULTS AND DISCUSSION")
    p = line(doc, body)
    for i, t in enumerate(("[State the observation in ", "Figure 1", ", its qualified population in ", "Table S1", ", and the conditions under which the comparison applies ", "(Supporting Information, Section S1)", ".]")):
        r = p.add_run(t)
        if i in (1, 3, 5):
            r.font.color.rgb = BLUE
    line(doc, h, "Concluding Remarks")
    line(doc, body, "[Name the comparison that resolves a distinction hitherto inaccessible in the stated measurement, and identify the chemical prediction it makes testable.]")
    line(doc, h, "■ ASSOCIATED CONTENT")
    line(doc, sub, "Supporting Information")
    doc.add_paragraph("The Supporting Information is available free of charge at [ACS article URL].")
    doc.add_paragraph("[Methods, characterization, additional measurements and analysis supplied with this article] (PDF)")
    doc.add_paragraph("[Machine-readable structures, simulation inputs or tabulated measurements supplied with this article] (ZIP)")
    line(doc, sub, "Data Availability Statement")
    doc.add_paragraph("[Identify the deposited data and code, the repository or accession, and its persistent link or version.]")
    line(doc, h, "■ AUTHOR INFORMATION")
    for heading, text in [
        ("Corresponding Author", "[Name, affiliation, email and verified ORCID if used.]"),
        ("Authors", "[List the authors and their verified affiliations in the order on the title page.]"),
        ("Author Contributions", "[Enter the contributions approved by the authors.]"),
        ("Notes", "[Enter the competing-interest declaration approved by the authors.]"),
    ]:
        line(doc, sub, heading)
        doc.add_paragraph(text)
    line(doc, h, "■ ACKNOWLEDGMENT")
    doc.add_paragraph("[List the funding sources, award numbers, facilities and acknowledgments specific to this work.]")
    line(doc, h, "■ REFERENCES")
    doc.add_paragraph("[Insert the live Zotero bibliography in the citation style required by the journal.]")
    doc.save(OUT / "acs-manuscript.docx")


def make_si():
    doc = setup("si")
    identity(doc, "si")
    h = add_style(doc, "SI Section", bold=True)
    h.paragraph_format.page_break_before = True
    h.paragraph_format.keep_with_next = True
    h.paragraph_format.space_after = Pt(12)
    h._element.get_or_add_pPr().append(xml("outlineLvl", val="0"))
    sub = add_style(doc, "SI Subheading")
    sub.font.underline = True
    sub.paragraph_format.keep_with_next = True
    toc_title = add_style(doc, "SI Contents Title", 14, bold=True)
    toc_title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    toc_title.paragraph_format.space_before = Pt(14)
    toc = add_style(doc, "SI Contents Entry")
    toc.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    toc.paragraph_format.space_after = Pt(5)
    line(doc, toc_title, "Table of Contents")
    for n, (title, _) in enumerate(SECTIONS, 1):
        p = line(doc, toc)
        native_field(p, f"REF SISection{n} \\h", f"Section S{n}. {title}")
        p.add_run("\tS")
        native_field(p, f"PAGEREF SISection{n} \\h", n + 1)
    foot = doc.sections[0].footer.paragraphs[0]
    foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    foot.add_run("S")
    native_field(foot, "PAGE", 1)
    for n, (title, text) in enumerate(SECTIONS, 1):
        p = line(doc, h)
        bookmark(p, f"SISection{n}", n, f"Section S{n}. {title}")
        if text:
            doc.add_paragraph(text)
        if n == 1:
            for label, guidance in [
                ("Chemicals", "[Report the supplier, purity and any further purification of the reagents and gases used.]"),
                ("Analytical Techniques", "[Distinguish newly measured data from published data. Identify the instrument, specimen, calibration and acquisition conditions that determine each reported quantity.]"),
                ("Computational Methods", "[Give the prepared coordinates, model, boundary conditions, software and convergence tests used in this study. Detailed calculation settings appear in Section S3.]"),
            ]:
                line(doc, sub, label)
                doc.add_paragraph(guidance)
            p = doc.add_paragraph()
            p.add_run("Table S1.").bold = True
            p.add_run(" Identity and preparation of the specimens used for characterization.")
            p.paragraph_format.keep_with_next = True
            table = doc.add_table(rows=2, cols=3)
            table.style = "Table Grid"
            for row, values in zip(table.rows, (("Specimen", "Preparation", "Measurement"), ("[identifier]", "[conditions]", "[observable]"))):
                for cell, value in zip(row.cells, values):
                    cell.text = value
        if n == 6:
            doc.add_paragraph("[Insert the final diffraction figure here.]")
            cap = doc.add_paragraph()
            cap.add_run("Figure S1.").bold = True
            cap.add_run(" Powder diffraction patterns for the paired preparations. (a) Activated material. (b) Recovered material measured under the same conditions.")
    from word_references import format_doc
    output = OUT / "supporting-information.docx"
    doc.save(output)
    format_doc(output, output, "si")


if __name__ == "__main__":
    make_article()
    make_si()
