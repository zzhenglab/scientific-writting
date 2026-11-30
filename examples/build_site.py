"""Render the Markdown skill collection as static, locally readable GitHub Pages."""
from html import escape, unescape
import os
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote, urlsplit

import mistune

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = mistune.create_markdown(plugins=["table"])


def output_for(path):
    return path.with_name("index.html") if path.name=="README.md" else path.with_suffix(".html")


def anchored_headings(body):
    used=set()
    def heading(match):
        level,content=match.groups()
        words=unescape(re.sub(r"<[^>]+>","",content)).lower()
        base=re.sub(r"[^\w -]","",unicodedata.normalize("NFKC",words)).strip()
        base=re.sub(r"\s+","-",base)
        slug=base;number=1
        while slug in used:
            slug=f"{base}-{number}";number+=1
        used.add(slug)
        return f'<h{level} id="{escape(slug,quote=True)}">{content}</h{level}>'
    return re.sub(r"<h([1-6])>(.*?)</h\1>",heading,body,flags=re.S)


def figure_page(body, prefix, kind):
    from resource_catalog import figure_rows

    rows = iter(figure_rows(kind))
    grouped = kind == "published"

    def card(fragment):
        row = next(rows)
        metadata = " ".join(str(row.get(key, "")) for key in
                            ("id", "title", "article", "figure", "authors", "journal", "doi", "skill", "lesson", "inputs"))
        image_type = "image" if "image" in row else "source"
        fragment = re.sub(r'(<img [^>]*?src="([^"]+)"[^>]*>)',
                          r'<a class="figure-zoom" href="\2" title="Open full-size image">\1</a>', fragment)
        return (f'<article class="reference-figure" data-search="{escape(metadata,quote=True)}" '
                f'data-medium="{image_type}">{fragment}</article>')

    sections = re.split(r'(?=<h2\b)', body)
    lead = sections.pop(0)
    if grouped:
        groups = []
        for section in sections:
            parts = re.split(r'(?=<h3\b)', section)
            groups.append('<section class="source-group">' + parts[0] + '<div class="figure-grid">'
                          + "".join(card(entry) for entry in parts[1:]) + '</div></section>')
        content = "".join(groups)
    else:
        content = '<div class="figure-grid">' + "".join(card(entry) for entry in sections) + '</div>'
    if next(rows, None) is not None:
        raise ValueError("The page and figure manifest contain different numbers of entries.")
    choices = ('<label>Show<select><option value="">All figures</option><option value="image">'
               'Images in the handbook</option><option value="source">Source-page links</option></select></label>'
               if grouped else '')
    form = ('<div class="figure-search" hidden><label>Find a figure<input type="search" '
            'placeholder="Material, technique or figure number"></label>' + choices
            + '<output role="status" aria-live="polite"></output></div>')
    return lead + form + content + f'<script src="{prefix}/assets/find-figures.js"></script>'


def build():
    for path in sorted(ROOT.rglob("*.md")):
        rel=path.relative_to(ROOT)
        if "private" in rel.parts or any(p.startswith(".") for p in rel.parts):continue
        source=re.sub(r"^---\n.*?\n---\n","",path.read_text(encoding="utf8"),flags=re.S)
        title=re.search(r"^# (.+)",source,re.M)[1]
        def target(match):
            link=match[1];parts=urlsplit(link)
            if parts.scheme or parts.netloc or not parts.path:return match[0]
            candidate=(path.parent/unquote(parts.path)).resolve()
            if not candidate.is_file() or ROOT not in candidate.parents:
                raise ValueError(f"Missing local target in {path.name}: {link}")
            result=output_for(candidate) if candidate.suffix==".md" else candidate
            href=Path(os.path.relpath(result,path.parent)).as_posix()
            return "]("+href+("#"+parts.fragment if parts.fragment else "")+")"
        body=anchored_headings(MARKDOWN(re.sub(r"\]\(([^)]+)\)",target,source)))
        body=body.replace("<img ","<img loading=\"lazy\" ")
        prefix=Path(os.path.relpath(ROOT,path.parent)).as_posix()
        if rel.as_posix()=="README.md":
            body=re.sub(r"(<h1[^>]*>.*?</h1>)\s*<p>(<img [^>]*banner\.svg[^>]*>)</p>",
                        r'<header class="masthead">\1\2</header>',body,count=1,flags=re.S)
        if rel.as_posix()=="reading/README.md":
            search='<label class="paper-search" hidden>Find a paper or writing principle <input type="search" id="paper-filter"></label><p id="match-count" aria-live="polite" hidden></p>'
            body=body.replace("</h1>","</h1>"+search,1)
            body+=f'<script src="{prefix}/assets/find-papers.js"></script>'
        figure_pages = {"figure-examples/published-figures.md": "published",
                        "figure-examples/design-boards.md": "design"}
        if rel.as_posix() in figure_pages:
            body = figure_page(body, prefix, figure_pages[rel.as_posix()])
        nav=(f'<nav aria-label="Handbook"><a href="{prefix}/index.html">Scientific writing</a>'
             f'<a href="{prefix}/SKILL.html">Agent skills</a>'
             f'<a href="{prefix}/figure-examples/published-figures.html">Published figures</a>'
             f'<a href="{prefix}/figure-examples/design-boards.html">Design boards</a>'
             f'<a href="{prefix}/writing-examples/index.html">Writing</a>'
             f'<a href="{prefix}/references/index.html">References</a>'
             '<a href="https://github.com/zzhenglab/scientific-writting">GitHub</a></nav>')
        page_class = "gallery-page" if rel.as_posix() in figure_pages else ("home" if rel.as_posix()=="README.md" else "guide")
        page=(f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
              f'<title>{escape(title)} | Scientific writing</title><link rel="stylesheet" href="{prefix}/assets/handbook.css"></head>'
              f'<body class="{page_class}">{nav}<main>{body}</main></body></html>\n')
        output_for(path).write_text(page,encoding="utf8",newline="\n")


if __name__=="__main__":build()
