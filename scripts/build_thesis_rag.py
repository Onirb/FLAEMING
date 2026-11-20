"""Build a page-traceable Markdown retrieval corpus from the FLAEMING thesis.

The source PDF remains read-only. Each generated file carries its PDF and
printed-thesis page range. The boundaries are intentionally explicit because
they were confirmed against the thesis table of contents and chapter title
pages, rather than guessed from text extraction.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

from pypdf import PdfReader


@dataclass(frozen=True)
class Part:
    slug: str
    title: str
    pdf_start: int
    pdf_end: int
    printed_start: int | None
    tags: tuple[str, ...]


PARTS = (
    Part("00-front-matter", "Front matter, abstract and contents", 1, 16, None,
         ("abstract", "scope", "lae", "cnn", "sc4k", "cosmos2020")),
    Part("chapter-01-introduction", "Chapter 1 — Introduction", 17, 28, 1,
         ("introduction", "lyman-alpha", "lae", "physics", "selection")),
    Part("chapter-02-data", "Chapter 2 — Data", 29, 38, 13,
         ("data", "catalog", "sc4k", "cosmos2020", "subaru", "rgb",
          "data-processing", "sampling", "preprocessing")),
    Part("chapter-03-methods", "Chapter 3 — Methods", 39, 66, 23,
         ("methods", "deep-learning", "cnn", "classification", "regression",
          "fine-tuning", "metrics", "saliency", "perturbation",
          "interpretability")),
    Part("chapter-04-results", "Chapter 4 — Results", 67, 80, 51,
         ("results", "classification", "regression", "metrics", "hetdex")),
    Part("chapter-05-discussion", "Chapter 5 — Discussion", 81, 98, 65,
         ("discussion", "limitations", "catastrophic-failures", "perturbation",
          "interpretability", "saliency")),
    Part("chapter-06-conclusion", "Chapter 6 — Conclusion and future directions", 99, 100, 83,
         ("conclusion", "future-work", "limitations", "classification", "regression")),
    Part("07-bibliography", "Bibliography", 101, 121, 85,
         ("bibliography", "references")),
)


def clean_text(text: str) -> str:
    """Keep extracted wording while making line wrapping readable."""
    text = text.replace("\u00ad", "")
    text = re.sub(r"(?<=\w)-\n(?=\w)", "", text)
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def source_block(source: Path, part: Part) -> str:
    printed = "front matter" if part.printed_start is None else str(part.printed_start)
    return "\n".join((
        "<source>",
        f"  <source_file>{escape(source.name)}</source_file>",
        "  <source_type>master-thesis-pdf</source_type>",
        f"  <pdf_pages start=\"{part.pdf_start}\" end=\"{part.pdf_end}\" />",
        f"  <thesis_page_start>{printed}</thesis_page_start>",
        "  <extraction>pypdf text extraction; preserve PDF as canonical source</extraction>",
        "</source>",
        "<tags>" + "".join(f"<tag>{tag}</tag>" for tag in part.tags) + "</tags>",
    ))


def build_markdown(reader: PdfReader, source: Path, part: Part) -> str:
    pages = []
    for pdf_page in range(part.pdf_start, part.pdf_end + 1):
        text = clean_text(reader.pages[pdf_page - 1].extract_text() or "")
        printed = "n/a" if part.printed_start is None else str(part.printed_start + pdf_page - part.pdf_start)
        pages.append(
            f"\n## PDF page {pdf_page} | thesis page {printed}\n\n"
            f"<page pdf=\"{pdf_page}\" thesis_page=\"{printed}\">\n\n{text}\n\n</page>\n"
        )
    return f"# {part.title}\n\n{source_block(source, part)}\n" + "".join(pages)


def build_index(source: Path, digest: str) -> str:
    rows = [
        "# FLAEMING thesis — local retrieval corpus",
        "",
        "This corpus is generated from the local thesis PDF. It improves local text",
        "retrieval while retaining source page anchors; the PDF remains canonical.",
        "",
        f"- Source file: `{source.name}` (canonical PDF stored outside Git)",
        f"- SHA-256: `{digest}`",
        "- Generator: `scripts/build_thesis_rag.py`",
        "- Citation form: `Thesis: docs/rag/thesis/<file>, section, PDF p. N (thesis p. M).`",
        "",
        "## Corpus map",
        "",
        "| File | Scope | PDF pages | Tags |",
        "| --- | --- | --- | --- |",
    ]
    for part in PARTS:
        rows.append(f"| `{part.slug}.md` | {part.title} | {part.pdf_start}-{part.pdf_end} | "
                    + ", ".join(part.tags) + " |")
    rows += [
        "",
        "## Retrieval protocol",
        "",
        "1. Search `TAG_INDEX.xml` or this table for relevant tags.",
        "2. Read the matching Markdown source and its page block.",
        "3. Cite the exact chapter/page range in the report.",
        "4. For a new physical claim, also retrieve the original catalogue or paper.",
    ]
    return "\n".join(rows) + "\n"


def build_tag_index() -> str:
    lines = ["<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "<thesis_rag_index>"]
    for part in PARTS:
        lines.append(f"  <document file=\"{part.slug}.md\" pdf_start=\"{part.pdf_start}\" pdf_end=\"{part.pdf_end}\">")
        lines.append(f"    <title>{escape(part.title)}</title>")
        lines.append("    <tags>" + "".join(f"<tag>{tag}</tag>" for tag in part.tags) + "</tags>")
        lines.append("  </document>")
    lines.append("</thesis_rag_index>")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_pdf", type=Path)
    parser.add_argument("--output", type=Path, default=Path("docs/rag/thesis"))
    args = parser.parse_args()

    source = args.source_pdf.resolve()
    if not source.is_file():
        raise SystemExit(f"Source PDF not found: {source}")
    reader = PdfReader(str(source))
    if len(reader.pages) < PARTS[-1].pdf_end:
        raise SystemExit("Source PDF has fewer pages than the verified thesis map.")

    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    for part in PARTS:
        (output / f"{part.slug}.md").write_text(build_markdown(reader, source, part), encoding="utf-8")
    (output / "INDEX.md").write_text(build_index(source, digest), encoding="utf-8")
    (output / "TAG_INDEX.xml").write_text(build_tag_index(), encoding="utf-8")
    manifest = {
        "source_pdf": source.name,
        "source_sha256": digest,
        "page_count": len(reader.pages),
        "generator": "scripts/build_thesis_rag.py",
        "parts": [part.__dict__ for part in PARTS],
    }
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps({"output": str(output), "documents": len(PARTS), "pages": len(reader.pages)}, indent=2))


if __name__ == "__main__":
    main()
