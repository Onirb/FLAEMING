# FLAEMING thesis — local retrieval corpus

This corpus is generated from the local thesis PDF. It improves local text
retrieval while retaining source page anchors; the PDF remains canonical.

- Source file: `Cópia de thesisBC2025_comments_RCP.pdf` (canonical PDF stored outside Git)
- SHA-256: `9a3bc907f4205e58f54a9d26f1cb9d1451b58b1c97a95338540b97ab1f6fbc2c`
- Generator: `scripts/build_thesis_rag.py`
- Citation form: `Thesis: docs/rag/thesis/<file>, section, PDF p. N (thesis p. M).`

## Corpus map

| File | Scope | PDF pages | Tags |
| --- | --- | --- | --- |
| `00-front-matter.md` | Front matter, abstract and contents | 1-16 | abstract, scope, lae, cnn, sc4k, cosmos2020 |
| `chapter-01-introduction.md` | Chapter 1 — Introduction | 17-28 | introduction, lyman-alpha, lae, physics, selection |
| `chapter-02-data.md` | Chapter 2 — Data | 29-38 | data, catalog, sc4k, cosmos2020, subaru, rgb, data-processing, sampling, preprocessing |
| `chapter-03-methods.md` | Chapter 3 — Methods | 39-66 | methods, deep-learning, cnn, classification, regression, fine-tuning, metrics, saliency, perturbation, interpretability |
| `chapter-04-results.md` | Chapter 4 — Results | 67-80 | results, classification, regression, metrics, hetdex |
| `chapter-05-discussion.md` | Chapter 5 — Discussion | 81-98 | discussion, limitations, catastrophic-failures, perturbation, interpretability, saliency |
| `chapter-06-conclusion.md` | Chapter 6 — Conclusion and future directions | 99-100 | conclusion, future-work, limitations, classification, regression |
| `07-bibliography.md` | Bibliography | 101-121 | bibliography, references |

## Retrieval protocol

1. Search `TAG_INDEX.xml` or this table for relevant tags.
2. Read the matching Markdown source and its page block.
3. Cite the exact chapter/page range in the report.
4. For a new physical claim, also retrieve the original catalogue or paper.

## Local query

Use the deterministic first-stage retriever before embedding search is added:

```powershell
python scripts/search_thesis_rag.py "RGB image" --tags data subaru rgb
```

The output gives the source filename plus PDF and thesis page anchors. It is a
retrieval aid; read the returned page block before relying on it.
