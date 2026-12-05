# ChatGPT answer to Daniel's provenance prompt (2026-12-05, 21:47 CET)
Source: https://chatgpt.com/c/6b14780f-e7c0-83ea-9b62-11e66163047e ("CosmicFirewall Quellenprüfung"), model "6 Pro".
Copied read-only by Mario; formulas transcribed from KaTeX (plain notation), code copied exactly.
Status of everything below: ChatGPT's claims, NOT yet verified by Marie/Grace.

## 1. Peres
- ChatGPT: the July 31, 2026 framework cites "Peres, A. (1978). On the existence of quantum correlations lacking a joint probability distribution. Lett. Math. Phys. 2(6), 439-442." -> wrong attribution.
- Real Peres 1978: A. Peres, "Unperformed experiments have no results", Am. J. Phys. 46(7), 745-747 (1978), DOI 10.1119/1.11393.
- Likely conflation with Arthur Fine (1982): "Hidden Variables, Joint Probability, and the Bell Inequalities", PRL 48(5), 291-295, DOI 10.1103/PhysRevLett.48.291; and/or "Joint distributions, quantum correlations, and commuting observables", J. Math. Phys. 23, 1306-1310, DOI 10.1063/1.525514.
- Which Fine paper was intended: not recoverable.

## 2. ops_per_bit.csv + plot
- Files: formalization/ops_per_bit.csv, formalization/ops_per_bit_plot.png, formalization/python_toy_skeleton.py.
- Generating script for CSV (20 rows: E in {0.001,1,1000,1e6} J x R in {1e-6,1e-4,1e-2,1,10} m) and PNG: NOT recovered.
- Skeleton (verbatim):

```python
# Starter skeleton: toy calculations for Route A
# This script computes the Margolus-Levitin bound and Bekenstein bound
# for given R (m) and E (J) and prints the ops/sec per bit estimate.


import math


hbar = 1.054571817e-34
ln2 = math.log(2)
pi = math.pi


def margolus_levitin_ops(E):
    return 2*E/(pi*hbar)


def bekenstein_bits(R, E):
    # S_max <= 2*pi*k_B*R*E/(hbar*c) ; convert to bits: S/kB/ln2
    c = 299792458.0
    return (2*pi*R*E)/(hbar*c*ln2)


if __name__ == '__main__':
    R = 1.0  # meter
    E = 1e2  # joules
    ops = margolus_levitin_ops(E)
    bits = bekenstein_bits(R, E)
    print('ops/sec (ML bound):', ops)
    print('max bits (Bekenstein):', bits)
    print('ops per bit per sec (estimate):', ops/bits if bits>0 else float('inf'))
```

## 3. TN-06 / v_max
- No file named TN-06 found; exact historical TN-06 formula NOT recovered.
- technical_note.md: nu_max/N_max <~ (c ln2)/(pi^2 R)  [ML / Bekenstein; E cancels]. ChatGPT caveat: ratio of two upper bounds is not itself an upper bound.
- technical_note.md passage (verbatim): "If nearest-neighbour bit spacing ∼ R / (N^0.3333333333333333) for a 3D packing, then using N_max in that estimate yields v_max scaling with c up to prefactors."
- ChatGPT's own reconstruction (explicitly NOT historical): v ~ (c ln2)/(pi^2 N_max^(1/3)) -> depends on N_max, does not establish c.
- July 31 framework already states: "One cannot derive c from Bremermann's limit, because Bremermann's limit already contains c through E = mc^2. The Bekenstein bound also contains c. Planck units contain c by construction."
- July 31 framework: T_process = I_max / R_ops >= T_cross = R / v_max, flagged there as a baseline constraint needing formalization.
