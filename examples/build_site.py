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
        nav=(f'<nav><a href="{prefix}/index.html">Scientific writing</a>'
             f'<a href="{prefix}/figure-examples/index.html">Gallery</a>'
             f'<a href="{prefix}/writing-examples/index.html">Sentences</a>'
             f'<a href="{prefix}/reading/index.html">Published papers</a>'
             f'<a href="{prefix}/references/index.html">References</a>'
             '<a href="https://github.com/zzhenglab/scientific-writting">GitHub</a></nav>')
        page=(f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
              f'<title>{escape(title)} | Scientific writing</title><link rel="stylesheet" href="{prefix}/assets/handbook.css"></head>'
              f'<body>{nav}<main>{body}</main></body></html>\n')
        output_for(path).write_text(page,encoding="utf8",newline="\n")


if __name__=="__main__":build()
