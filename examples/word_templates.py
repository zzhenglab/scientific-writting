"""Start a manuscript pair from verified Word masters or the author's latest files."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

from docx.oxml import OxmlElement
from docx.oxml.ns import qn

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
NAMES = {"main": "Main_Text.docx", "si": "Supporting_Information.docx"}


def master(role):
    record = json.loads((TEMPLATES / "word-masters.json").read_text(encoding="utf8"))[role]
    path = TEMPLATES / record["file"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
        raise ValueError(f"Unexpected contents of the {role} master: {path.name}")
    return path


def start_pair(destination, main=None, si=None):
    """Copy both inputs verbatim. Existing drafts take precedence for their own role."""
    from zipfile import ZipFile

    folder = Path(destination).resolve()
    inputs = (Path(main) if main else master("main"), Path(si) if si else master("si"))
    targets = tuple(folder / name for name in NAMES.values())
    if inputs[0].samefile(inputs[1]):
        raise ValueError("Supply distinct article and SI documents.")
    for path in inputs:
        with ZipFile(path) as doc:
            doc.getinfo("word/document.xml")
    for target in targets:
        if target.exists():
            raise FileExistsError(f"Choose a new output folder to preserve {target}")
    folder.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for source, target in zip(inputs, targets):
            with target.open("xb") as out:
                created.append(target)
                with source.open("rb") as inp:
                    shutil.copyfileobj(inp, out)
    except Exception:
        for path in created:
            path.unlink()
        raise
    return targets


def clear_scaffold(doc):
    """Clear instructional content of a fresh template copy, retaining its final section."""
    body = doc._element.body
    for element in list(body):
        if element.tag != qn("w:sectPr"):
            body.remove(element)


def xml(tag, **attrs):
    element = OxmlElement("w:" + tag)
    for key, value in attrs.items():
        element.set(qn("w:" + key), str(value))
    return element


def native_field(paragraph, instruction, cached):
    """Create a refreshable Word field with a readable saved value."""
    paragraph.add_run()._r.append(xml("fldChar", fldCharType="begin"))
    code = xml("instrText")
    code.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    code.text = " " + instruction + " "
    paragraph.add_run()._r.append(code)
    paragraph.add_run()._r.append(xml("fldChar", fldCharType="separate"))
    paragraph.add_run(str(cached))
    paragraph.add_run()._r.append(xml("fldChar", fldCharType="end"))


def bookmark(paragraph, name, identifier, text):
    paragraph._p.append(xml("bookmarkStart", id=identifier, name=name))
    paragraph.add_run(text)
    paragraph._p.append(xml("bookmarkEnd", id=identifier))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--main", type=Path, help="Latest author-edited article for revision")
    parser.add_argument("--si", type=Path, help="Latest author-edited SI for revision")
    args = parser.parse_args()
    print(*start_pair(args.destination, args.main, args.si), sep="\n")
