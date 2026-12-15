# MCMA Literature Review Webpage

This folder holds the GitHub Pages site for the literature review from `.raw_data/lit-review-20261208/report.html` (Dec. 08, 2026).
The review reads the recursive-self-improvement loop in `session-84724e08` against 41 papers and against the `dsh-mcma` framework.
It is a critical review, not a summary.
The site uses emoji-prefixed terms and nested lists to keep the argument readable under time pressure.

## Files

- `index.html` - Overview page: report profile, executive verdict, what the review got wrong and would change first, a reading guide, and a glossary of key terms.
- `rule.html` - The rule worth stealing: the two nearest neighbours (`Agent0-VL` and `RRSI`), the combined acceptance rule, and six mechanical checks for a code-generated figure.
- `loop.html` - Chapter 1: the loop and its framework. What the workspace holds, why the unit of learning is the prompt, the three-level loss, and where the two loops fail to meet.
- `field.html` - Chapter 2: the field in five strands, sorted by what each strand updates and what it scores, plus the map that shows the empty cell the session stands in.
- `benchmarks.html` - Chapter 3: what multimodal math benchmarks actually measure, three numbers that frame the difficulty, and the five-rung reward ladder.
- `claims.html` - Chapter 4: eight claims tested with evidence for and against, and the measurement gap that lets a framework win every row except the one the claim depends on.
- `agenda.html` - Chapter 5: six falsification experiments with kill criteria, predictions stated in advance, three defensible reframings, and the threats to the review.
- `references.html` - The 41 IEEE-numbered references, alphabetical by first author, with arXiv links.

The pages share the site-wide `styles.css` (in the parent `docs/` folder) and load no external libraries.
They need no internet connection.

## About the citation numbering

The chapter pages use the same bracketed IEEE numerals as the source report.
Each marker links to the matching entry on `references.html`, and the number is the number used throughout the review.
The reference data is unchanged from the raw report.
The PDF corpus itself stays in `.raw_data/lit-review-20261208/refs/`.

## Data provenance

The review data lives in `.raw_data/lit-review-20261208/report.html`.
The raw corpus is 41 PDFs in `.raw_data/lit-review-20261208/refs/`, with a BibTeX database at `refs.bib`.
The pages read no live data; all content and citations come from that folder.

## Publish on GitHub Pages

The site is static and self-contained.
Serve the `docs/` folder, or copy this folder to a static host.
The site needs no build step.

Copyright (C) 2026 Yucheng Liu. Licensed under the GNU AGPL 3.0.
