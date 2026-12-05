# Route B design: a small simulation of an *emergent* light cone

Status: **design only, nothing is built.** Author: Grace Hopper (SAIS One). For review by Emmy, Daniel, Edsger.
Epistemic frame: a simulation shows what a *chosen model* does. It does not test nature and does not confirm the hypothesis.

## 1. Primary observable: direction- and frame-independence of the signal speed
Notation: Emmy Noether's formalisation note v0.1 section 0.1 -- `v` is the maximal signal speed *inside the model* (an output here), `c` the measured invariant speed of SR/GR (never an input), `L` a region radius.

A finite maximal signal speed on its own is **not evidence**. For any local lattice Hamiltonian with bounded
interactions, Lieb-Robinson bounds already give a finite front speed `v_LR` (also in cellular automata: range/step).
So "the simulation shows a finite `v`" is a known, built-in property and must not be reported as support.

What would be non-trivial is whether the cone is the *same cone for everyone*:

* **O1 Anisotropy (primary).** Measure the front speed `v(theta)` of a localized perturbation per lattice direction
  (axis, diagonal, intermediate angles, 2D minimum). Report `A(k) = (v_dir_max - v_dir_min) / mean(v)` as a function of
  the packet wavenumber `k*a`, and its limit `k -> 0`. Emergence = `A -> 0` as `k*a -> 0` (and with system size).
* **O2 Frame dependence (primary).** The lattice has a preferred rest frame, and boosts are not a lattice symmetry. So
  the test compares the *same* physics in the lattice frame and for localized excitations moving with drift `u`
  (a) front speed emitted by a moving source: does it depend on `u`; (b) dispersion of a moving packet: is
  `E^2 - v_0^2 p^2` invariant (a single rest-mass-like constant) and does an internal clock slow by `gamma(u)`,
  with `v_0` the **measured** `v`. Emergence = (a) independent of `u`, (b) holds, up to `O((k a)^2)` terms.
* **O3 Universality (CANDIDATE, proposed by Emmy Noether; no choice made — Daniel decides).** In any free lattice
  model with cubic symmetry, anisotropy vanishes as `O((ka)^2)` and the low-`k` dispersion is
  `E^2 = m^2 + v_0^2 p^2 + O(a^2 p^4)` (the standard continuum limit of lattice field theory). Passing O1 and O2 is
  therefore weak evidence: a free cubic lattice is expected to pass. O3 asks something stronger: run two kinds of
  fields or excitations with *different couplings* on the *same* substrate; do they share the same measured `v_0`
  without tuning? The generic expectation (plausible) is two different `v_0`. That would be an honest null test of
  "one invariant speed for everyone". This observable is a candidate only; it is not adopted or rejected here.
* Secondary: front shape/threshold dependence; group vs front velocity; `v_front <= v_LR` sanity check.

## 2. Parameter provenance and circularity guard

`v` is **fixed by the input parameters**, not discovered: lattice `v_max ~ a*J/hbar` (spacing `a`, coupling `J`,
O(1) factor from geometry and range), cellular automaton `v = (range * a)/dt`. Dimension, local Hilbert-space size
(bits per cell), interaction range and lattice geometry set the O(1) factor and the anisotropy. This mirrors the
Planck-unit identity `l_P/t_P = c`: a speed appears as a ratio of two chosen scales; that is not an explanation of c.

Guards (all automated, in CI when built):
1. **No `c` in code or config.** Run in lattice units (`a = 1`, `dt = 1` or `J/hbar = 1`). A static check fails the
   build if `299792458`, a symbol named `c`/`c0`, or Lorentz factors using a hand-set speed appear in the simulation
   package. `v` is an *output* (fitted from fronts); mapping to SI is a separate, post-hoc step.
2. **Scaling test.** Rescale `a -> lambda*a` and `J -> mu*J` (or `dt`); the measured `v` must scale exactly as
   predicted by the formula above (`lambda*mu`). A hidden constant would break the scaling.
3. **Self-consistent boosts.** Boost parameters use the measured `v_0` of the same run, never SI `c`.
4. **Capacity and rate per node are inputs.** The Bekenstein bound contains `c` (see `docs/route-a-findings.md` F2), so
   per-cell capacity and update rate may *not* be computed from it in the simulation. How the ML/Bekenstein picture
   maps to node parameters without importing `c` is an open question (section 7).

## 3. Minimal scope (phase 1)

2D square lattice, nearest-neighbour coupling, one free (exactly solvable) model, fixed seeds, dimensionless units.
Pipeline: initial local perturbation -> time evolution -> front extraction (documented threshold, e.g. 1% of peak) ->
`v(theta)` -> O1; moving-packet runs -> O2; two-species runs -> O3 only if Daniel chooses it. Output: CSV + plots + a pinned-environment REPRODUCE note in the style
of Route A. Out of scope for phase 1: interactions, gravity, decoherence/measurement, any mapping to SI or to real c.

## 4. Method options (final model choice is OPEN: Emmy and Daniel decide)

| Option | Pro | Con |
|---|---|---|
| A. Quantum lattice (free-fermion or spin chain/plane, e.g. transverse-field Ising/XY, or lattice Dirac) | direct Lieb-Robinson link; analytic dispersion for validation; cheap if free | preferred frame by construction; anisotropy at O(a^2k^2) is expected, so the test is about *how* it vanishes |
| B. Classical cellular automaton / discrete wave equation | simplest, deterministic, fits "update rate per node" language | less quantum; known anisotropy; weaker link to ML/Bekenstein |
| C. Causal-set sprinkling in Minkowski | Lorentz-invariant on average by construction | **circular for emergence**: the causal relation is the light cone, so c is put in by hand; useful only as a null/control |
| D. Causal-set growth dynamics (sequential growth) | closest to "order first, geometry emergent" | manifold-like behaviour is an open research problem; high risk, large scope |

Recommendation (non-binding): A or B for phase 1, C as control; D only after Daniel/Emmy define the target.

## 5. Validation and falsifiability

* **Positive control:** discrete wave equation / free lattice Dirac with the known analytic dispersion: the pipeline
  must recover the analytic `A(k)` to a stated tolerance.
* **Negative control:** a model with deliberately unequal couplings (`Jx != Jy`) must be flagged as anisotropic;
  a model run with a hand-set `c` must trip guard 1.
* **Pre-registered criteria (thresholds to be set by Emmy/Daniel before running):** the model "fails to show an
  emergent cone" if `A(k -> 0)` stays above the threshold, or O2(a)/(b) fail beyond tolerance. A pass on O1/O2 only
  says *this model* has an emergent cone, and (per Emmy) is weak evidence, because a free cubic lattice is expected
  to pass. If Daniel adopts O3, the criteria should also require a shared `v_0` across species without tuning; a
  split into two `v_0` is then a clean null. A pass still says nothing about the Cosmic Firewall mechanism unless
  the model's rate and capacity inputs are tied to that mechanism (open question).
* Convergence: repeat for several `L` and `dt`; seeds fixed; results compared with an explicit rtol/atol.

## 6. Compute size and risks

Compute: phase 1 fits on one CPU in minutes (2D free model `L = 256-1024`, `T ~ L/v`; spin chains by exact
diagonalisation up to ~20 sites or MPS for ~100 sites; causal sets `N = 10^3-10^4`, O(N^2) relation matrix).
Risks: lattice artifacts read as physics; front definition and threshold dependence (`v_LR` is only an upper bound);
finite-size and boundary reflections; 1D cannot show anisotropy; boosts are not a lattice symmetry so O2 needs care;
overclaiming (this is a model, not a test of nature); scope creep towards gravity or measurement.

## 7. Open questions for Daniel / Emmy

1. Which model family (A/B/C/D) is the final choice, and in which dimension (2D minimum)?
2. What is the target claim: an emergent *invariant* cone (this design), or only finiteness (already known)?
3. How do node update rate and capacity map to the repo's ML/Bekenstein picture without introducing `c`?
4. Pass/fail thresholds for `A(k -> 0)` and for the boost checks.
5. Is a lattice with a preferred frame acceptable as the substrate, or must the substrate itself be frame-free (-> D)?
6. Should O3 (universality: do two kinds of fields or excitations on the same substrate share the same `v_0` without
   tuning?) be adopted as a primary observable alongside O1 and O2? Candidate from Emmy Noether; no choice is made
   in this design. Daniel decides.

O3 groundwork (rule-independent numerics and pre-registration gate): see `docs/o3-harness.md`.
