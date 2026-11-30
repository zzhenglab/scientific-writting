"""Compile a Word manuscript to PDF using a locally installed Word or LibreOffice."""
from io import BytesIO
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


def restore_figure_resolution(proof, figures, destination, placed_width=None):
    """Keep the office layout and substitute original artwork for downsampled images."""
    import fitz
    from PIL import Image, ImageChops, ImageStat

    with fitz.open(proof) as pdf:
        placed = [(page.number, item) for page in pdf for item in page.get_image_info(xrefs=True)]
        if len(placed) != len(figures):
            raise ValueError("The number of images in the proof differs from the supplied figure sequence.")
        for (page_number, item), figure in zip(placed, figures):
            left, top, right, bottom = item["bbox"]
            if placed_width is not None and abs(right-left-72*placed_width) > 0.5:
                raise ValueError(f"Placed width differs from {placed_width:g} inches for {figure.name}.")
            with Image.open(figure) as image:
                width, height = image.size
                reduced = image.convert("RGB").resize((200, 100), Image.Resampling.LANCZOS)
            if abs((right-left)*height/((bottom-top)*width)-1) > .01:
                raise ValueError(f"Placed image is stretched for {figure.name}.")
            if abs(item["width"] * height / (item["height"] * width) - 1) > .01:
                raise ValueError(f"Figure proportions differ in the exported proof for {figure.name}.")
            # The independent office raster identifies the figure before replacing its pixels.
            source = pdf.extract_image(item["xref"])
            with Image.open(BytesIO(source["image"])) as rendered:
                thumb = rendered.convert("RGB").resize(reduced.size, Image.Resampling.LANCZOS)
            if max(ImageStat.Stat(ImageChops.difference(reduced, thumb)).mean) > 3:
                raise ValueError(f"The figure in the exported proof does not match {figure.name}.")
            if item["width"] < width or item["height"] < height:
                pdf[page_number].replace_image(item["xref"], filename=str(figure))
        pdf.save(destination, garbage=4, deflate=True)


def compile_pdf(document, figures=(), placed_width=None):
    document = Path(document).resolve()
    with TemporaryDirectory() as folder:
        work = Path(folder)
        lossless_pdf = ('pdf:writer_pdf_Export:{"ReduceImageResolution":{"type":"boolean","value":"false"},'
                        '"UseLosslessCompression":{"type":"boolean","value":"true"}}')
        proof = work / document.with_suffix(".pdf").name
        office = shutil.which("soffice") or shutil.which("libreoffice")
        if office:
            subprocess.run([office, "-env:UserInstallation="+(work/"profile").as_uri(),
                            "--headless", "--convert-to", lossless_pdf, "--outdir", str(work), str(document)],
                           check=True, timeout=180, capture_output=True)
        elif os.name == "nt" and shutil.which("powershell"):
            command = """
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($env:WRITING_PROOF_DOC)
    try {
        # Export for print with original picture resolution and document structure tags.
        $doc.ExportAsFixedFormat2($env:WRITING_PROOF_PDF, 17, $false, 0, 0, 1, 1, 0,
            $true, $true, 0, $true, $true, $false, $true)
    }
    finally { $doc.Close([ref]0) }
}
finally { $word.Quit([ref]0) }
"""
            env = dict(os.environ, WRITING_PROOF_DOC=str(document), WRITING_PROOF_PDF=str(proof))
            subprocess.run(["powershell", "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", command],
                           env=env, check=True, timeout=180, creationflags=subprocess.CREATE_NO_WINDOW)
        else:
            raise RuntimeError("PDF generation needs Microsoft Word on Windows or LibreOffice on PATH.")
        if not proof.is_file() or not proof.read_bytes().startswith(b"%PDF-"):
            raise RuntimeError("The document converter did not produce a readable PDF.")
        if figures:
            full_size = work / "full-resolution.pdf"
            restore_figure_resolution(proof, figures, full_size, placed_width)
            proof = full_size
        shutil.copyfile(proof, document.with_suffix(".pdf"))
