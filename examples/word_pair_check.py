"""Inspect the saved, editable article and SI, optionally comparing native fields to Word's PDF."""
from pathlib import Path
import re
from zipfile import ZipFile

from lxml import etree as ET
from word_templates import master
from word_references import audit_doc, CALLOUT

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def prop(element, local):
    return element.get(W + local, "")


def words(p):
    return "".join(t.text or "" for t in p.iter(W + "t"))


def style_id(p):
    style = p.find(W + "pPr/" + W + "pStyle")
    return prop(style, "val") if style is not None else "Normal"


def effective_style(style_id, definitions, root):
    """Resolve inherited formatting, ignoring Word rewriting redundant direct properties."""
    result = {}
    toggle = {"b", "i", "bCs", "iCs", "smallCaps", "caps", "strike", "vanish",
              "keepNext", "keepLines", "pageBreakBefore", "widowControl"}

    def apply(group, container):
        if container is None:
            return
        for prop_node in container:
            key = ET.QName(prop_node).localname
            attrs = {ET.QName(k).localname: v for k, v in prop_node.attrib.items()}
            if key in toggle:
                result[(group, key, "on")] = attrs.get("val", "1") not in ("0", "false", "off")
            elif len(prop_node):
                result[(group, key, "children")] = tuple(
                    (ET.QName(c).localname, tuple(sorted(c.attrib.items()))) for c in prop_node)
            else:
                for name, value in attrs.items():
                    result[(group, key, name)] = value

    defaults = root.find(W+"docDefaults")
    for group in ("rPr", "pPr"):
        if defaults is not None:
            apply(group, defaults.find(W+group+"Default/"+W+group))
    lineage = []
    key = style_id
    while key in definitions and key not in lineage:
        lineage.append(key)
        base = definitions[key].find(W+"basedOn")
        key = prop(base,"val") if base is not None else None
    for key in reversed(lineage):
        for group in ("rPr", "pPr"):
            apply(group, definitions[key].find(W+group))
    return {k:v for k,v in result.items() if v is not False}


def inspect_saved(path, role):
    issues = []
    with ZipFile(path) as package, ZipFile(master(role)) as seed:
        doc = ET.fromstring(package.read("word/document.xml"))
        body = doc.find(W + "body")
        original = ET.fromstring(seed.read("word/document.xml"))
        paragraphs = body.findall(W + "p")
        st = ET.fromstring(package.read("word/styles.xml"))
        base = ET.fromstring(seed.read("word/styles.xml"))
        styles = {prop(s, "styleId"): s for s in st.findall(W + "style")}
        expected = {prop(s, "styleId"): s for s in base.findall(W + "style")}
        used = {style_id(p) for p in paragraphs}
        for key in used & expected.keys():
            if key not in styles or effective_style(key, styles, st) != effective_style(key, expected, base):
                issues.append(f"{role}: template-defined style properties changed for {key}")
        geom = ("pgSz", "pgMar", "cols")
        source_sec = original.find(W + "body/" + W + "sectPr")
        for sec in body.iter(W + "sectPr"):
            for tag in geom:
                a, b = sec.find(W + tag), source_sec.find(W + tag)
                if (a is None) != (b is None) or (a is not None and a.attrib != b.attrib):
                    issues.append(f"{role}: {tag} differs from its master; review any intentional section override")
        title = "BATitle" if role == "main" else "SITitle"
        if title not in used:
            issues.append(f"{role}: missing the title block of its own master")
        if role == "main":
            sample = next(p for p in original.find(W+"body").findall(W+"p") if style_id(p) == title)
            for p in paragraphs:
                if style_id(p) != title:
                    continue
                size = effective_style(title,expected,base).get(("rPr","sz","val"))
                jc = sample.find(W+"pPr/"+W+"jc")
                alignment = prop(jc,"val") if jc is not None else ""
                actual = p.find(W+"pPr/"+W+"jc")
                actual_alignment = prop(actual,"val") if actual is not None else effective_style(title,styles,st).get(("pPr","jc","val"),"")
                if actual_alignment != alignment or any(prop(x,"val") != size for x in p.iter(W+"sz")):
                    issues.append("main: title size or paragraph alignment differs from the source title block")
        elif not any(style_id(p) == "SIContentsEntry" for p in paragraphs):
            issues.append("si: missing linked first-page contents")
        footers = [ET.fromstring(package.read(n)) for n in package.namelist()
                   if re.fullmatch(r"word/footer\d+\.xml", n)]
        if not any(re.search(r"\bPAGE\b", "".join(f.itertext())) for f in footers):
            issues.append(f"{role}: missing native running page field")
        if role == "si" and not any("S" in words(f) for f in footers):
            issues.append("si: missing S prefix in the footer")
    bookmarks = {prop(b, "name") for b in doc.iter(W+"bookmarkStart")}
    for code in doc.iter(W + "instrText"):
        ref = re.match(r"\s*(?:REF|PAGEREF)\s+(\w+)", code.text or "")
        if ref and ref[1] not in bookmarks:
            issues.append(f"{role}: unresolved Word bookmark {ref[1]}")
    for p in paragraphs:
        if role == "si" and style_id(p) == "SIContentsEntry":
            instructions = " ".join(n.text or "" for n in p.iter(W+"instrText"))
            refs = re.findall(r"\b(REF|PAGEREF)\s+(\w+)", instructions)
            if len(refs) != 2 or refs[0][0] != "REF" or refs[1] != ("PAGEREF", refs[0][1]):
                issues.append("si: contents row requires native title and page references to the same section")
        label = re.match(r"^(Figure|Table|Scheme) (S?\d+)\.", words(p))
        if label:
            offset = 0
            for r in p.iter(W+"r"):
                text = words(r)
                if not text.strip():
                    offset += len(text)
                    continue
                flag = r.find(W+"rPr/"+W+"b")
                if flag is not None:
                    bold = prop(flag,"val") not in ("0", "false", "off")
                    for j, c in enumerate(text):
                        if not c.isspace() and bold != (offset+j < label.end()):
                            issues.append(f"{role}: inspect weight of {label[0]}"); break
                offset += len(text)
        if any(t in words(p) for t in ("Error! Reference source not found", "Error! Bookmark not defined", "[Manuscript title]")):
            issues.append(f"{role}: unresolved text in a delivery file")
    return paragraphs, issues


def check_pair(article, supplement, proofs=False):
    result = []
    main, issues = inspect_saved(article, "main"); result.extend(issues)
    si, issues = inspect_saved(supplement, "si"); result.extend(issues)
    for role, path in (("main", article), ("si", supplement)):
        result.extend(f"{role}: {note}" for note in audit_doc(path, role))
    for left, right in (("BATitle","SITitle"), ("BBAuthorName","SIAuthors"),
                        ("BCAuthorAddress","SIAffiliations"), ("FACorrespondingAuthorFootnote","SIAffiliations")):
        a = [words(p) for p in main if style_id(p)==left and words(p)]
        b = [words(p) for p in si if style_id(p)==right]
        if left=="FACorrespondingAuthorFootnote":
            a = [s for s in a if "@" in s]
        if not a or not b or any(s not in b for s in a):
            result.append(f"Different article/SI identity in {left}")
    definitions = {m[0] for p in si if (m := re.match(r"(?:Figure|Scheme|Table|Section) S\d+(?:\.\d+)*(?=\.)",words(p)))
                   and style_id(p) != "SIContentsEntry"}
    calls = set()
    for p in main:
        for ref in CALLOUT.finditer(words(p)):
            label = re.search(r"(Fig(?:ure)?|Table|Scheme|Section)",ref[0],re.I)
            if not label:
                continue
            kind = "Figure" if label[1].lower().startswith("fig") else label[1].title()
            for n in re.findall(r"\bS(\d+(?:\.\d+)*)", ref[0]):
                calls.add(f"{kind} S{n}")
            for lo, hi in re.findall(r"\bS(\d+)[a-z]?\s*[-–−]\s*S(\d+)", ref[0]):
                calls.update(f"{kind} S{n}" for n in range(int(lo),int(hi)+1))
    result.extend("Missing SI target: "+s for s in sorted(calls - definitions))
    if proofs:
        import fitz
        for role, path, paragraphs in (("main", article, main), ("si", supplement, si)):
            with fitz.open(Path(path).with_suffix(".pdf")) as pdf:
                page_texts = [page.get_text() for page in pdf]
                text = " ".join(" ".join(page_texts).split())
                for p in paragraphs:
                    item = re.match(r"^(Figure|Table|Scheme) S?\d+\.", words(p))
                    if item and item[0] not in text:
                        result.append(f"{role} PDF missing caption {item[0]}")
                identity = [words(p) for p in paragraphs if style_id(p) in ("BATitle","SITitle")]
                if identity and any(s.replace(" ","").replace("\u00ad","") not in
                                    "".join(page_texts[0].split()).replace("\u00ad","") for s in identity):
                    result.append(f"{role} PDF title differs from the saved title block")
                if role == "main":
                    for index, pg in enumerate(page_texts, 1):
                        if str(index) not in (line.strip() for line in pg.splitlines()):
                            result.append(f"main PDF lacks expected page label {index}")
        for i, page in enumerate(page_texts, 1):
            if f"S{i}" not in [s.strip() for s in page.splitlines()]:
                result.append(f"SI proof lacks page label S{i}")
        for p in si:
            if style_id(p) == "SIContentsEntry":
                title, _, number = words(p).rpartition("S")
                title = title.strip()
                if not number.isdigit() or not 1 <= int(number) <= len(page_texts):
                    result.append(f"Invalid cached page for {title}")
                elif title not in " ".join(page_texts[int(number)-1].split()):
                    result.append(f"Saved contents page differs from rendered page for {title}")
    return result
