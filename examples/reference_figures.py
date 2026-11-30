"""Locate the submitted original or open the corresponding published plate for private study."""
import argparse
from html import escape
from io import BytesIO
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1] / "figure-examples"
PRIVATE = ROOT / "private"


def catalog():
    return json.loads((ROOT / "originals.json").read_text(encoding="utf8"))


def resolve(row, published=False):
    number = row["id"]
    original = PRIVATE / f"submission-{number:02}.png"
    if original.is_file() and not published:
        return original, "supplied original"
    if "source" not in row:
        raise FileNotFoundError("The lab palette board was supplied privately. Place submission-01.png in figure-examples/private. Its color values are available in examples/palettes.py.")
    import requests
    from PIL import Image

    target = PRIVATE / "source-plates" / f"plate-{number:02}.png"
    if target.exists():
        return target, "published plate"
    response = requests.get(row["source"], timeout=45)
    response.raise_for_status()
    if "page" in row:
        import pymupdf

        with pymupdf.open(stream=response.content, filetype="pdf") as doc:
            page = doc[row["page"] - 1]
            region = pymupdf.Rect(row["bounds_pt"]) & page.rect
            image = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=region, alpha=False)
            content = image.tobytes("png")
    else:
        with Image.open(BytesIO(response.content)) as image:
            buffer = BytesIO()
            image.save(buffer, format="PNG")
            content = buffer.getvalue()
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, suffix=".png", delete=False) as tmp:
        staged = Path(tmp.name)
        try:
            tmp.write(content)
        except BaseException:
            tmp.close()
            staged.unlink(missing_ok=True)
            raise
    try:
        staged.replace(target)
    finally:
        staged.unlink(missing_ok=True)
    return target, "published plate"


def make_index(rows):
    cards = []
    for row in rows:
        number = row["id"]
        supplied = PRIVATE / f"submission-{number:02}.png"
        published = PRIVATE / "source-plates" / f"plate-{number:02}.png"
        path = supplied if supplied.exists() else published
        if not path.exists():
            continue
        label = "supplied original" if supplied.exists() else "published source"
        title = escape(row["title"])
        url = path.relative_to(PRIVATE).as_posix()
        credit = ""
        if row.get("source"):
            address = row["source"] + (f'#page={row["page"]}' if "page" in row else "")
            credit = ' · <a href="' + escape(address, quote=True) + '">Published source</a>'
        extra = " (also submitted as 11)" if row.get("also_submitted_as") else ""
        cards.append(f'<section><h2>{number}{extra}. {title}</h2><p>{label}{credit}</p><a href="{url}"><img alt="{title}" src="{url}" loading="lazy"></a></section>')
    sources = PRIVATE / "lab-originals.json"
    if sources.is_file():
        links = []
        for label, location in json.loads(sources.read_text(encoding="utf8")).items():
            master = Path(location)
            if master.is_absolute() and master.is_file():
                links.append(f'<li><a href="{escape(master.as_uri(), quote=True)}">{escape(label)}</a></li>')
        if links:
            cards.append("<section><h2>Native lab exemplars</h2><ul>" + "".join(links) + "</ul></section>")
    for n, title in enumerate(("Individual scientific icons", "Composed laboratory scenes", "Group artwork"), 1):
        name = f"icon-library-artboard-{n}.png"
        if (PRIVATE / name).exists():
            cards.append(f'<section><h2>Zheng Icon Library, artboard {n}</h2><p>{title}</p><a href="{name}"><img alt="{title}" src="{name}" loading="lazy"></a></section>')
    PRIVATE.mkdir(parents=True, exist_ok=True)
    path = PRIVATE / "index.html"
    path.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Original figure references</title><style>body{width:min(940px,95%);margin:2em auto;font:16px Arial;color:#243044}img{max-width:100%;max-height:700px}section{border-top:1px solid #d8dce5;padding:12px 0}h2{font-size:19px}</style><h1>Original figure references</h1><p>Select a plate to inspect it at full resolution. The source index records figure numbers, authors and reuse terms. Two submissions show the same diffraction and stacking plate.</p>' + "".join(cards) + "</html>", encoding="utf8")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", nargs="?", type=int)
    parser.add_argument("--published", action="store_true", help="Read the publisher or author-hosted figure even when the supplied original is present.")
    parser.add_argument("--index", action="store_true", help="Build a private local gallery of available files.")
    args = parser.parse_args()
    rows = catalog()
    if args.number is not None:
        row = next((item for item in rows if args.number in [item["id"], *item.get("also_submitted_as", [])]), None)
        if row is None:
            parser.error("Choose a submission between 1 and 20.")
        try:
            path, kind = resolve(row, args.published)
        except FileNotFoundError as exc:
            parser.exit(1, f"{exc}\n")
        print(f"{kind}: {path}")
    elif not args.index:
        for row in rows:
            print(f'{row["id"]:2d}  {row["title"]}')
    if args.index:
        print(make_index(rows))


if __name__ == "__main__":
    main()
