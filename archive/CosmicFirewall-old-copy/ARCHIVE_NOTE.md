# Archive note: old `CosmicFirewall/` copy

Until this change the repository contained a folder `CosmicFirewall/` that
duplicated the repository root. It was added in commit `7866a43`
("Add v2 improvements", 2025-11-18) and was never updated afterwards. Its
files are the root files as first uploaded in commit `aea676a` (checked:
`LICENSE`, `references.bib` and `formalization/technical_note.md` are
byte-identical to the versions in `aea676a`); `7866a43` and later commits
changed the root versions but not the copies. This
note records what was done with each file. Nothing was deleted without a
trace: files that were identical to the root are in git history at
`9cb0ca3`; files that differed are preserved here, unchanged.

| File in old copy | Compared to root | Action |
|---|---|---|
| `CITATION.cff` | identical | removed (root copy is canonical) |
| `CONTRIBUTING.md` | identical | removed |
| `REVIEW_GUIDELINES.md` | identical | removed |
| `hypothesis.md` | identical | removed |
| `formalization/python_toy_skeleton.py` | identical | removed |
| `ISSUE_TEMPLATE.md` | identical to the former root file | removed (text now in `.github/ISSUE_TEMPLATE.md`) |
| `PULL_REQUEST_TEMPLATE.md` | identical to the former root file | removed (text now in `.github/PULL_REQUEST_TEMPLATE.md`) |
| `hero_image.png` | byte-identical to the root image | removed (single copy: `assets/hero_image.png`) |
| `README.md` | differs (older v0.1-era text) | archived here |
| `LICENSE` | differs in wording | archived here, **not interpreted** (see below) |
| `references.bib` | differs | archived here |
| `formalization/technical_note.md` | differs; **CORRUPT – not a source** | archived here, bytes unchanged (see below) |

## What is unique in the archived files

- `README.md`: a short "TL;DR", an "Important notes" list, a "How to help"
  list, a hero image hot-linked from an external CDN
  (`static.abacusaicdn.net`), a reference to a `references.md` that does not
  exist anywhere in the repository, and a closing line addressed to an
  assistant ("say create PR"). The root README supersedes it.
- `LICENSE`: both versions name CC BY 4.0. The old text (the original
  upload) lists the permissions and terms as bullets; the root text (changed
  in `7866a43`) is a single paragraph with a link to the legal code. The
  root `LICENSE` has not been touched.
  Which wording should be canonical is Daniel's decision.
- `references.bib`: the old file has the same 8 entries, but without `doi`
  fields, and a different `note` for `wheeler_itfrombit` ("Conceptual essays
  and lectures" versus "Collected essays and lectures; see various
  sources"). The root file is a superset apart from that note.
- `formalization/technical_note.md`: **CORRUPT – not a source.** Do not
  quote, compile or repair this file. Its bytes are left unchanged. The
  LaTeX command `\frac` is broken: each `\f` was replaced by a form-feed
  byte (0x0C), so the text reads as `rac`. There are six 0x0C bytes, on
  lines 9, 12, 13 (two bytes), 16 and 17. Edsger Dijkstra found this;
  Mario asked that it be marked here. The repaired file is the root
  `formalization/technical_note.md` (fixed in PR #13, present at
  `9cb0ca3`). An earlier wording in this note that `\nu` had been turned
  into a newline was incorrect (the file contains no `\nu`) and is
  withdrawn.
