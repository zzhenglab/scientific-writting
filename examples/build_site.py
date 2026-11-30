"""Render the student handbook from its Markdown skill guides using Mistune 3."""
from html import escape
import os
from pathlib import Path
import re
import mistune

ROOT = Path(__file__).resolve().parents[1]
markdown = mistune.create_markdown(plugins=["table"])

def output_for(path):
    return path.with_name("index.html") if path.name == "README.md" else path.with_suffix(".html")

def build():
    for path in sorted(ROOT.rglob("*.md")):
        source = re.sub(r"^---\n.*?\n---\n", "", path.read_text(encoding="utf8"), flags=re.S)
        title = re.search(r"^# (.+)", source, re.M).group(1)
        def target(match):
            link = match[1]
            if "://" in link or link.startswith("#"):
                return match[0]
            absolute = (path.parent / link).resolve()
            if not absolute.is_file() or ROOT not in absolute.parents:
                raise ValueError(f"Missing local target in {path.name}: {link}")
            result = output_for(absolute) if absolute.suffix == ".md" else absolute
            return "](" + Path(os.path.relpath(result, path.parent)).as_posix() + ")"
        body = markdown(re.sub(r"\]\(([^)]+)\)", target, source))
        prefix = Path(os.path.relpath(ROOT, path.parent)).as_posix()
        page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Scientific writing</title><link rel="stylesheet" href="{prefix}/assets/handbook.css"></head>
<body><nav><a href="{prefix}/index.html">Scientific writing</a><a href="{prefix}/reading/index.html">Reading workshop</a><a href="{prefix}/references/index.html">References</a><a href="https://github.com/zzhenglab/scientific-writting">GitHub</a></nav><main>{body}</main></body></html>"""
        output_for(path).write_text(page, encoding="utf8", newline="\n")

if __name__ == "__main__":
    build()
