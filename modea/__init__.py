"""Mode (a) GRB harness: multi-source, orientation-independent n=1 ToF check.

Spec: ``hopper/MODE-A-SPEC.md`` (sha256 d34fe08d...a641, local) and formalisation note
v0.3.5 section 4.5 ("Certification of the option-(a) statistic", "Proposed Lipschitz
certificate"). Physics inputs are taken from ``review/noether/grb-to-qca-conversion.md``
and ``review/noether/grb_to_qca_bounds.csv``; nothing here re-derives them.

What it computes, per automaton (A+ / A-) and per a/l_P setting:

* a nodal-plane pre-check (quick refusal when one rotation puts every source on a
  nodal plane, i.e. the test cannot fail);
* the sign-matched statistic min_R max_i h_i(R) on an SO(3) grid with a proven
  ``covering_radius_rad``;
* a certified lower bound = grid_min - margin, with the Lipschitz margin that uses
  min(b_sub, b_sup) and L = 1/sqrt(3) (proven); verdict "valt af" only if > 1.

Terminology: ``delta`` is only ever a tolerance; ``covering_radius_rad`` is the grid
covering radius in the SO(3) rotation-angle metric.

This is code, not a registration. It chooses no source set, calibration or column on
its own; those come from Daniel's decisions and are carried as labelled inputs.
"""

__version__ = "0.1.0"
