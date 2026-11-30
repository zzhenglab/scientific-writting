"""Apply laboratory cross-reference colors without rebuilding paragraphs or Zotero fields."""
import argparse
from copy import deepcopy
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SPACE = "{http://www.w3.org/XML/1998/namespace}space"
ITEM = r"S?\d+(?:[a-z](?![a-z]))?"
RANGE = rf"{ITEM}(?:\s*[-–−]\s*(?:{ITEM}|[a-z]\b))?"
CALLOUT = re.compile(
    rf"\(Supporting Information,\s+Section S\d+(?:\.\d+)*\)"
    rf"|\b(?:Figures?|Figs?\.|Tables?|Schemes?)\s+{RANGE}(?:\s*(?:,\s*(?:and\s+)?|\s+and\s+|&\s*){RANGE})*"
    r"|\bSection S\d+(?:\.\d+)*", re.IGNORECASE)
IDENTIFIER = re.compile(r"^\s*(?:Figure|Fig\.|Table|Scheme)\s+S?\d+[a-z]?\s*\.", re.I)


def paint(run, color):
    prop = run.find(W + "rPr")
    if prop is None:
        prop = etree.Element(W + "rPr")
        run.insert(0, prop)
    existing = prop.find(W + "color")
    if existing is None:
        # python-docx inserts color in the schema-defined order among run properties.
        from docx.oxml.parser import parse_xml
        ordered = parse_xml(etree.tostring(prop))
        ordered.get_or_add_color()
        prop.getparent().replace(prop, ordered)
        existing = ordered.find(W + "color")
    existing.attrib.clear()
    existing.set(W + "val", color)


def visible_segments(paragraph, field_stack):
    pieces, offsets = [], {}
    length = 0

    def visit(node):
        nonlocal length
        tag = node.tag
        if tag in {W + "del", W + "moveFrom", W + "drawing", W + "pict", W + "object", W + "txbxContent"}:
            pieces.append("\0")
            length += 1
            return
        if tag == W + "fldSimple" and re.search(r"ZOTERO|CSL_(?:CITATION|BIBLIOGRAPHY)", node.get(W + "instr", ""), re.I):
            pieces.append("\0")
            length += 1
            return
        if tag == W + "fldChar":
            kind = node.get(W + "fldCharType")
            if kind == "begin":
                field_stack.append(["", False])
            elif kind == "separate" and field_stack:
                field_stack[-1][1] = True
            elif kind == "end" and field_stack:
                field_stack.pop()
        elif tag == W + "instrText" and field_stack:
            field_stack[-1][0] += node.text or ""
        elif tag == W + "t" and node.getparent().tag == W + "r":
            text = node.text or ""
            protected = any(not result or re.search(r"ZOTERO|CSL_(?:CITATION|BIBLIOGRAPHY)", code, re.I)
                            for code, result in field_stack)
            pieces.append("\0" * len(text) if protected else text)
            if not protected:
                offsets[node] = length
            length += len(text)
        elif tag in {W + "tab", W + "br", W + "cr"}:
            pieces.append("\0")
            length += 1
        else:
            for child in node:
                visit(child)

    visit(paragraph)
    return "".join(pieces), offsets


def split_run(run, marks, color):
    """Split only affected text boundaries. Keep tabs, fields, revisions and links in place."""
    properties = run.find(W + "rPr")
    groups = []
    any_change = False
    for child in list(run):
        if child is properties:
            continue
        cuts = marks.get(child, [])
        if not cuts:
            groups.append((False, deepcopy(child)))
            continue
        value = child.text or ""
        cursor = 0
        for start, end in cuts:
            for left, right, apply in ((cursor, start, False), (start, end, True)):
                if right > left:
                    part = deepcopy(child)
                    part.text = value[left:right]
                    if part.text != part.text.strip():
                        part.set(SPACE, "preserve")
                    groups.append((apply, part))
            cursor = end
        if cursor < len(value):
            part = deepcopy(child)
            part.text = value[cursor:]
            if part.text != part.text.strip():
                part.set(SPACE, "preserve")
            groups.append((False, part))
        any_change = True
    if not any_change:
        return
    previous = None
    for mode, child in groups:
        if previous != mode:
            piece = etree.Element(run.tag, attrib=dict(run.attrib), nsmap=run.nsmap)
            if properties is not None:
                piece.append(deepcopy(properties))
            if mode:
                paint(piece, color)
            run.addprevious(piece)
            previous = mode
        piece.append(child)
    run.getparent().remove(run)


def paragraphs_with_callouts(tree):
    field_stack = []
    for p in tree.iter(W + "p"):
        if any(q.tag in {W + "p", W + "del", W + "moveFrom"} for q in p.iterancestors()):
            continue
        text, offsets = visible_segments(p, field_stack)
        if re.fullmatch(r"(?:Section S[0-9]+[.]\s*)?(?:References|Bibliography)", text.strip(" ■\t"), re.I):
            break
        label = IDENTIFIER.match(text)
        matches = [m for m in CALLOUT.finditer(text) if not label or m.start() >= label.end()]
        if matches:
            yield text, matches, offsets


def color_reader(archive):
    """Resolve the colors used by ordinary Word paragraph and character styles."""
    styles = (etree.fromstring(archive.read("word/styles.xml")) if "word/styles.xml" in archive.namelist()
              else etree.Element(W + "styles"))
    by_id = {st.get(W + "styleId"): st for st in styles.findall(W + "style")}
    defaults = styles.find(W + "docDefaults/" + W + "rPrDefault/" + W + "rPr/" + W + "color")
    normal = next((st.get(W + "styleId") for st in by_id.values()
                   if st.get(W + "type") == "paragraph" and st.get(W + "default") == "1"), None)
    theme = {}
    if "word/theme/theme1.xml" in archive.namelist():
        drawing = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        scheme = etree.fromstring(archive.read("word/theme/theme1.xml")).find(".//" + drawing + "clrScheme")
        if scheme is not None:
            for entry in scheme:
                if len(entry):
                    child = entry[0]
                    theme[etree.QName(entry).localname] = child.get("lastClr") or child.get("val")
    aliases = {"dark1": "dk1", "light1": "lt1", "dark2": "dk2", "light2": "lt2",
               "text1": "dk1", "background1": "lt1", "text2": "dk2", "background2": "lt2",
               "hyperlink": "hlink", "followedHyperlink": "folHlink"}

    def from_style(style_id):
        visited = set()
        while style_id in by_id and style_id not in visited:
            visited.add(style_id)
            style = by_id[style_id]
            color = style.find(W + "rPr/" + W + "color")
            if color is not None:
                return color
            base = style.find(W + "basedOn")
            style_id = base.get(W + "val") if base is not None else None
        return None

    def read(node):
        run = node.getparent()
        paragraph = next(parent for parent in run.iterancestors(W + "p"))
        color = run.find(W + "rPr/" + W + "color")
        if color is None:
            st = run.find(W + "rPr/" + W + "rStyle")
            if st is not None:
                color = from_style(st.get(W + "val"))
        if color is None:
            st = paragraph.find(W + "pPr/" + W + "pStyle")
            color = from_style(st.get(W + "val") if st is not None else normal)
        if color is None:
            color = defaults
        if color is None:
            return "000000"
        key = color.get(W + "themeColor")
        if key:
            if color.get(W + "themeTint") or color.get(W + "themeShade"):
                return "theme tint or shade"
            val = theme.get(aliases.get(key, key))
        else:
            val = color.get(W + "val", "auto")
        return "000000" if val == "auto" else (val or "").upper()
    return read


def audit_doc(source, kind):
    """Check callout colors and the article's full parenthetical SI section references."""
    desired = "294FA4" if kind == "main" else "000000"
    with ZipFile(source) as archive:
        root = etree.fromstring(archive.read("word/document.xml"))
        color_of = color_reader(archive)
    for text, matches, offsets in paragraphs_with_callouts(root):
        for match in matches:
            phrase = match.group()
            if kind == "main" and re.match(r"Section S", phrase, re.I):
                yield f"Use (Supporting Information, {phrase}) in the article."
            if kind == "main" and phrase.startswith("(") and not re.fullmatch(r"\(Supporting Information, Section S\d+(?:\.\d+)*\)", phrase):
                yield f"Check spelling, spacing and case of {phrase}."
            for node, pos in offsets.items():
                if pos >= match.end() or pos + len(node.text or "") <= match.start():
                    continue
                if color_of(node) != desired:
                    yield f"Verify #{desired} on {phrase}."
                    break


def format_doc(source, target, kind):
    color = "294FA4" if kind == "main" else "000000"
    with ZipFile(source) as src:
        tree = etree.fromstring(src.read("word/document.xml"))
        changes = 0
        for text, matches, offsets in paragraphs_with_callouts(tree):
            spans = [m.span() for m in matches]
            marks = {}
            targets = set()
            for node, pos in offsets.items():
                end = pos + len(node.text or "")
                cuts = [(max(a, pos) - pos, min(b, end) - pos) for a, b in spans if a < end and b > pos]
                if cuts:
                    marks[node] = cuts
                    targets.add(node.getparent())
            for run in targets:
                split_run(run, marks, color)
            changes += len(spans)
        target.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=target.parent, suffix=".docx", delete=False) as tmp:
            staged = Path(tmp.name)
        try:
            with ZipFile(staged, "w") as out:
                for item in src.infolist():
                    content = etree.tostring(tree, encoding="UTF-8", xml_declaration=True, standalone=True) if item.filename == "word/document.xml" else src.read(item)
                    out.writestr(item, content)
        except BaseException:
            staged.unlink(missing_ok=True)
            raise
    try:
        staged.replace(target)
    finally:
        staged.unlink(missing_ok=True)
    return changes


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("source", type=Path)
    arg.add_argument("target", type=Path, nargs="?")
    arg.add_argument("--check", action="store_true", help="Check callout colors and the wording of SI section references.")
    arg.add_argument("--kind", choices=("main", "si"), required=True)
    opt = arg.parse_args()
    if opt.check:
        findings = list(audit_doc(opt.source, opt.kind))
        for issue in findings:
            print(issue)
        print(f"{len(findings)} formatting checks require attention")
        raise SystemExit(bool(findings))
    if opt.target is None:
        arg.error("Provide an output Word file or use --check.")
    print(f"{format_doc(opt.source, opt.target, opt.kind)} cross-references formatted")
