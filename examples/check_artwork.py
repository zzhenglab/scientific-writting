"""Check an SVG and PNG export pair at final publication dimensions."""
import argparse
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


def inspect(stem,panels):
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
    return sorted(set(issues))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("stem",type=Path)
    p.add_argument("--panels",help="Expected lowercase letters in the paired export")
    args=p.parse_args();found=inspect(args.stem,args.panels)
    for msg in found:print(msg)
    if found:raise SystemExit(1)
    print("SVG and PNG geometry, resolution, editable labels and installed fonts verified.")
