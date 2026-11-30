"""Search the handbook by scientific task or regenerate its two source-indexed galleries."""
import argparse
from collections import Counter
from itertools import groupby
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figure-examples"
INDEX = {"design": "design-boards", "published": "published-figures",
         "worked": "worked-figures", "counterexample": "worked-figures"}


SKILL_TOPICS = {
    "plot-figures": "paired CO NO loading adsorption isotherm populations heatmap distribution thresholds colors palettes confidence uncertainty",
    "render-structures": "MOF COF CIF heme protein PDB myoglobin axial carbon monoxide ligand camera projection pore cross-section organic building blocks reticular connectivity stacking COFdraw ChemDraw ACS Nature bond thickness atom labels continuation ports",
    "draw-schematics": "agent workflow experimental apparatus feedback instrument acquisition mechanism",
    "write-manuscript": "draft outline abstract introduction results concluding remarks Herein narrative",
    "revise-paper": "author revision preserve prose new data scientific claims",
    "edit-language": "tone continuity diction comparative transitions hitherto scientific agency",
    "caption-and-cite": "figure caption table caption supporting information sections pagination",
    "manage-references": "Zotero reference manager citations bibliographic field DOI RIS Word",
    "verify-manuscript": "word document PDF proof numerical verification output QA data reconciliation",
}


def figure_rows(kind):
    rows = json.loads((FIGURES / (INDEX[kind] + ".json")).read_text(encoding="utf8"))
    return [row for row in rows if row["kind"] == kind]


def skill_rows():
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        contents = path.read_text(encoding="utf8")
        heading = re.search(r"^# (.+)", contents, re.MULTILINE)[1]
        description = re.search(r"^description:\s*(.+)", contents, re.MULTILINE)[1]
        yield {"id": path.parent.name, "kind": "skill", "title": heading, "lesson": description,
               "skill": path.relative_to(ROOT).as_posix(), "topics": SKILL_TOPICS.get(path.parent.name, "")}


def tokens(value):
    words = set(re.findall(r"[\w]+", value.replace("-", " ").casefold()))
    synonyms = {"loadings":"loading", "pores":"pore", "cofs":"cof", "mofs":"mof", "structures":"structure"}
    return {synonyms.get(word, word) for word in words if word not in {"a","an","the","of","and","for","to","with"}}


def search(query, kind=None, limit=8):
    words = tokens(query)
    groups = [kind] if kind else ["skill", "worked", "design", "published"]
    scored = []
    for group in groups:
        rows = skill_rows() if group == "skill" else figure_rows(group)
        for row in rows:
            fields = [tokens(row.get(key, "")) for key in ("id", "title", "topics", "lesson", "inputs", "article", "skill")]
            exact = sum(bool(any(word in field for field in fields)) for word in words)
            if not exact:
                continue
            weight = sum(scale * len(words & field) for scale, field in zip((6, 5, 4, 3, 2, 1, 1), fields))
            scored.append(((exact, weight), row))
    scored.sort(key=lambda item: (-item[0][0], -item[0][1], item[1]["id"]))
    return [row for _, row in scored[:limit]]


def save_page(name, paragraphs):
    (FIGURES / (name + ".md")).write_text("\n\n".join(paragraphs) + "\n", encoding="utf8")


def resource_links(row):
    if row["procedure"] == row["skill"]:
        return f'[Agent workflow](../{row["skill"]}).'
    label = "drawing workflow" if row["procedure"].endswith(".md") else "example implementation"
    return f'[Agent skill](../{row["skill"]}) and [{label}](../{row["procedure"]}).'


def design_gallery():
    rows = figure_rows("design")
    body = ["# Laboratory design boards",
            "These 15 supplied AI-generated boards illustrate ring fills, structural insets and experimental layouts. Each entry identifies the measurements or coordinates needed to draw that example for a real study.",
            "Check chemical identities and numerical results against the original studies. [Published figures](published-figures.md), [seven laboratory palettes](../examples/palettes.json) and [board index](design-boards.json)."]
    for row in rows:
        body.extend([f'## {row["title"]}', f'![{row["title"]}](../{row.get("preview", row["image"])})',
                     row["lesson"], f'**Required inputs.** {row["inputs"]}',
                     f'[Original supplied PNG](../{row["image"]}). ' + resource_links(row)])
        if row.get("related_article"):
            doi = row["related_article"]
            url = doi if doi.startswith("http") else "https://doi.org/" + doi
            body.append(f'[Related scientific publication]({url}).')
    save_page(INDEX["design"], body)


def published_gallery():
    rows = figure_rows("published")
    counts = Counter("image" in r for r in rows)
    body = ["# Published figures from reticular chemistry",
            f'{counts[True]} figures and schemes open as images, and {counts[False]} open on the cited PDF page. The sources are *ACS Central Science* and *Nature Synthesis* papers in the [Yaghi group collection](https://yaghi.berkeley.edu/publications.html).',
            "Each example links the chemical question to a skill, a procedure and the original figure credit. [Figure index](published-figures.json) and [extraction code](../examples/extract_published_figure.py)."]
    for doi, group in groupby(rows, key=lambda r: r["doi"]):
        figures = list(group)
        first = figures[0]
        publisher = ("https://pubs.acs.org/doi/" if first["journal"] == "ACS Central Science"
                     else "https://doi.org/") + doi
        body.extend([f'## {first["article"]}', f'{first["authors"]}. *{first["journal"]}* ({first["year"]}). [Published article]({publisher}).'])
        if first["license"] == "ACS AuthorChoice":
            body.append("**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](" + first["license_url"] + ").")
        for row in figures:
            body.append(f'### {row["figure"]}. {row["title"]}')
            if "image" in row:
                body.append(f'![{row["title"]}](../{row["image"]})')
                operation = ("Original figure region cropped from the source page" if "rect" in row["selector"]
                             else "Complete embedded figure")
                credit = f'{operation}. {row["credit"]}. [{row["license"]}]({row["license_url"]}). '
            else:
                credit = "Original artwork and figure credit at the linked source. "
            body.extend([row["lesson"], f'**Required inputs.** {row["inputs"]}',
                         credit + f'[PDF p. {row["page"]}]({row["pdf"]}#page={row["page"]}). ' + resource_links(row)])
    save_page(INDEX["published"], body)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="For example, pore cross-section or diffraction")
    parser.add_argument("--kind", choices=("published", "design", "skill", "worked", "counterexample"),
                        help="Counterexamples are returned only when requested explicitly.")
    parser.add_argument("--limit", default=8, type=int)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--build", action="store_true", help="Regenerate the two Markdown gallery pages")
    args = parser.parse_args()
    if args.build:
        design_gallery()
        published_gallery()
        return
    if not args.query or args.limit < 1:
        parser.error("Supply a search phrase and a positive result limit.")
    rows = search(" ".join(args.query), args.kind, args.limit)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        for r in rows:
            location = r.get("image") or (r["pdf"] + "#page=" + str(r["page"]) if "pdf" in r else r["skill"])
            print(f'{r["kind"]:9} {r["id"]:24} {r["title"]}\n          {location}')
            print("          Skill: " + r["skill"])
            if "procedure" in r:
                label = "Workflow" if r["procedure"].endswith(".md") else "Code"
                print(f"          {label}: {r['procedure']}")
            if "source" in r:
                print("          Input: "+r["source"])
    if not rows:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
