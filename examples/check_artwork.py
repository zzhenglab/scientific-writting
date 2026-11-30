"""Check an SVG and PNG export pair at final publication dimensions."""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from PIL import Image
from matplotlib import font_manager

SVG="{http://www.w3.org/2000/svg}"

def points(value):
    m=re.fullmatch(r"([\d.]+)(pt|in|mm|cm|px)?",value)
    if not m:raise ValueError(f"Unsupported physical dimension {value}")
    scale={"pt":1,"in":72,"mm":72/25.4,"cm":72/2.54,"px":.75,None:.75}
    return float(m[1])*scale[m[2]]


def revision_issues(root, decisions):
    """Check approved labels and named SVG marks after external composition."""
    def normalized(text):
        return " ".join(text.split()).casefold()

    labels = {normalized("".join(t.itertext())) for t in root.iter(SVG+"text")}
    issues = []
    for label in decisions.get("required_text", []):
        if normalized(label) not in labels:
            issues.append("missing approved label: " + label)
    for label in decisions.get("removed_text", []):
        if any(normalized(label) in actual for actual in labels):
            issues.append("removed heading present: " + label)
    for mark in decisions.get("marks", []):
        groups = [node for node in root.iter() if node.get("id") == mark["id"]]
        if len(groups) != 1:
            issues.append("missing or repeated mark: " + mark["id"])
            continue
        key = mark["property"]
        expected = mark["color"].casefold()
        values = set()
        for node in groups[0].iter():
            style = dict(item.strip().split(":", 1) for item in node.get("style", "").split(";") if ":" in item)
            value = style.get(key, node.get(key, "")).strip().casefold()
            if value and value != "none":
                values.add(value)
        if values != {expected}:
            issues.append("changed " + key + " for " + mark["id"])
    return issues


def placed_heading_issues(pdf_path, page_number, bounds, removed_text):
    """Inspect selectable PDF text inside the supplied artwork rectangle, excluding its caption."""
    import fitz

    with fitz.open(pdf_path) as pdf:
        if not 1 <= page_number <= len(pdf):
            raise ValueError("Page number is outside the compiled document")
        page = pdf[page_number-1]
        rect = fitz.Rect(bounds)
        if rect.is_empty or not page.rect.contains(rect):
            raise ValueError("Figure box must lie within the selected page")
        text = " ".join(page.get_text("text", clip=rect).casefold().split())
    if not text:
        return ["no selectable text inside the figure box; inspect raster artwork visually"]
    return ["removed heading in placed artwork: " + label for label in removed_text
            if " ".join(label.casefold().split()) in text]


def inspect(stem,panels,decisions=None):
    issues=[]
    root=ET.parse(stem.with_suffix(".svg")).getroot()
    w=points(root.get("width",""));h=points(root.get("height",""))
    if abs(w-468)>.05:issues.append(f"SVG width {w:g} pt")
    with Image.open(stem.with_suffix(".png")) as im:
        dpi=im.info.get("dpi",(0,0))
        if im.width!=3900 or abs(im.height-600*h/72)>1:issues.append(f"raster geometry {im.size}")
        if any(abs(v-600)>1 for v in dpi):issues.append(f"PNG resolution {dpi}")
    for weight in ["normal","bold"]:
        try:font_manager.findfont(font_manager.FontProperties(family="Arial",weight=weight),fallback_to_default=False)
        except ValueError:issues.append("Arial unavailable: "+weight)
    texts=list(root.iter(SVG+"text"))
    if not texts:issues.append("no editable SVG text")
    for t in texts:
        style=t.get("style","")
        if "Arial" not in style and not any("Arial" in c.get("style","") for c in t):
            issues.append("verify font on text: "+"".join(t.itertext())[:32])
    panel_texts=set()
    for group in root.iter():
        if group.get("id","").startswith("panel-label-"):
            panel_texts.update(group.iter(SVG+"text"))
    for t in texts:
        if t in panel_texts:
            continue
        styles=[t.get("style","")] if t.get("style","") else [span.get("style","") for span in t.iter(SVG+"tspan")]
        sizes={float(value) for style in styles for value in re.findall(r"font-size:\s*([\d.]+)px",style)}
        # Matplotlib uses 5.6 point spans for subscripts to an 8 point base label.
        if not sizes or 8 not in sizes or sizes.difference({8,5.6}):
            issues.append("verify 8 point text: "+"".join(t.itertext()).strip()[:32])
    labels={}
    for g in root.iter():
        if not g.get("id","").startswith("panel-label-"):continue
        letter=g.get("id").split("-")[-1];labels[letter]=labels.get(letter,0)+1
        t=g.find(".//"+SVG+"text")
        if t is None or "".join(t.itertext()).strip()!=letter or not re.search(r"12(?:\.0)?px",t.get("style","")) or not re.search(r"bold|700",t.get("style","")):
            issues.append("panel typography "+letter)
    if panels is not None and (set(labels)!=set(panels) or any(n!=1 for n in labels.values())):
        issues.append(f"expected '{panels}', found {labels}")
    if decisions is not None:
        issues.extend(revision_issues(root, decisions))
    return sorted(set(issues))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("stem",type=Path)
    p.add_argument("--panels",help="Expected lowercase letters in the paired export")
    p.add_argument("--decisions",type=Path,help="Approved text and mark colors recorded for this figure")
    p.add_argument("--placed-pdf",type=Path,help="Compiled proof, for additional vector text checks")
    p.add_argument("--page",type=int,help="One-based PDF page number")
    p.add_argument("--figure-box",type=float,nargs=4,metavar=("LEFT","TOP","RIGHT","BOTTOM"),
                   help="Composed artwork bounds in PDF points, excluding the caption")
    args=p.parse_args()
    if args.placed_pdf or args.page is not None or args.figure_box:
        if not (args.placed_pdf and args.page and args.figure_box and args.decisions):
            p.error("A placed check needs --placed-pdf, --page, --figure-box and --decisions")
    record=json.loads(args.decisions.read_text(encoding="utf8")) if args.decisions else None
    found=inspect(args.stem,args.panels,record)
    if args.placed_pdf:
        found.extend(placed_heading_issues(args.placed_pdf,args.page,args.figure_box,record.get("removed_text",[])))
    for msg in found:print(msg)
    if found:raise SystemExit(1)
    print("SVG and PNG geometry, resolution, editable labels and installed fonts verified.")
