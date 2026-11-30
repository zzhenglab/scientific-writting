"""Find editorial issues in manuscript prose. Each finding needs an author's or editor's judgment."""
import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PROHIBITED={
    "stock contrast":r"\b(?:neither\b[^.!?]{0,150}\bnor|not only\b[^.!?]{0,220}\bbut also|not\b[^.!?;]{1,95},?\s+but\b|rather than|rather,)",
    "review preemptive qualification":r"\b(?:it is (?:important|necessary) to (?:emphasize|acknowledge) that|we (?:readily )?acknowledge that our approach|as (?:a|the) reviewer might)\b",
    "routine Although opener":r"(?:^|[.!?]\s+)Although\b",
    "house vocabulary":r"\b(?:leverage|delve|notably|excels|seamlessly|pivotal|imperative|sharpen|preliminary)\b",
    "rhetorical punctuation":r"[?—]",
    "colon before an enumeration":r":\s*\(i\)",
    "rhetorical colon":r"\b(?:clear|emerge|follows|one question remains|message is)\s*:",
}
DISTINCTIVE=["herein","hitherto","by virtue of","in light of","with respect to","in this regard",
             "to this end","it is instructive to","conceptually","nevertheless","in lieu of","post hoc",
             "the extent to which","it is envisioned that","it is plausible that","one can consider"]
WORD=re.compile(r"\b[\w]+(?:[’'−-][\w]+)*\b")
CITATION=re.compile(r"\[[\d, –-]+\]|\[.+?\]\(.+?\)|\b(?:Fig\.?|Figure|Table|Scheme)\s+S?\d|10\.\d{4,9}/|\b(?:19|20)\d{2}[a-z]?\b")
NUMBER=re.compile(r"\d(?:\.\d+)?\s*(?:%|mmol|mol\b|ppm|bar\b|kPa|Å|mg\b|K\b|frameworks?\b|candidates?\b)")
CAPTION=re.compile(r"^(?:Figure|Fig\.|Table|Scheme)\s+S?\d+[.:]\s+",re.I)
HEADINGS={"abstract","introduction","results","discussion","results and discussion","methods",
          "concluding remarks","conclusion","conclusions","references","bibliography","acknowledgments",
          "acknowledgements","acknowledgment","associated content","supporting information","data availability",
          "data availability statement","author information","notes","author contributions"}


def heading_text(text):
    return re.sub(r"^(?:[■▪]\s*|(?:section\s+)?\d+(?:\.\d+)*[.)]?\s+)", "", text.strip(), flags=re.I).strip().casefold()


def paragraphs(path):
    if path.suffix.lower()==".docx":
        with ZipFile(path) as z:
            root=ET.fromstring(z.read("word/document.xml"))
        for i,p in enumerate(root.findall("./"+W+"body/"+W+"p"),1):
            style=p.find("./"+W+"pPr/"+W+"pStyle")
            name=style.get(W+"val","").lower() if style is not None else ""
            text="".join(n.text or "" for n in p.iter(W+"t")).strip()
            code=" ".join(n.text or "" for n in p.iter(W+"instrText"))
            code+=" "+" ".join(n.get(W+"instr","") for n in p.iter(W+"fldSimple"))
            heading=name.startswith(("heading","title","subtitle")) or name in {"bdabstract","faauthorinfosubtitle"} or heading_text(text) in HEADINGS
            yield i,text,"heading" if heading else name,("ZOTERO_ITEM" in code)
    else:
        fence=False;body=[];start=0
        for i,line in enumerate(path.read_text(encoding="utf-8-sig").splitlines()+[""],1):
            stripped=line.strip()
            if stripped.startswith(("```","~~~")):
                fence=not fence
                continue
            if fence:continue
            special=stripped.startswith(("#",">","|","!","$$","- ","* "))
            if not stripped or special:
                if body:yield start," ".join(body),"",False
                body=[]
                if stripped.startswith("#"):yield i,stripped.lstrip("# "),"heading",False
            elif not stripped.startswith("[^"):
                if not body:start=i
                body.append(stripped)


def sentences(text):
    # Protect common chemical/reporting abbreviations, initials, integer decimals and DOI metadata.
    masked=re.sub(r"\b(?:e\.g\.|i\.e\.|et al\.|Fig\.|Figs\.|Eq\.|Ref\.|Dr\.|vs\.|a\.u\.)",
                  lambda m:m[0].replace(".","∯"),text,flags=re.I)
    masked=re.sub(r"(?<=\d)\.(?=\d)|(?<=\b[A-Z])\.(?=\s*[A-Z])","∯",masked)
    return [s.replace("∯",".") for s in re.split(r"(?<=[.!?])\s+",masked) if s.strip()]


def inspect(path):
    notes=[];seen=defaultdict(list);prev=None
    closings = {}
    closing = None
    for loc,raw,role,field in paragraphs(path):
        if not raw:continue
        label = heading_text(raw)
        if role=="heading" or label in HEADINGS:
            if label in {"references","bibliography"}:break
            closing = loc if label == "concluding remarks" else None
            if closing is not None:
                closings[closing] = False
            if label in {"conclusion","conclusions"}:notes.append((loc,"use the lab heading Concluding Remarks"))
            prev=None
            continue
        plain=raw.replace("**","").strip()
        if role in {"batitle","bbauthorname","bcauthoraddress","facorrespondingauthorfootnote","sititle","siauthors","siaffiliations"}:continue
        if role.startswith(("caption","quotation","quote","reference","bibliography")) or CAPTION.match(plain):continue
        if plain.startswith(("“","\"")) and plain.endswith(("”",'\"')):continue
        if plain.startswith("$") or re.match(r"^\(?[A-Z][a-z]?\d*(?:\([^)]+\))?\s*=",plain):continue
        text=re.sub(r"`[^`]*`|“[^”]+”|\"[^\"]+\"","quoted",plain)
        text=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",text)
        if closing is not None and re.search(r"\bhitherto\b", text, re.I):
            closings[closing] = True
        units=sentences(text)
        for sentence in units:
            for desc,pat in PROHIBITED.items():
                if re.search(pat,sentence,re.I):notes.append((loc,desc))
            length=len(WORD.findall(sentence))
            if 0<length<7:notes.append((loc,f"short sentence ({length} words)"))
            if prev is not None and prev<10 and length<10 and sentence.endswith("."):
                notes.append((loc,"adjacent prose sentences under ten words"))
            prev=length if sentence.endswith(".") else None
            for expr in DISTINCTIVE:
                seen[expr].extend([loc]*len(re.findall(r"\b"+expr+r"\b",sentence,re.I)))
        if "(i)" in text and ("(ii)" not in text or (("(iii)" in text) and text.index("(ii)")>text.index("(iii)"))):
            notes.append((loc,"inspect enumeration order and grammatical parallelism"))
        if NUMBER.search(text) and not(field or CITATION.search(raw)):
            notes.append((loc,"trace quantitative claim to data, a figure, or a primary citation"))
        if re.search(r"\b(?:previous studies|has been reported|published measurements|the literature)\b",text,re.I) and not(field or CITATION.search(raw)):
            notes.append((loc,"verify the literature claim and its citation"))
    for loc, present in closings.items():
        if not present:
            notes.append((loc,"include hitherto in the Concluding Remarks prose with a specific earlier comparator"))
    for phrase,locations in seen.items():
        if len(locations)>1:notes.append((locations[-1],f"review repeated '{phrase}' ({len(locations)} occurrences)"))
    return notes


def article_sections(path):
    """Collect prose by section while leaving captions, bibliography and linked file lists alone."""
    sections = {}
    active = None
    for loc, raw, role, _ in paragraphs(path):
        title = heading_text(raw)
        if role == "heading" or title in HEADINGS:
            if title in {"references", "bibliography"}:
                break
            active = title
            sections[active] = {"loc": loc, "body": []}
            continue
        line = raw.replace("**", "").strip()
        if not active or not line or role.startswith(("caption", "quotation", "quote")):
            continue
        if CAPTION.match(line) or line.startswith(("“", '"', "$$")):
            continue
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        clean = re.sub(r"`[^`]*`|“[^”]*”|\"[^\"]*\"", "", clean)
        sections[active]["body"].append((loc, clean))
    return sections


def full_article_notes(sections):
    notes = []
    for name in ("abstract", "introduction", "concluding remarks"):
        if name not in sections:
            notes.append((1, f"full article requires the {name.title()} heading"))
    abstract = sections.get("abstract")
    if abstract:
        if not abstract["body"]:
            notes.append((abstract["loc"], "the Abstract contains no prose"))
        if len(abstract["body"]) > 1:
            notes.append((abstract["loc"], "write the Abstract as one continuous paragraph"))
        if any(re.search(r"\bherein\b", t, re.I) for _, t in abstract["body"]):
            notes.append((abstract["loc"], "reserve Herein for the second Introduction paragraph"))
    intro = sections.get("introduction")
    if intro:
        body = intro["body"]
        if len(body) != 2:
            notes.append((intro["loc"], "use two developed paragraphs in the Introduction"))
        if len(body) >= 2:
            loc, second = body[1]
            if not re.match(r"^Herein,\s+we\b", second):
                notes.append((loc, "begin the second Introduction paragraph with Herein, we"))
            if re.findall(r"\((i{1,3}|iv)\)", second) != ["i", "ii", "iii"]:
                notes.append((loc, "place the ordered (i), (ii) and (iii) in the second Introduction paragraph"))
    closing = sections.get("concluding remarks")
    if closing and closing["body"]:
        loc, opening = closing["body"][0]
        if re.match(r"^Conceptually\b", opening, re.I):
            notes.append((loc, "open Concluding Remarks with the chemical finding"))
        uses = sum(len(re.findall(r"\bhitherto\b", t, re.I)) for _, t in closing["body"])
        if uses > 1:
            notes.append((loc, "normally use hitherto once in Concluding Remarks"))
    return notes


def register_summary(sections):
    library = Path(__file__).resolve().parents[1] / "writing-examples/vocabulary.md"
    expressions = [line.split("|")[1].strip() for line in library.read_text(encoding="utf8").splitlines()
                   if line.startswith("|") and not line.startswith(("| Expression", "| ---"))]
    names = list(sections)
    first = next((i for i, name in enumerate(names) if name in ("abstract", "introduction")), 0)
    last = names.index("concluding remarks")+1 if "concluding remarks" in sections else len(names)
    prose = " ".join(p for name in names[first:last] for _, p in sections[name]["body"])
    found = {}
    for phrase in expressions:
        pattern = re.escape(phrase).replace("…", r"[\w -]{1,65}")
        hits = re.findall(r"\b" + pattern + r"\b", prose, re.I)
        if hits:
            found[phrase] = len(hits)
    return found


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--full-article", action="store_true",
                        help="Apply full-article section and enumeration requirements")
    parser.add_argument("--continuity", action="store_true", help="Print adjacent Results paragraph boundaries")
    parser.add_argument("--si", type=Path, help="Check both saved Word files against their own masters")
    parser.add_argument("--proofs", action="store_true", help="Check the saved contents against the rendered SI PDF")
    args = parser.parse_args()
    if args.proofs and not args.si:
        parser.error("--proofs requires --si")
    if args.si:
        from word_pair_check import check_pair
        issues = check_pair(args.manuscript, args.si, args.proofs)
        for issue in issues:
            print(issue)
        if issues:
            raise SystemExit(1)
        print("Article/SI Word pair checks passed.")
    findings = inspect(args.manuscript)
    sections = article_sections(args.manuscript)
    if args.full_article:
        findings.extend(full_article_notes(sections))
        abstract = sections.get("abstract", {}).get("body", [])
        words = sum(len(WORD.findall(t)) for _, t in abstract)
        print(f"Abstract length: {words} words (usual target 150–200, subject to journal).")
        found = register_summary(sections)
        print(f"Vocabulary: {len(found)} distinct expressions (flexible full-article target 15–25).")
        print(", ".join(f"{word} ({n})" for word, n in found.items()))
    if args.continuity:
        seen_intro, previous = False, None
        for name, section in sections.items():
            if name == "introduction":
                seen_intro = True
                continue
            if name in ("concluding remarks", "references") or name.startswith("acknowledg"):
                break
            if not seen_intro:
                continue
            for loc, paragraph in section["body"]:
                units = sentences(paragraph)
                if previous and units:
                    print(f"Prose {previous[0]} → {loc}: {previous[1]} | {units[0]}")
                if units:
                    previous = (loc, units[-1])
    for loc, note in findings:
        print(f"{loc}: {note}")
    print(f"{len(findings)} editorial leads")
    if args.strict and findings:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
