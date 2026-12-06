# Cosmic Firewall

![Cosmic Firewall research visualization](assets/cosmic-firewall-hero.png)

Cosmic Firewall is an open research hypothesis about why the universal speed limit `c` is finite.

The research question, in brief:

> Cosmic Firewall investigates whether a specified dynamics of locally interacting quantum information can produce a finite propagation cone and a common effective relativistic causal structure. Finite interaction range and controlled update dynamics can establish propagation constraints. Identifying their observable low-energy limit with `c`, and recovering universal clock behavior and Lorentz symmetry, remain additional model-building requirements.

The numerical value of `c` has not been derived.

This repository contains the public baseline, formalization route, review structure, and issue-tracked roadmap for turning this question into a testable theoretical model.

## Epistemic Status

Working hypothesis. Open. Falsifiable in intent. Not a completed derivation.

Current version: **v0.2** (mathematical framework baseline, 2026-07-31). See [CHANGELOG.md](CHANGELOG.md) and the [Version History](docs/wiki/Version-History.md).

Aim: this project is not about proving the idea right at all costs; it is about laying a foundation for testing it.

Current status: nothing in this project has yet been confirmed by observation; at this stage it can only be falsified, and its open tests are tracked in the issues.

The exact numerical value of `c`, the full emergence of Lorentz invariance, and a rigorous quantum measurement model remain open research targets.

## Core Idea

Modern physics treats `c` as the invariant speed that structures light cones, causality, relativistic time dilation, and the relation between space and time.

The working question is the one stated above: whether a specified dynamics of locally interacting quantum information can produce a finite propagation cone and a common effective relativistic causal structure. Finite interaction range and controlled update dynamics can establish propagation constraints. Identifying their observable low-energy limit with `c`, and recovering universal clock behavior and Lorentz symmetry, remain additional model-building requirements. The relativity principle, or coherent causal order, alone does not yield a finite invariant speed.

## What This Repository Contains

- `docs/2026-07-31-cosmic-firewall-mathematical-framework.md` - v0.2 mathematical and ontological baseline (primary document).
- `hypothesis.md` - original structured hypothesis (v0.1).
- `formalization/technical_note.md` - Route A toy derivation and scaling sketch.
- `formalization/python_toy_skeleton.py`, `formalization/ops_per_bit.csv`, `formalization/ops_per_bit_plot.png` - toy calculation script and its output (`requirements.txt` lists the plotting dependency).
- `docs/wiki/` - source-controlled copy of the public wiki pages (Framework Overview, Roadmap, Review Guide, Version History).
- `docs/TERMINOLOGY.md` - symbol names (Emmy Noether, formalisation note v0.1, §0.1) and where the older repository names occur.
- `docs/index.html` - minimal landing page.
- `references.bib` - bibliography (Marie Curie's audit, 64 entries; citation keys of the original eight entries are unchanged).
- `CITATION.cff` - citation metadata.
- `CHANGELOG.md` - version-by-version changes.
- `paper/` - LaTeX skeleton for the paper-style draft (structure only, no content yet; see issue #12).
- `REVIEW_GUIDELINES.md` - how to critique the framework productively.
- `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` - how to take part.
- `.github/ISSUE_TEMPLATE.md` and `.github/PULL_REQUEST_TEMPLATE.md` - contribution workflow.
- `assets/` - images (`cosmic-firewall-hero.png` is used in this README).
- `archive/` - superseded material kept for the record (see `archive/CosmicFirewall-old-copy/ARCHIVE_NOTE.md`).
- `SOCIAL_BLURB.md` - short announcement text.

## Current Claims

The framework currently claims:

- a system of finite size and finite energy has bounded entropy, hence cannot encode unbounded information (Bekenstein bound; the bound itself contains $c$, so here it motivates the project and is not an input from which $c$ is derived);
- a closed quantum system evolving under a time-independent Hamiltonian, with finite average energy above its ground state, $E-E_0$, cannot reach an orthogonal (fully distinguishable) state in arbitrarily short time (Margolus–Levitin bound);
- finite interaction range and controlled update dynamics can establish finite propagation constraints;
- identifying those constraints with the observed `c`, and recovering Lorentz symmetry, remain additional model-building requirements.

## Current Non-Claims

The framework currently does not claim:

- a non-circular derivation of the exact numerical value of `c`;
- a complete replacement for special relativity or general relativity;
- a finished model of quantum measurement or decoherence;
- experimental confirmation;
- dependence on consciousness, theology, or speculative extensions.

In its current form, the core makes no prediction beyond special relativity; any new prediction must come from a specified model of interacting species.

Speculative implications are allowed in the project, but they must remain clearly separated from the core physics claim.

## Research Tracks

The open GitHub issues track the main work; the same list is kept in the [Roadmap](docs/wiki/Roadmap.md):

- #3 formalizing the causal consistency inequality;
- #4 defining the Ontological Singularity more rigorously;
- #5 separating finitude of `c` from exact-value derivation;
- #6 operationalizing falsifiability criteria;
- #7 checking gravitational-wave dispersion constraints;
- #8 specifying a sequential decoherence model;
- #9 separating the Demure Fulcrum and quantum-veto material into extended implications;
- #10 strengthening the bibliography and canonical citation structure;
- #11 adding version history and changelog;
- #12 preparing a paper-style draft.

## How To Review

Strong contributions are specific, technical, and bounded.

Good review examples:

- identify a circular step in an equation;
- show that a claim is already ruled out by known constraints;
- propose a dimensionally coherent replacement inequality;
- add primary literature;
- separate a useful analogy from an unsupported mechanism.

Please prefer issues and small pull requests over broad rewrites.

## License

The text is licensed under CC BY 4.0. Reuse is allowed with attribution.

If patent strategy becomes relevant, seek qualified IP advice before relying on public repository material.

## Reproducible Route A (toy calculation)

The toy calculation in `formalization/` (Margolus-Levitin ops, Bekenstein bits, and their ratio over a 4 x 5 grid of
E and R) can be regenerated, bit for bit, with pinned dependencies:

```bash
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements-dev.txt
make verify
```

Exact steps, expected hashes and tolerances: [`REPRODUCE.md`](REPRODUCE.md). Review notes, units and open points:
[`docs/route-a-findings.md`](docs/route-a-findings.md). Design sketch for a follow-up simulation (not built):
[`docs/route-b-design.md`](docs/route-b-design.md). Notation (Emmy Noether's formalisation note v0.1, section 0.1): `L` = radius (repo `R`), `nu_ML` = Margolus-Levitin bound
(CSV `ops`), `I_max` = Bekenstein capacity (CSV `bits`), `nu_ML/I_max` in op s^-1 bit^-1 (CSV `ops_per_bit`; equals s^-1
under assumption A4, one operation updates one bit). The CSV header keeps the legacy names.
Note: the ratio equals `c*ln2/(pi^2*L)` and `c` enters through the
Bekenstein bound, so this reproduces an identity; it is not a test of the hypothesis.
