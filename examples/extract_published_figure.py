"""Recover a cited published figure from its original PDF using its registered source selector."""
import argparse
from io import BytesIO
import json
from pathlib import Path

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "figure-examples" / "published-figures.json"


def extract(row, pdf, destination):
    with fitz.open(pdf) as doc:
        page = doc[row["page"] - 1]
        selector = row["selector"]
        if "xref" in selector:
            xref = selector["xref"]
            if xref not in {im[0] for im in page.get_images(full=True)}:
                raise ValueError("The embedded artwork is absent from the registered source page.")
            image = doc.extract_image(xref)
            if image["ext"] in ("jpeg", "jpg") and destination.suffix == ".jpg":
                destination.write_bytes(image["image"])
            elif image["ext"] == "png" and destination.suffix == ".png":
                destination.write_bytes(image["image"])
            else:
                with Image.open(BytesIO(image["image"])) as im:
                    im.convert("RGB").save(destination, "PNG", optimize=True)
        else:
            page.get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(selector["rect"]),
                            alpha=False).save(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figure_id")
    parser.add_argument("source_pdf", type=Path, help="Original group-hosted PDF named in the manifest")
    parser.add_argument("output", type=Path, help="Output file with the registered extension")
    args = parser.parse_args()
    entries = json.loads(MANIFEST.read_text(encoding="utf8"))
    row = next((item for item in entries if item["id"] == args.figure_id), None)
    if row is None or "image" not in row:
        parser.error("Choose a figure with a distributed image in the manifest.")
    if args.output.suffix.lower() != Path(row["image"]).suffix:
        parser.error("Use the same extension as the registered original artwork.")
    extract(row, args.source_pdf, args.output)


if __name__ == "__main__":
    main()
