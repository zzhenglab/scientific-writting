"""Make an evidence-checked Word example and the effect-size figure from the released data."""
import argparse
import re
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Inches
from word_templates import clear_scaffold, master
from docx.enum.text import WD_ALIGN_PARAGRAPH
from check_artwork import inspect
from document_proof import compile_pdf
from plot import render as render_paired
from word_references import format_doc
from figure_style import COLORS, frame, panel, save, set_style

HERE=Path(__file__).resolve().parent
TEMPLATES=HERE.parent/"templates"


def build(pdf=False):
    data=np.genfromtxt(HERE/"paired-loadings.csv",delimiter=",",names=True,encoding="utf8")
    d=data["CO"]-data["NO"]
    thresholds=np.array([0,.001,.005,.010,.025,.050,.1])
    pos=(d[:,None]>thresholds).sum(axis=0);neg=(d[:,None]<-thresholds).sum(axis=0)
    # This article quotes the fixed release, including a strict threshold at each endpoint.
    if (len(d),tuple(pos[[0,3,5,6]]),tuple(neg[[0,3,5,6]])) != (1581,(1003,286,7,0),(572,248,61,18)):
        raise ValueError("The input comparison has changed. Reconcile the article with the new release.")
    render_paired(data)
    set_style()
    fig,axes=plt.subplots(1,2,figsize=(6.5,2.35))
    fig.subplots_adjust(left=.12,right=.985,bottom=.24,top=.86,wspace=.5)
    for ax,letter in zip(axes,"ab"): frame(ax);panel(ax,letter)
    for counts,label,col,mark in [(pos,"CO",COLORS["mauve"],"o"),(neg,"NO",COLORS["indigo"],"s")]:
        axes[0].plot(thresholds,counts,marker=mark,color=col,label=label)
    axes[0].set(xlabel="Threshold (mmol/g)",ylabel="Preparations")
    axes[0].legend()
    total=pos+neg
    axes[1].plot(thresholds,pos/total,marker="o",color=COLORS["teal"])
    axes[1].axhline(.5,color="#6B7078",ls="--",lw=.8)
    axes[1].set(xlabel="Threshold (mmol/g)",ylabel="Fraction favoring CO",ylim=(-.02,1))
    save(fig,HERE/"effect-thresholds",pdf=False)

    doc=Document(master("main"))
    clear_scaffold(doc)
    md=TEMPLATES.joinpath("worked-report.md").read_text(encoding="utf8").split("## Document and data")[0]
    for block in md.strip().split("\n\n"):
        if block.startswith("# "):
            title=doc.add_paragraph(block[2:],"BA_Title")
            title.alignment=WD_ALIGN_PARAGRAPH.LEFT
        elif block.startswith("## "):doc.add_paragraph(block[3:],"BD_Abstract")
        else:
            body=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",block)
            paragraph=doc.add_paragraph(body,"TA_Main_Text")
            if "released data" in body:paragraph.add_run("1").font.superscript=True
    doc.add_page_break()
    def figure(name,title,description,ident):
        issues = inspect((HERE/name).with_suffix(""), "ab")
        if issues:
            raise ValueError(f"Figure {ident}: " + ", ".join(issues))
        p=doc.add_paragraph();p.add_run().add_picture(str(HERE/name),width=Inches(6.5))
        p.paragraph_format.keep_with_next=True
        cap=doc.add_paragraph(style=next(st for st in doc.styles if st.style_id=="VAFigureCaption0"))
        cap.add_run("Figure "+str(ident)+". ").bold=True
        cap.add_run(title+" "+description).bold=False
    figure("paired-loadings.png","Paired inventories at 298 K and 0.30 bar.",
           "(a) Calculated NO and CO loadings for each preparation. (b) Distribution of CO minus NO loading.",1)
    figure("effect-thresholds.png","Magnitude and direction of the loading contrast.",
           "(a) Number of preparations exceeding each absolute threshold by direction. (b) Fraction favoring CO among preparations retained at that threshold.",2)
    doc.add_heading("References",1)
    doc.add_paragraph("1. Zheng Lab. GasoPhore, release v1.1.0, computational data. https://github.com/zzhenglab/GasoPhore/tree/v1.1.0/data")
    output = TEMPLATES / "worked-report.docx"
    doc.save(output)
    format_doc(output, output, "main")
    if pdf:
        compile_pdf(output, [HERE / "paired-loadings.png", HERE / "effect-thresholds.png"], placed_width=6.5)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="Also compile the current Word file using Word or LibreOffice")
    args = parser.parse_args()
    result = build(pdf=args.pdf)
    print(f"Updated both figures and {result.name}" + (" and its PDF proof." if args.pdf else ". Use --pdf to refresh the PDF proof."))
