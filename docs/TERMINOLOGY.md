# Terminology

This page records the symbol names used for the formalisation work. It does not change the physics in the existing documents.

**Source of the names and wording:** Emmy Noether, *CosmicFirewall: formalisation note v0.1*, §0.1 "Renaming (this fixes a notation clash in the repo)", 2026-12-05 (Europe/Amsterdam), written against commit `9cb0ca3`. Meanings, units and the statement of assumption A4 below follow that note's wording. Occurrences of the older repository names were found with `rg` on this branch (the archived `CosmicFirewall/` copy is excluded).

The note's reason for the renaming:

> The repo uses $R$ for three different things: the radius $R$ (framework l.41, l.109), the processing rate $R_{\text{ops}}$ (l.108) and Bremermann's rate $R_{\max}$ (l.85, l.91). Its technical note uses $u_{\max}$ for a rate and $N_{\max}$ for bits.

"Framework" is `docs/2026-07-31-cosmic-firewall-mathematical-framework.md`. "Technical note" is `formalization/technical_note.md`.

## Symbols

| Symbol | Meaning | SI unit | Old repo name(s) | Where the old name occurs |
|---|---|---|---|---|
| $L$ | characteristic radius of a region | m | $R$ | Framework:30, :35, :41, :109, :117. Technical note:12, :14, :20, :25, :30. `formalization/python_toy_skeleton.py`:3, :14, :15, :17, :20. CSV column `R` in `formalization/ops_per_bit.csv`:1. |
| $E$ | energy of the region (specified per bound, see A3) | J | $E$ | Same name in the framework, the technical note and the toy script. CSV column `E` in `formalization/ops_per_bit.csv`:1. |
| $I$ | information actually stored in the region | bit (dimensionless count) | — | No occurrence of this distinction under a separate symbol was found. |
| $I_{\max}$ | maximal information (capacity) | bit | $I_{\max}$, $N_{\max}$ | Framework:107 (`I_max`), :115 (`I_{\max}`). Technical note:20, :25 (`N_{\max}`), :30 (`N_max`). CSV column `bits` in `formalization/ops_per_bit.csv`:1. |
| $\nu$ | actual rate of elementary operations of the region | op s$^{-1}$ | $R_{\text{ops}}$ | Framework:108 (`R_ops`), :115 (`R_{\text{ops}}`). |
| $\nu_{\text{ML}}$ | Margolus–Levitin bound on $\nu$ | op s$^{-1}$ | $\nu_{\max}$, $u_{\max}$ | Framework:65 (`\nu_{\max}`), :70 (`nu_max`). Technical note:9, :25 (`u_{\max}`). CSV column `ops` in `formalization/ops_per_bit.csv`:1. |
| $\nu_{\text{B}}$ | Bremermann/Lloyd rate | op s$^{-1}$ | $R_{\max}$ | Framework:85, :91 (`R_{\max}`). |
| $v$ | maximal signal/propagation speed **inside the model** (a priori unknown) | m s$^{-1}$ | $v_{\max}$ | Framework:110 (`v_max`), :117 (`v_{\max}`), :126 (`v_max`). Technical note:30 (`v_max`). |
| $c$ | the measured invariant speed of SR/GR | m s$^{-1}$ | $c$ | Same name, used throughout (for example the README, framework §4, and `hypothesis.md`). |
| $T_{\text{proc}}$, $T_{\text{cross}}$ | processing time, crossing time | s | $T_{\text{process}}$, $T_{\text{cross}}$ | Framework:115 (`T_{\text{process}}`), :117 (`T_{\text{cross}}`). |
| $\hbar, G, k_B$ | usual constants | J s, m$^3$kg$^{-1}$s$^{-2}$, J K$^{-1}$ | same | Unchanged. |

From the same section of the note:

> "bit" and "op" are dimensionless counts. Writing them as if they were units is just bookkeeping.

## Assumption A4

Quoted from the formalisation note, §0.2:

> **A4 (op ≡ bit-update).** One elementary operation updates one bit. Without A4, $I/\nu$ is not a time (§1.2). This is the bridge Lloyd (2000) also uses when he quotes "operations per bit per second". `[known]` as a convention, **open** as physics.

From §1.2 of the same note, on the inequality $T_{\text{proc}} \ge T_{\text{cross}}$:

> So the inequality is dimensionally consistent **only under A4** (bit/op = 1).

A4 is not stated in the repository documents themselves. This page does not add it as a physical claim of the project; it only records the assumption under which the existing inequality is dimensionally consistent, as written in the note.

## Code-side names (Route A outputs)

Grace Hopper's Route A work (local patch series, not in this branch) uses the symbols above in new output. The following strings are quoted literally from that work.

Extended CSV header:

```
E_J,L_m,nu_ML_op_per_s,I_max_bit,rate_per_bit_op_per_s_per_bit,closed_form_c_ln2_over_pi2_L,rel_dev,point
```

Y-label of the plot variant `ops_per_bit_plot_units.png`:

```
$\nu_{\mathrm{ML}}/I_{\max}$ [op s$^{-1}$ bit$^{-1}$] (A4: 1 op = 1 bit update)
```

The original `ops_per_bit.csv` header stays byte-identical. It is:

```
E,R,ops,bits,ops_per_bit
```

`REPRODUCE.md` belongs to Hopper's tree and is not present in this branch, so it is not linked here.
