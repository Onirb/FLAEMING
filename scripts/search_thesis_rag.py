"""Search the page-traceable FLAEMING thesis corpus by XML tags and text."""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


PAGE_RE = re.compile(
    r'<page pdf="(?P<pdf>[^\"]+)" thesis_page="(?P<thesis>[^\"]+)">\s*(?P<text>.*?)\s*</page>',
    flags=re.DOTALL,
)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="terms to search in extracted text")
    parser.add_argument("--tags", nargs="*", default=[], help="XML retrieval tags")
    parser.add_argument("--root", type=Path, default=Path("docs/rag/thesis"))
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()

    root = args.root.resolve()
    tree = ET.parse(root / "TAG_INDEX.xml")
    query = " ".join(args.query).casefold()
    requested_tags = {tag.casefold() for tag in args.tags}
    matches: list[tuple[int, str, str, str, str]] = []

    for document in tree.findall("document"):
        tags = {item.text.casefold() for item in document.findall("./tags/tag") if item.text}
        tag_score = len(tags & requested_tags)
        if requested_tags and tag_score == 0:
            continue
        path = root / document.attrib["file"]
        content = path.read_text(encoding="utf-8")
        for page in PAGE_RE.finditer(content):
            text = page.group("text")
            text_score = text.casefold().count(query) if query else 0
            if query and text_score == 0:
                continue
            score = tag_score * 100 + text_score
            excerpt = re.sub(r"\s+", " ", text).strip()
            matches.append((score, path.name, page.group("pdf"), page.group("thesis"), excerpt))

    for score, filename, pdf_page, thesis_page, excerpt in sorted(matches, reverse=True)[: args.limit]:
        print(f"score={score} | {filename} | PDF p. {pdf_page} | thesis p. {thesis_page}")
        print(excerpt[:700])
        print()

    if not matches:
        raise SystemExit("No matching page blocks. Try broader terms or inspect TAG_INDEX.xml.")


if __name__ == "__main__":
    main()
