# Paper skeleton

Structure-only LaTeX skeleton for the paper-style draft of the v0.2 baseline
(GitHub issue #12). It contains no content, claims or results; every section
is a `% TODO` placeholder.

- `main.tex`: preamble, title block, section order, bibliography.
- `sections/`: one file per section, following the structure listed in issue #12
  (abstract, introduction, related work, framework, candidate tests,
  limitations, conclusion), plus two appendices: intuition/analogies and
  speculative extensions (kept separate, issues #9 and #12).
- Bibliography: `\bibliography{../references}` uses the repository's
  `references.bib` directly. Do not copy it into this folder.

Build, from this folder:

    pdflatex main && bibtex main && pdflatex main && pdflatex main

Status: not compiled so far (no LaTeX installation was available when this
skeleton was written).

Notation macros in `main.tex` follow [docs/TERMINOLOGY.md](../docs/TERMINOLOGY.md).
