*Superseded by v0.3.3 (`review/noether/formalisation-note-v0.3.3.md`).*

# CosmicFirewall: formalisation note v0.3

**Author side:** Emmy Noether (theoretical physics, SAIS One team), for Daniel Demure (co-author, decides)
**Date:** 2026-12-05 (Europe/Amsterdam)
**Supersedes:** `noether/formalisation-note-v0.2.md` (sha256 `28aaaa56…7f12`), which superseded v0.1 (`3e8f0002…a3a6`). Change log: `noether/CHANGES-v0.2-to-v0.3.md` (and `CHANGES-v0.1-to-v0.2.md`). Point-by-point replies: `noether/response-to-pauli-v0.2.md` (round 2), `noether/response-to-pauli-v0.1.md` (round 1).
**New inputs for v0.3 (sha256 verified by me):**
- Pauli round 2, `pauli/review-noether-formalisation-v0.2.md` (`a59447f1…0892c`): majors N1–N3, minors n1–n4, remarks R1–R5.
- AI-review synthesis, `daniel-intuition/ai-review-synthesis-2026-12-05.md` (`5a681a7e…`), sections (b)–(d) used; Claude's blind review `daniel-intuition/claude-review-2026-12-05.md` (`4ba11f7f…`) read in full. Section (e) references are **not** cited as verified (Marie is checking them). Section (f) holds Daniel's decisions and is **not** filled in here.
- Curie, `curie/references.bib` (`7d422c43…34f2`, 70 entries) and `curie/CITATION_AUDIT.md` (`78a3ab27…`).
- Hopper, patch `patches-followup/0021-feat-routeb-rule-independent-O3-harness-…` (read, not run by me).
- Curie, `curie/QCA_C1_CHECK.md` (`de8443ae…`): QCA literature check for C1 (arXiv versions only).

**Inputs carried over from v0.2 (all local, read in full unless stated):**
- Pauli, `pauli/review-noether-formalisation-v0.1.md` (sha256 `4e77ecae…`), majors M1–M5, minors m1–m10, remarks r1–r8.
- Curie, `curie/NOETHER_LIT_CHECK.md` (sha256 `4fbbeaa7…`), `curie/CITATION_AUDIT.md`, `curie/CLAIMS.csv` (sha256 `890ff461…0672c`, incl. AI-01…AI-15), `curie/references.bib`.
- Daniel's intuition extract, `daniel-intuition/author-intuition-sources-v0.1.md` (sha256 `dcdf081b…`). Verbatim quotes; treated as **author's intuition**, never as derivation.
- Hopper, `verify-fresh/docs/route-b-design.md` and patch `patches-followup/0019-…` (O1, O2, O3).
- Dijkstra, `dijkstra/RECOMPUTE-LIST.md` (TN-06, TN-07).
- Daniel's decisions of 2026-12-05 21:43 (Europe/Amsterdam), relayed by Mario (summary, not verbatim).
**Repo snapshot:** `DanielDemure/CosmicFirewall` at `9cb0ca3` (read-only). **Status:** local working draft. Not posted, not pushed.

### Labels used

- **Origin:** `[known]` = established in the literature (source given) · `[new]` = new in this note or in the repo · `[spec]` = speculative · `[AI]` = author's intuition (Daniel), with its register ID · `[AIrev]` = point raised by the blind AI reviews (Gemini, Claude; synthesis §(c)); its status here is my own evaluation, and anything I could not check myself is marked "reported by the AI review, unverified".
- **Epistemic status:** **proven** (follows rigorously from the stated premises; the premises are always attached) · **plausible** (argued, not proven) · **speculative** · **open**.
- ⚠ **CIRCULAR** marks circular reasoning, including mine.
- **[team choice, author's mandate]** marks a choice made by the author side under Daniel's explicit mandate ("pick what holds"). Daniel can revoke it.

**Scope boundary.** The Demure Fulcrum, the "Demure Laws", consciousness, free will, the microtubule material and anything in the speculative layer of the extract (lines 59–62) are **outside** this note. Per Daniel's decision 5 they belong to a separate document and a different project, not to this repo's core. None of them enters any premise below.

---

## 0. Assumptions and notation

### 0.1 Symbol table (unchanged from v0.1, three symbols added)

| Symbol here | Meaning | SI unit | Repo name(s) |
|---|---|---|---|
| $L$ | characteristic radius of a region | m | $R$ |
| $E$ | energy of the region (specified per bound, see A3) | J | $E$ |
| $I$ | information actually stored in the region | bit (dimensionless count) | — |
| $I_{\max}$ | maximal information (capacity) | bit | $I_{\max}$, $N_{\max}$ |
| $\nu$ | actual rate of elementary operations of the region | op s$^{-1}$ | $R_{\text{ops}}$ |
| $\nu_{\text{ML}}$ | Margolus–Levitin bound on $\nu$ | op s$^{-1}$ | $\nu_{\max}$, $u_{\max}$ |
| $\nu_{\text{B}}$ | Bremermann bound $mc^2/h$ (Bremermann 1962/1967) | op s$^{-1}$ | $R_{\max}$ |
| $v$ | maximal signal speed **inside the model** (a priori unknown) | m s$^{-1}$ | $v_{\max}$ |
| $c$ | the measured invariant speed of SR/GR | m s$^{-1}$ | $c$ |
| $K$ | Ignatowski constant (§3.1) | s$^2$ m$^{-2}$ | — |
| $a$ | lattice spacing in a simulation model (§4A) | m | Route B `a` |
| $v_{0,s}$ | low-$k$ propagation speed of species $s$ in a model (§4A) | m s$^{-1}$ | Route B `v_0` |
| $T_{\text{proc}}$, $T_{\text{cross}}$ | processing time, crossing time | s | $T_{\text{process}}$, $T_{\text{cross}}$ |
| $\hbar, G, k_B$ | usual constants | J s, m$^3$kg$^{-1}$s$^{-2}$, J K$^{-1}$ | same |

"bit" and "op" are dimensionless counts; writing them as units is bookkeeping.

Attribution fix (Curie, NOETHER_LIT_CHECK item 3/4): $mc^2/h$ is Bremermann's form; $2mc^2/(\pi\hbar)=4mc^2/h$ is the Margolus–Levitin/Lloyd form with $E=mc^2$. They differ by a factor 4. v0.1 conflated them under $\nu_{\text{B}}$.

### 0.2 Assumptions of the model (A1–A5 as in v0.1)

- **A1 (capacity).** $I \le I_{\max}(L,E) < \infty$.
- **A2 (rate).** $\nu \le \nu_{\max}(E) < \infty$.
- **A3 (same E).** The $E$ in Bekenstein (total energy incl. rest mass) and in ML (mean energy above the ground state, $E-E_0$) are identified, or $E_{\text{ML}}\le E_{\text{Bek}}$. **plausible**, stated. Note (Pauli r2): through the rest mass, $E=mc^2$ enters implicitly; harmless in §1.4 because $E$ cancels.
- **A4 (op ≡ bit-update).** One elementary operation updates one bit. **Kept explicitly as an assumption** in v0.2. `[known]` as a convention (Lloyd 2000), **open** as physics. ⚠ A4 is **in tension with** Daniel's "maximum sequential decoherence rate" `[AI-03]`: a decoherence event is not a bit flip (§2.4, open question 6b).
- **A5 (region-level signal speed).** Influence inside the region travels no faster than $v$.

### 0.3 Core postulates and model assumptions (stated, not derived; separated per Pauli n1)

**Core postulates** (the physics core rests on these):
- **RP (relativity principle).** The laws of physics take the same form in all inertial frames; there is no observable preferred frame. **[team choice, author's mandate]** (Daniel, decision 1: "pick what holds"). Justification in §3.3. It is a **postulate**, not a result of A1–A5. Pauli R1: Daniel is asked to confirm it in his own words in the claim register (§7, item 1).
- **U (universality).** All fields share one invariant speed. **Postulate**, not derived (Pauli m7). Its observational test (P1) is identical to SR/GR. Its model-internal check is O3 (§4A).
- **F (law-level finiteness).** The laws contain a finite maximal signal speed (not a property of a state or medium). **Postulate** in v0.3: nothing in A1–A5 derives it (§2.3, §3.5).

**Model assumption** (used only inside toy models, §2.3 and §4A; **not** a core postulate):
- **Loc (locality).** In a model with an embedding space, every update depends only on a finite, fixed neighbourhood. ⚠ Loc is a discrete-graph notion. With a tick it defines a rest frame, so **read as fundamental it conflicts with RP** (Bombelli, Henson & Sorkin 2009; Pauli M2, n1). Its continuum counterpart, microcausality, is compatible with RP, but it presupposes a light cone and is therefore ⚠ **CIRCULAR** as a route to finiteness. Loc is therefore kept only as a model assumption.

The clock is **descriptive**, not a real universal tick (Daniel, decision 1). "Frame-by-frame" language `[AI-04]` is read as a description of ordering, with no observable preferred foliation.

### 0.4 What this section yields / what stays open

Yields: one notation, A1–A5 unchanged, core postulates (RP, U, F) separated from the model assumption Loc, and the scope boundary. Open: the physical content of A4 (6b).

> **Main statement of v0.3 (Pauli N1; repeated in §3.5 and §5).** With RP and a law-level finite speed (F) postulated, the physics core is **logically equivalent to the postulates of special relativity**. The information premises A1–A2 (and A4) **do no work** in the derivation of $K>0$. "Finite information capacity + finite update rate ⇒ $c$" is therefore an **interpretation** (register: author's intuition, AI-01/AI-05), **not a result**. The core makes **no observational prediction beyond SR/GR**. **proven** (by inspection of the premises of §3.1), given the team choice.

---

## 1. Dimensional analysis of $T_{\text{process}} \ge T_{\text{cross}}$ (issue #3)

### 1.1 What the repo says

Framework doc l.105–122: $T_{\text{process}} = I_{\max}/R_{\text{ops}} \ge T_{\text{cross}} = R/v_{\max}$. Missing in the repo: units, actual vs maximal rate, radius vs diameter, whether $v_{\max}$ is free or $c$, and what "processing" means.

### 1.2 Units

$$[T_{\text{proc}}] = \frac{\text{bit}}{\text{op}\,\text{s}^{-1}} = \frac{\text{bit}}{\text{op}}\,\text{s}, \qquad [T_{\text{cross}}] = \frac{\text{m}}{\text{m}\,\text{s}^{-1}} = \text{s}.$$

Dimensionally consistent **only under A4**. **proven** (bookkeeping, given A4).

### 1.3 Two readings of "processing time"

**R1 (average per-bit update time).** $T_{\text{proc}} = I/\nu$, Lloyd's $t_{\text{flip}}$:

> "The average time it takes a bit to flip in the ultimate laptop is the inverse of the number of operations per bit per second calculated above" (Lloyd 2000, arXiv:quant-ph/9908043v3, §3, around eq. 3; full text read).

Lloyd's ratio $t_{\text{com}}/t_{\text{flip}} = 4\ln2\,k_B L E/(\pi\hbar c S)$ (eq. 3, $t_{\text{com}}=2L/c$, $L$ = radius) is about $10^{10}$ for his 1 kg, 1 l device, and ordinary matter runs at about $10^{15}$ ops per bit per second (Lloyd 2000, §3; quotes checked by Pauli, S3).

> **Consequence** (**proven**, given R1 and Lloyd's numbers) `[known]`: under R1 the inequality is violated by ordinary matter by many orders of magnitude. Parallel local updating faster than light-crossing is ordinary locality.

**Strengthening (Pauli r3, my recomputation):** with *actual* $I = 1$ bit and $\nu=\nu_{\text{ML}} = 2E/(\pi\hbar)$, $T_{\text{proc}} \ge L/v$ demands
$$v \;\ge\; \frac{2}{\pi}\,\frac{L E}{\hbar}\qquad\left[\frac{\text{m}\cdot\text{J}}{\text{J s}} = \text{m s}^{-1}\ \checkmark\right],$$
which is $\approx 5.43\times10^{50}$ m s$^{-1}$ for $E = (1\,\text{kg})c^2$, $L = 1$ m. Read as a universal law with actual $I$, R1 fails for **every** finite $v$. **proven** (given A3, A4, ML saturation).

**R2 (globally consistent update).** $T_{\text{proc}} := T_{\text{sync}}$, the time for one update whose outcome depends on the whole region. $T_{\text{sync}} \ge L/v$ follows from A5 alone. **proven given A5**, but it restates finite $v$; in general $T_{\text{sync}}\neq I_{\max}/\nu$; ⚠ **CIRCULAR if used to argue for finite $v$**.

### 1.4 Substitution gives a *lower* bound on $v$ `[new]` for the repo (algebra as in Lloyd)

$$I_{\max} = \frac{2\pi L E}{\hbar c \ln 2}\ [\text{bit}], \qquad \nu_{\text{ML}} = \frac{2E}{\pi\hbar}\ [\text{op s}^{-1}].$$
Units: $\frac{\text{m}\cdot\text{J}}{\text{J s}\cdot\text{m s}^{-1}} = 1$ ✓; $\frac{\text{J}}{\text{J s}} = \text{s}^{-1}$ ✓.
$$T_{\text{proc}}^{\min} \equiv \frac{I_{\max}}{\nu_{\text{ML}}} = \frac{\pi^2 L}{c\ln 2} \approx 14.24\,\frac{L}{c}\quad[\text{s}]\ \checkmark$$

**(a) Direction of bounds.** The quotient of two upper bounds bounds nothing. At full capacity $T_{\text{proc}} \ge \pi^2 L/(c\ln 2)$; for $I \ll I_{\max}$, $T_{\text{proc}}$ can be arbitrarily small (Lloyd: ops per bit per second "can be increased by using a smaller number of bits"). So `technical_note.md:25` ($u_{\max}/N_{\max}\lesssim c\ln2/(\pi^2R)$) is **not a valid inequality** (C-27). **proven** (elementary).

**(b) Plug in.** With $I = I_{\max}$, $\nu = \nu_{\text{ML}}$:
$$\frac{\pi^2 L}{c\ln 2} \ge \frac{L}{v} \iff v \ge \frac{\ln 2}{\pi^2}\,c \approx 0.0702\,c.$$
**Status (corrected per Pauli m1):** **proven given A3, A4 and joint saturation** ($I=I_{\max}$ and $\nu=\nu_{\text{ML}}$ together). Logically it is a **sufficient** condition: any $v \ge (\ln2/\pi^2)c$ satisfies the inequality at full capacity. It is **necessary** only if joint saturation is attainable, which Lloyd defers to quantum gravity (Lloyd 2000, §3.1). Whichever way, it is a lower bound, never an upper bound. On when joint saturation occurs (black holes only), see §1.6(i).

**ML regime (Pauli r1).** $2E/(\pi\hbar)$ is the one-step (or two-state oscillation) ML rate, appropriate for "every bit flipped once, in parallel" (R1). For a long serial sequence of orthogonal states ML give half that rate, $E/(\pi\hbar)$, and the constant becomes $\ln2/(2\pi^2) \approx 0.0351$. Direction unchanged. This note uses the one-step rate unless stated.

**(c) Black-hole case.** In Lloyd's diameter convention the Bekenstein bound gives $t_{\text{com}}/t_{\text{flip}} \ge 2\ln2/\pi^2 \approx 0.140$. A black hole saturates Bekenstein; for it Lloyd gives $t_{\text{com}}/t_{\text{flip}}=\ln2/\pi$ with $t_{\text{com}} = \pi R_S/c$, i.e. **half** the horizon circumference ("from one side of the hole to the other by going around the horizon"). Two separate Lloyd passages (quote splice of v0.1 removed, Pauli m3):
> "computation at the horizon of a black hole is highly serial" (Lloyd 2000, §3, body text, p. 14 of arXiv v3).
> "the time it takes to flip a bit and the time it takes a signal to communicate around the horizon of the hole are the same" (Lloyd 2000, Figure 2 caption).

Status: **plausible (semiclassical estimate)**, not "proven" (Pauli m1). I no longer cite Lloyd's loose phrase "remain greater than one" (Pauli r4).

**(d) Infinite $v$ satisfies the inequality.** $v\to\infty \Rightarrow T_{\text{cross}}\to0$. **proven.** The inequality cannot encode framework §3's claim that $v=\infty$ produces an "Ontological Singularity". It caps processing *given* a finite $v$ (a "throttle on processing"). It does not say why $v$ is finite.

**(e) Only $c$ survives.** $E$ and $\hbar$ cancel; the only speed left is the $c$ inside Bekenstein. ⚠ **CIRCULAR** (C-26). Daniel's step "Equating the spatial capacity bound (Bekenstein) with the temporal transition limit (Margolus-Levitin) necessitates a synchronization factor ... c emerges mathematically as this rate" `[AI-06]` is exactly this step: it is ⚠ **CIRCULAR** and yields only the lower bound above (C-27/C-28).

**(f) Packing remark, TN-06** (`technical_note.md:30`). The repo has **no formula** here, only "spacing ∼ R/N^{1/3} … yields v_max scaling with c up to prefactors". No historical formula was found (Mario's search). TN-06 is therefore an **unresolved historical artefact**. The form
$$\frac{v}{c} = \frac{\ln 2}{\pi^2\,N^{1/3}}$$
(spacing $L/N^{1/3}$ [m] times per-bit rate $c\ln2/(\pi^2L)$ [s$^{-1}$] gives m s$^{-1}$ ✓) is **our reconstruction** (Dijkstra TN-06 "natural reading"; C-28), not the repo's statement. A ChatGPT reconstruction with the same form is **not** independent confirmation and is not cited as such (ChatGPT has Daniel's project history; synthesis, provenance table). As reconstructed: it is the §1.4 lower bound per cell, it goes to 0 as $N$ grows ($\approx 2.3\times10^{-11}c$ at the TN-07 toy point, Dijkstra), $v = c$ and $v=\infty$ also satisfy it, and $c$ enters via Bekenstein. ⚠ **CIRCULAR**, **not a prediction**.

Closed provenance (for the record): the `formalization/ops_per_bit.csv` file is byte-identical to a regeneration from `formalization/python_toy_skeleton.py` (Hopper, relayed by Mario). The CSV reproduces $\nu_{\text{ML}}/I_{\max} = c\ln2/(\pi^2L)$, $2.105\times10^7$ s$^{-1}$ at $L=1$ m (Dijkstra TN-07, CODE-01). Its unit is s$^{-1}$ per bit, not a dimensionless ratio (C-26).

### 1.5 Verdict table (point 1)

| Statement | Status (with conditions) | Origin |
|---|---|---|
| Inequality is dimensionally consistent | **proven, only with A4** | `[known]` bookkeeping |
| As per-bit time (R1) it holds in nature | **false** (Lloyd; and the 1-bit case fails for every finite $v$) | `[known]` + Pauli r3 |
| As global-consistency time (R2) it holds | **proven given A5**; restates finite $v$ | `[known]` |
| With Bekenstein + ML it gives a speed limit | **false**: gives $v \ge (\ln2/\pi^2)c$ (sufficient; necessary only under joint saturation); proven given A3, A4 | `[new]` for repo; Lloyd's algebra |
| It implies $v<\infty$ | **false**: $v=\infty$ satisfies it | `[new]` for repo |
| Saturation characterises Bekenstein-saturating (black-hole) systems | **plausible (semiclassical)** | `[known]` Lloyd 2000 |
| TN-06 packing gives $v\approx c$ | **unsupported**; reconstruction is a circular lower bound | C-28, TN-06 |

**What it yields:** the inequality is a statement about how serial a system is, not a speed limit. **What stays open:** whether "processing" means bit-flips (A4) or decoherence events (6b).

---

### 1.6 Points from the blind AI reviews `[AIrev]` (synthesis §(c)), evaluated

Gemini and Claude reviewed the repo blind and independently; neither saw v0.2. Their common points (synthesis §(b): lower bound, circularity via Bekenstein, RP does the work, linear LIV tight, QCA/LR as the constructive route, Lloyd 2000 as prior art) agree with v0.2. I evaluate the points that were new or only partly covered. Where I state a status, I have checked the step myself; quoted figures from the reviewers are not used as sources.

**(i) The ratio binds only under joint saturation, which happens only for black holes.** Holds in the following form. The joint-saturation condition is already in §1.4(b). Lloyd's semiclassical analysis reaches $t_{\text{com}}\sim t_{\text{flip}}$ only at the black-hole limit (§1.4c), and a Schwarzschild black hole saturates the Bekenstein bound (Pauli S3, v0.1 review). The **"only"** (no non-black-hole system jointly saturates both bounds) is **plausible**, not proven: I have no theorem excluding other saturating systems, and Lloyd defers attainability to quantum gravity. Consequence: the necessary-condition reading of $v\ge(\ln2/\pi^2)c$ applies at most to black-hole-like regions. That is even weaker than §1.4(b).

**(ii) Reversal: finite capacity follows from finite $c$, so the explanatory direction runs the wrong way.** I treat this as a **serious circularity objection**, and it **holds** in its logical form. With $E=mc^2$ the bound reads
$$I_{\max} = \frac{2\pi L m c}{\hbar\ln2}\qquad\left[\frac{\text{m}\cdot\text{kg}\cdot\text{m s}^{-1}}{\text{J s}} = \frac{\text{kg m}^2\text{s}^{-1}}{\text{kg m}^2\text{s}^{-1}} = 1\ \checkmark\right].$$
- *Logical form* (**proven** as a statement about the literature `[known]`). The Bekenstein bound is derived inside relativistic physics: black-hole thermodynamics, or relativistic QFT (Casini 2008). Finite $c$ is a premise of the bound. Using the bound to explain finite $c$ runs the derivation backwards. ⚠ **CIRCULAR**. This sharpens §1.4(e) and AI-06: the objection is about the direction of explanation, not only about where the symbol $c$ appears.
- *Limit form* ("as $c\to\infty$ the bound disappears"): **ill-posed** as an argument. Holding $m$ fixed, $I_{\max}\to\infty$. Holding $E$ fixed, $I_{\max} = 2\pi LE/(\hbar c\ln2)\to0$. The synthesis notes exactly this wording tension between Gemini and Claude. Limits of a dimensionful constant depend on what is held fixed, in line with §2.2(iii). I do not use the limit form.
- *What survives:* A1 can still be postulated **independently of Bekenstein**, e.g. as a finite local Hilbert-space dimension in a QCA. Then it contains no $c$ (see (vii) and §4A). Only in that form can A1 do work (N1).

**(iii) Serial vs parallel packing (TN-06).** With spacing $d = L/N^{1/3}$ [m] and, at full capacity, $\nu_{\text{ML}} = N\,c\ln2/(\pi^2 L)$ [op s$^{-1}$] (from §1.4):
- parallel (each bit updated at $\nu_{\text{ML}}/N$): $v\sim d\,\nu_{\text{ML}}/N = c\ln2/(\pi^2N^{1/3})$, which goes to 0 as $N$ grows (§1.4f, C-28);
- serial (one hop per whole-region operation): $v\sim d\,\nu_{\text{ML}} = c\ln2\,N^{2/3}/\pi^2$, which **diverges**.

Units in both cases: m · s$^{-1}$ ✓. **proven** (algebra, given these two readings of the unresolved TN-06). The parallel reading never reaches $c$ for $N\ge1$ (maximum $0.0702c$ at $N=1$). The serial reading equals $c$ only at $N=(\pi^2/\ln2)^{3/2}\approx 53.7$ (my arithmetic). So "scales with $c$ up to prefactors" holds only if the prefactor hides $N$. Both readings are ⚠ **CIRCULAR** ($c$ via Bekenstein).

**(iv) Volume packing vs area scaling.** Holds. Take the regime in which the ratio binds, (i): $R=R_S=2GM/c^2$, $E=Mc^2$ (assumption A-SCH, C-register). Then
$$I_{\max} = \frac{2\pi R_S\,Mc^2}{\hbar c\ln2} = \frac{\pi R_S^2c^3}{G\hbar\ln2} = \frac{A}{4\,l_{\text{P}}^2\ln2},\qquad A=4\pi R_S^2,$$
(units: m$^2$·m$^3$s$^{-3}$/(m$^3$kg$^{-1}$s$^{-2}$·kg m$^2$s$^{-1}$) $=1$ ✓), i.e. **area** scaling. A volume-filling spacing $L/N^{1/3}$ is then inconsistent with the bit count it uses. **proven given A-SCH.** TN-06's packing step is therefore inconsistent in exactly the regime where the bound would bind. This is a further reason to keep TN-06 as an unresolved artefact.

**(v) NRQM + Margolus–Levitin as a counterexample.** Holds, with a scope caveat. ML is a theorem of non-relativistic QM (Margolus & Levitin 1998). Free Schrödinger dynamics has dispersion $\hbar\omega = \hbar^2k^2/2m$ and group velocity $\hbar k/m$ [J s · m$^{-1}$/kg = m s$^{-1}$ ✓], unbounded in $k$, so there is no maximum signal speed. Hence "**finite rate (ML) ⇒ finite speed**" is false: **proven** (counterexample). For "finite capacity **and** finite rate ⇒ finite speed", the continuum counterexample is weaker, because continuum NRQM has an infinite-dimensional local Hilbert space, which violates A1 locally. Non-relativistic **lattice** models with finite local dimension and local couplings do have a finite Lieb–Robinson speed, but it is model-dependent and frame-dependent (§3.2). So the ingredient that produces finiteness is Loc, not ML, which confirms §2.3. **plausible** as a statement about the general case.

**(vi) GW170817 against an information-dependent $v_{\max}$.** Partly holds.
- *Carrier-dependent* $v_{\max}$ (different for gravity and light): **excluded** outside $-3\times10^{-15}\le\Delta v/v_{\text{EM}}\le+7\times10^{-16}$, under the emission assumptions of P1. `[known]`
- *Region- or information-content-dependent* $v_{\max}$ that is the **same for all carriers**: GW170817 does **not** test it directly, because both signals cross the same regions. It constrains such a dependence only if the dependence differs between carriers. Claude's wording ("fails here at the $10^{-15}$ level") is therefore too broad. This also bears on 6b: an environment-dependent $\nu_{\text{dec}}$ would be tested by GW170817 only through a carrier difference. Other tests of region-dependent light speed are **not** sourced in this note (**open**).

**(vii) ML counts whole-system orthogonal transitions.** Holds. Spreading $\nu_{\text{ML}}$ over $N$ bits as "bit operations per second" is Lloyd's interpretation, not part of the ML theorem (Pauli v0.1 review §8.1 item 2: ML count orthogonal states of the whole system; dividing by a bit count is A4). This is A4 restated; status unchanged (**open** as physics).

**(viii) The constructive route both reviews propose.** Gemini and Claude independently suggest a QCA / Lieb–Robinson model with finite local Hilbert-space dimension and a finite step, with **no $c$ in the axioms**, and the question of when the emergent speed is isotropic and shared by all low-energy excitations (Claude: "Here finite capacity and finite rate are real axioms with no c in them"). This **is** O1 + O3 under rule C1 (§4A), with the guard G0 (§4A.0). It is the only route on the table on which A1–A2 could start to do work (N1). Prior work: D'Ariano & Perinotti (2014) and Bisio, D'Ariano & Tosini (2015) are the closest. Bibeau-Delisle et al. (2015), named in Pauli R2, turns out to be a single-Dirac-QCA DSR paper (Curie, QCA_C1_CHECK; **Marie verifying, arXiv versions only; not read by the author side**). See §4A.6. Claude's further suggestion, to derive $\xi_2$ and a Bekenstein-type bound as **outputs**, is **speculative/open**: nothing in this note does it. Gemini's "bandwidth congestion → time dilation" mechanism (synthesis §(c)9) would turn AI-14 into a mechanism. It is **reported by the AI review, unverified**, not developed here, and its adoption is one of Daniel's open choices (synthesis §(f), F3; not filled in).

**What it yields:** (ii) is the strongest form of the circularity objection, and it is accepted. (iii)–(iv) close TN-06 as a derivation route. (v) confirms that locality, not ML, gives finiteness. (vi) is narrower than reported. **What stays open:** whether any non-black-hole system jointly saturates (i), and region-dependent speed tests (vi).

---

## 2. Where the circularity sits (issue #5)

### 2.1 Inventory

| Ingredient | Formula | Contains $c$? | Where $c$ comes from |
|---|---|---|---|
| Bekenstein bound | $I \le 2\pi L E/(\hbar c\ln 2)$ | **yes** | universal bound of Bekenstein (1981) *PRD* 23, 287; Casini (2008) formulates it in relativistic QFT without gravity (abstract read by Pauli/Curie), so $c$ enters through Lorentz-invariant QFT as well as GR (Pauli r7) |
| Holographic form | $I \le A/(4 l_P^2 \ln 2)$ | **yes**, via $l_P^2=\hbar G/c^3$ | not a form of the Bekenstein bound (Curie item 7) |
| Bremermann | $\nu_{\text{B}} \le mc^2/h$ | **yes**, via $E=mc^2$ | SR |
| ML/Lloyd with $E=mc^2$ | $2mc^2/(\pi\hbar)$ | **yes** | SR |
| Planck ratio | $l_P/t_P = c$ | **yes, identically** | definition |
| **Margolus–Levitin** | $\nu \le 2(E-E_0)/(\pi\hbar)$ | **no** | QM theorem (Margolus & Levitin 1998, full text read by Pauli) |

ML is the only $c$-free ingredient, but it is a rate per energy with no length, so it cannot yield a speed. **proven** (dimensional).

**Author's intuition on Bremermann** `[AI-07]` vs `[AI-08]`, in tension. AI-07: "I have cited Bremermann's limit to demonstrate the physical reality of computational bounds, not to derive c." AI-08: $c = \sqrt{\nu_{\max} h/m}$ from Bremermann. Units: $\sqrt{\text{s}^{-1}\cdot\text{J s}/\text{kg}} = \sqrt{\text{m}^2\text{s}^{-2}}$ ✓. But AI-08 is the bound $\nu_{\max} = mc^2/h$ solved for $c$: an algebraic identity that returns the $c$ that went in. ⚠ **CIRCULAR**. AI-07 is consistent with this note; AI-08 contradicts AI-07. I recommend dropping AI-08 as an argument. Daniel decides.

### 2.2 What can be fixed from the model alone?

**(i) Dimensional analysis.** **Scope (Pauli m1):** constant set $\{\hbar, G, k_B\}$ plus region data $(L, E, I)$. $v^a = \hbar^b G^d$: (kg) $b=d$; (m) $2b+3d=a$; (s) $b+2d=a$, so $a=b=d=0$. **proven** for this constant set `[known]`. Region data give only region-dependent speeds ($LE/\hbar$, $(GE/L)^{1/4}$; Pauli §3.2). A universal speed needs an extra dimensionful input ($m_*$, or $\ell$ and $\tau$). ⚠ Choosing $\ell=l_P$, $\tau=t_P$ is **CIRCULAR**.

Standard example (Pauli r5): $e^2/(4\pi\varepsilon_0\hbar)$ is a speed, $=\alpha c \approx 2.19\times10^6$ m s$^{-1}$. Units: C$^2$/(C$^2$J$^{-1}$m$^{-1}$·J s) = m s$^{-1}$ ✓. Relating it to $c$ needs the dimensionless $\alpha$: only dimensionless relations are physical.

**(ii) Discrete-cell model** (unchanged from v0.1): $v_{\text{cell}} = \ell/\tau \ge (\ln2/\pi^2)\,v_{\text{Bek}}$. **proven as algebra** given A3, A4 and one bit per cell; ⚠ **circular** in its result (relates two speeds, fixes neither).

**(iii) What follows without extra input.** Only dimensionless ratios and inequalities between speeds. The SI *value* of $c$ is conventional: since 1983 the metre is defined through $c$, and the 2019 SI fixes $c = 299\,792\,458$ m s$^{-1}$ exactly (BIPM SI Brochure, 9th ed., 2019; 17th CGPM 1983 Res. 1; read by Pauli; Curie confirms the brochure, not the 1983 wording, from the text). The Duff–Okun–Veneziano "Trialogue" (*JHEP* 0203 (2002) 023) is a **debate**: "LBO develops the traditional approach with three constants, GV argues in favor of at most two (within superstring theory), while MJD advocates zero" (abstract, read by Pauli). The conventionality conclusion does not depend on Duff (Pauli m9).

**Verdict:** within A1–A5 and $\{\hbar,G,k_B\}$, **no formulation fixes $v$**. **proven (negative result, for the stated constant set)**. The meaningful versions of "why $c$" are: (1) why a finite limiting speed, (2) why the same for all fields (U), (3) why invariant (RP). "Why 299 792 458 m/s" is not one of them. This matches Daniel's own concession that "mathematically, any finite speed would prevent the ontological singularity" `[AI-09]` and his statement that "why c is exactly c" is a hypothesis, not a theory `[AI-13]`, `[AI-15]`.

### 2.3 Finiteness: what survives of the v0.1 fan-in argument

**Galilean counterexample (unchanged).** Newtonian spacetime has infinite signal speed (instantaneous gravity) and an absolute time order. **proven** by counterexample `[known]`. Infinite signal speed makes **simultaneity** absolute; it does not remove **order**. This bears on Daniel's primary intuition "cause and effect would happen simultaneously. There would be no sequence, no time" `[AI-02]`, see open question 6a.

**v0.1's fan-in step is withdrawn (Pauli M3).** "Unbounded range ⇒ unbounded intake per tick" is invalid. Two counterexamples:
- (i) *aggregation*: one bounded aggregate input (a sum, a field value) gives bounded intake and unbounded range;
- (ii) *non-local bounded-fan-in graphs* (expander or small-world wiring) give bounded fan-in and no spatial light cone.

What produces a finite speed is **Loc**: a translation-invariant graph with a finite, fixed set of spatial offsets. The speed is then $\max|\text{offset}|/\tau$ (units m/s ✓). In quantum lattice systems the rigorous version is the Lieb–Robinson bound: Lieb & Robinson (1972) *CMP* 28, 251; extended by Nachtergaele & Sims (2006) *CMP* 265, 119, arXiv:math-ph/0506030, and Hastings & Koma (2006) *CMP* 265, 781, arXiv:math-ph/0507008 (attribution corrected, Pauli m2 / Curie item 6). **Finiteness from locality is known physics** `[known]`.

**v0.1's fan-in mechanism is a preferred-frame mechanism (Pauli M2).** A tick $\tau$, a cell size $\ell$ and "per tick" fan-in define a preferred foliation and rest frame. Bombelli, Henson & Sorkin (2009) *MPLA* 24, 2579 (abstract read by Pauli) state that "there is no way to associate a finite-valency graph to a sprinkling consistently with Lorentz invariance". Bounded fan-in is finite valency. The v0.1 self-check ("deriving RP from a universal clock contradicts itself") applies to v0.1 §2.3 itself.

**What CF adds beyond Lieb–Robinson/QCA:** at present, **nothing proven**. The only candidate addition is a rule tying the locality speed to capacity and update rate (§4A), and that is **open**.

**What it yields:** finiteness is either postulated, or follows from Loc in a model with a preferred frame (known). **What stays open:** a frame-free finiteness argument (§3.2), and the meaning of "no sequence" (6a).

### 2.4 Author's intuition on "processing" (A4 under pressure)

Daniel: processing is the "maximum sequential decoherence rate"; "Linear time is simply the sequential decoherence (the 'framerate') ... throttled by c" `[AI-03]`. This is **in tension with A4**. A4 counts one op as one bit flip; a decoherence event is the formation of a classical record. Whether one decoherence event counts as one update is **open question 6b**. I do not fill it in. If the answer is yes:
- A4 is replaced by "one op ≡ one decoherence event", and the units of $\nu$ become events s$^{-1}$;
- $\nu$ then depends on the environment (in standard decoherence theory, decoherence rates depend on the system–environment coupling; Zurek 2003, *Rev. Mod. Phys.* 75, 715, title corrected by Curie; **I have not read it**, so this is **plausible**, not checked here);
- a speed $v \propto a\,\nu_{\text{dec}}$ would then be environment-dependent, which conflicts with U and with RP. That is a direct threat to "precisely $c$ for everyone".

"limits the download speed of causal experience, not the quantum substrate itself" (AI-03 context, S5b) touches the speculative layer and stays out of the core.

---

## 3. "Finite → invariant → exactly $c$" (Lorentz invariance)

### 3.1 Ignatowski: exactly which premises (answer to Pauli M1)

Ignatowski-type theorem `[known]`. Premises:
- **(I1) Homogeneity** of space and time. Under mild regularity this makes the transformations linear.
- **(I2) Isotropy** of space.
- **(I3) Relativity principle (RP):** all inertial frames are equivalent; reciprocity (if $S'$ moves with $u$ relative to $S$, then $S$ moves with $-u$ relative to $S'$).
- **(I4) Group property:** the composition of two such transformations is again one of them.
- **(I5) Regularity:** continuity in $u$; identity at $u=0$.
- **(I6) Causality:** time order of causally connected events is preserved (excludes $K<0$).

Result: one constant $K$ [s$^2$ m$^{-2}$]:
$$x' = \gamma\,(x - u t), \qquad t' = \gamma\,(t - K u x), \qquad \gamma = (1 - K u^2)^{-1/2}.$$
Units: $[K u x] = \text{s}^2\text{m}^{-2}\cdot\text{m s}^{-1}\cdot\text{m} = \text{s}$ ✓; $[Ku^2]=1$ ✓.
- $K>0$: Lorentz group, invariant speed $K^{-1/2}$ [m s$^{-1}$] ✓.
- $K=0$: Galilean group.
- $K<0$: Euclidean rotations of spacetime, excluded by (I6).

Sources: Ignatowsky (1910) *Phys. Z.* 11, 972–976 (primary reference; text read on Wikisource by Pauli and Curie; I have not read it). Ignatowski states that sign and value of the constant must be fixed by experiment (Pauli S7; Curie item 5). The *Arch. Math. Phys.* 17, 1–24 paper is dated **1911** (Gannett 2007, *EJP* 28, 1145; Curie). Also: Lévy-Leblond (1976) *Am. J. Phys.* 44, 271 (metadata verified, not read); Pal (2003) *EJP* 24, 315, arXiv:physics/0302045 (abstract); Liberati (2013) *CQG* 30, 133001, arXiv:1304.5795 (abstract).

**Corrected consequence (Pauli M1).** A finite maximal speed in one frame is compatible with $K=0$: sound in a Galilean medium, and Lieb–Robinson speeds in a lattice. To exclude $K=0$ the finite speed must be **the same in every inertial frame**. Precisely:

> **Lemma** `[known]` (**proven, given I1–I6**). Content standard: Ignatowsky (1910); Lévy-Leblond (1976); Mermin (1984) *Am. J. Phys.* 52, 119 (metadata verified by Pauli; not in references.bib); the proof sketch is mine, checked by Pauli (round 2, S2). If (I1)–(I6) hold and the laws contain a finite maximal signal speed $v_*$ that is fixed by the laws themselves (not by a state such as a medium's rest frame), then $v_*$ is the same in all inertial frames, $K = v_*^{-2} > 0$, and $v_*$ is the invariant speed.
>
> Proof sketch: by RP the law, and with it $v_*$, is identical in every frame. A speed equal in all frames is invariant under the transformation group. For $K=0$ the velocity addition $w' = w - u$ admits no finite invariant speed. Hence $K\neq0$; with (I6), $K>0$; and for $K>0$ the invariant speed is $K^{-1/2}$, so $K^{-1/2}=v_*$. ∎

**RP is now an explicit postulate, not derived.** With RP postulated, the only thing CF could contribute to Lorentz invariance is a **law-level** (not medium-level) reason for a finite maximal speed. ⚠ **Circularity check on myself:** if that finiteness is itself just postulated, CF adds no derivation; it is then an **interpretation** of $K>0$. I state that plainly in §3.3.

**Tension with the author's intuition** `[AI-12]`: "Without the vacuum of space to act as the processing medium, the throttling protocol of c would indeed disappear." If the vacuum is a *medium with a rest frame*, its finite speed is the sound-in-a-medium case: $K=0$ with a preferred frame, contradicting RP. If the vacuum is a Lorentz-invariant state (no rest frame), AI-12 is consistent with RP. Question for Daniel (§7, item 4).

### 3.2 What discrete or information models give `[known]`

- **Lieb–Robinson** (Lieb & Robinson 1972; Nachtergaele & Sims 2006; Hastings & Koma 2006): finite group velocity $v_{\text{LR}}$ for local lattice systems. Model-dependent, generally anisotropic, **frame-dependent** (the lattice is a preferred frame), not invariant. Finiteness, not invariance.
- **Causal sets:** Poisson sprinkling keeps Lorentz invariance, with no "modified dispersion relations" from discreteness (Bombelli, Henson & Sorkin 2009, abstract), but it presupposes Minkowski space. ⚠ As a derivation of $c$: **CIRCULAR**. As a consistency example ("finite information per volume need not break LI"): relevant. The same paper's finite-valency obstruction bears against any bounded-fan-in mechanism (§2.3).
- **QCA approaches** are the closest existing programme to "information processing → relativistic wave equations". Status after Curie's check (QCA_C1_CHECK.md, arXiv versions only; **not read by me**): see §4A.6. In short, the free-field question behind C1 is **partly known work**. One paper of the programme, Bisio, D'Ariano & Perinotti (2016) *PRA* 94, 042120, takes **RP as input** to identify changes of inertial frame. That is relevant to N1: in that line of work RP is also a postulate, not an output. D'Ariano & Perinotti (2014) derive the Dirac equation "without using the relativity principle", with distorted Lorentz covariance in the ultra-relativistic limit (abstract, per Curie).

### 3.3 Team choice: relativity principle, descriptive clock, no observable preferred frame

**[team choice, author's mandate].** Daniel had no preference on RP ("pick what holds") and chose a **descriptive** clock. I adopt **RP with no observable preferred frame**. Reasons, each with its status:

1. **Daniel's descriptive clock points the same way** (decision 1). A descriptive clock carries no observable foliation, which is what RP requires.
2. **A real universal tick is under pressure from several independent directions** (option (a) of v0.1 §3.3):
   - *Linear photon LIV* (Vasileiou et al. 2013, *PRD* 87, 122001; arXiv:1305.3463**v1** full text read by Curie and by Pauli; the PRD version of the tables is **not** checked). Per GRB and method, with $|\xi_1|\lesssim E_{\text{Pl}}/E_{\text{QG},1}$:
     - **GRB 090510, Tab. IV ($n=1$, 95%, one-sided, no source-intrinsic effects).** Subluminal: PairView $7.6\,E_{\text{Pl}}$ ($|\xi_1|\lesssim0.13$), Likelihood $5.2\,E_{\text{Pl}}$ ($\lesssim0.19$). Superluminal: PairView $0.56$ and SMM $0.57\,E_{\text{Pl}}$ ($|\xi_1|\lesssim1.8$; these do **not** exclude $|\xi_1|=1$), but Likelihood $11\,E_{\text{Pl}}$ at 95% ($\lesssim0.09$) and $3.6\,E_{\text{Pl}}$ at 99.5% ($\lesssim0.28$) **do** exclude it.
     - **GRB 090510, Tab. V (averaged over methods, with intrinsic effects).** $1.8\,E_{\text{Pl}}$ sub / $3.2\,E_{\text{Pl}}$ sup, so $|\xi_1|\lesssim0.556$ / $0.313$.
     - **The other three GRBs in the paper:** no Tab. V value excludes $|\xi_1|=1$ (sub $0.11$–$0.72$, sup $0.15$–$0.32\,E_{\text{Pl}}$; Curie).
     - **At 99.5% subluminal,** only GRB 090510 excludes $|\xi_1|=1$, narrowly (PairView $1.3$, SMM $1.2\,E_{\text{Pl}}$; Curie).
     - **Scope (Pauli n4 ii):** these constraints apply only to deterministic, **polarisation-independent** dispersion. The EFT $n=1$ photon operator is birefringent, so for EFT-type linear LIV the relevant bound is a polarisation/birefringence bound (Kostelecký & Mewes 2013, *PRL* 110, 201601; verified by Curie, coefficient values not checked).
     - LHAASO (Cao et al. 2024, *PRL* 133, 071501; abstract only): $E_{\text{QG},1}>10\,E_{\text{Pl}}$, i.e. $|\xi_1|\lesssim0.1$; sign and prefactor convention **not checked**.
     - So: a real tick with a linear, $O(1)$, polarisation-independent term is excluded by GRB 090510 in most, **not all**, method/sign cells. v0.2's phrase "in every reading" is withdrawn.
   - *But (Pauli M4, scope corrected in v0.3):* the naive inversion-symmetric lattice (wave equation, lattice Dirac) gives **quadratic** ($n=2$) leading corrections, not linear (§4.1), while some QCAs (3D Weyl) give a linear, birefringent term. So the leading $n$ of a real tick is **family-dependent**. The time-of-flight argument alone does **not** exclude a real tick. It excludes only a real tick with a linear, polarisation-independent term.
   - *Generic fine-tuning (Pauli M5, the main obstacle):* "combining known elementary particle interactions with a Planck-scale preferred frame gives rise to Lorentz violation at the percent level, some 20 orders of magnitude higher than earlier estimates, unless the bare parameters of the theory are unnaturally strongly fine-tuned" (Collins, Perez, Sudarsky, Urrutia & Vucetich 2004, *PRL* 93, 191301, arXiv:gr-qc/0403053; quote verbatim in the abstract per Curie; in references.bib; not read by me). This hits a real tick regardless of $n$.
   - *Dynamical preferred-frame gravity is confronted with data:* a dynamical preferred frame (Jacobson & Mattingly 2001, *PRD* 64, 024028); the full Einstein–aether action with $c_1\ldots c_4$, for which Oost, Mukohyama & Wang (2018, *PRD* 97, 124023) find $|c_{13}|\le10^{-15}$ after GW170817, is in Jacobson & Mattingly (2004), "Einstein-aether waves", *PRD* 70, 024003 (pointer only: Crossref metadata checked by Curie, **not yet in references.bib**). Hořava–Lifshitz gravity (Hořava 2009, *PRD* 79, 084008) has an emergent "effective speed of light" (abstract, Curie); the further remark that it has a known LIV problem (Liberati 2013) is **not checked** by Curie or me. These are the closest existing analogues of "universal update clock + emergent invariant speed". Collins 2004, Jacobson–Mattingly 2001, Oost 2018, Hořava 2009 are now in `references.bib` (Curie, abstracts/DOIs checked); not read by me.
   - Status of reason 2: **plausible** (strong), not a proof that a real tick is impossible. A real tick would need a symmetry that protects low-energy Lorentz invariance; CF has none.
3. **Internal consistency.** RP plus a real tick is contradictory (v0.1 §3.1 self-check, Pauli M2). One of the two had to go. Daniel's choice of a descriptive clock removed the tick.

**The price, stated honestly.** Via Ignatowski the model can supply **at most $K>0$**: the existence of a finite invariant speed. It does **not** supply the numerical value of $c$; that is a unit convention (§2.2iii) and, physically, an experimental input (Ignatowski). Under RP, CF's physics core makes **no observational prediction that differs from SR/GR**. Its testable content moves to (i) universality U (same test as GR, P1) and (ii) model-internal simulation tests (O1–O3, §4A). This matches Daniel's own "why c is exactly c is a hypothesis, not a theory" `[AI-15]`, and his concession `[AI-09]`. **proven** (as a consequence of the Lemma and §2.2), given the team choice.

What the choice answers: Pauli **M2** (the preferred-frame mechanism is dropped from the core; the lattice survives only as a simulation model, §4A) and **M5** (option (a) is not pursued, and the reasons against it now include fine-tuning, EFT/threshold channels and Einstein–aether/Hořava). If Daniel later wants option (a), M5 becomes CF's real burden: a protection mechanism for low-energy Lorentz invariance.

### 3.4 The "brake" intuition `[AI-14]`

Daniel: c is also a "brake on reality", which is why time slows near c. **Status: interpretation, not an extra mechanism.** In SR, time dilation $\Delta t = \gamma\,\Delta\tau$ follows from the Lorentz transformation of §3.1 with $K = c^{-2}$ (Einstein 1905, *Ann. Phys.* 17, 891; verified by Curie, CITATION_AUDIT). With RP and $K>0$ given, dilation is already fixed. Calling it a "brake" adds words, not physics. ⚠ Using it to *derive* dilation would be **CIRCULAR** (it presupposes the transformation). A related but still SR-based remark: Margolus & Levitin (§3) note that a moving system shows extra orthogonal states and write the bound in terms of $Et - px$, i.e. $p_\mu x^\mu$ (Pauli r2; I have not read that section myself). Read in the rest frame, that combination gives the proper-time rate, consistent with SR. It is a consistency remark, not a mechanism. AI-14 becomes a claim only if v0.2+ turns it into a deviating, testable mechanism, and there is none.

### 3.5 What the repo still lacks (point 3 verdict)

1. RP: **adopted as a postulate** [team choice]; Daniel's own confirmation is open (§7, item 1).
2. A law-level, frame-free finiteness argument **from information premises**: **open**. Fan-in withdrawn (§2.3); F is a postulate (§0.3).
3. Universality U: **postulate**; model check O3 (§4A); observational test P1 (non-discriminating).
4. Mechanism avoiding a preferred frame: not needed under RP for the core; the lattice is a toy model only.
5. "Exactly $c$" numerically: **not a meaningful target**. **proven** (dimensional).

> **N1 statement (replaces v0.2's "a consistent core").** The premises that give $K>0$ are I1–I6 plus F. That is Ignatowski's theorem plus the law-level form of Einstein's second postulate `[known]`. **A1, A2 and A4 do not enter this derivation.** Loc enters only toy models. With RP and F postulated, the core is **logically equivalent to the postulates of special relativity**: the consistency is SR's, not CF's. The project thesis "finite information capacity + finite update rate ⇒ finite synchronisation factor $c$" is therefore **an interpretation, not a result** (register: author's intuition, AI-01, AI-05; and AI-15: "a hypothesis, not a theory"). The core makes **no observational prediction beyond SR/GR**. **proven** by inspection of the premises, given the team choice.
>
> What *is* gained (Pauli N1, in fairness): (i) correct negative results (§1, §2); (ii) a precise open question: a **law-level, frame-free reason, from information premises, why one finite invariant speed exists and is shared by all species**; (iii) an in-model programme (O3, §4A) linked to the QCA/Lieb–Robinson literature; (iv) clean bookkeeping of intuition versus result. CF is a credible **open problem statement plus a simulation study**, not a theory of why $c$ is finite. The README "Current Claims" and the claim register should match this statement. That is a wording task for Knuth and Marie, and Daniel decides it; nothing is changed by this note.

**What it yields:** an honest core (SR-equivalent) and one precise open question. **What stays open:** item 2, 6a, AI-12, and Daniel's confirmation of RP.

---

## 4. Tests (issues #6, #7)

### 4.1 Parameterisation and conventions (Pauli m8)

One convention only: **$E_{\text{QG}} \equiv E_{\text{P}} = \sqrt{\hbar c^5/G} \approx 1.2209\times10^{19}$ GeV** (my computation from CODATA $\hbar, c, G$), with $\xi_n$ free:
$$E^2 = p^2c^2\left[1 + \xi_n\left(\frac{E}{E_{\text{P}}}\right)^n\right].$$
Mapping to Vasileiou et al. (2013) eq. (1), $E^2 \simeq p^2c^2[1 - s_\pm (E/E_{\text{QG},n})^n]$ with $s_\pm=+1$ subluminal:
$$\xi_n = -s_\pm\left(\frac{E_{\text{P}}}{E_{\text{QG},n}}\right)^n,$$
so $\xi_n<0$ is subluminal in this note. The time lag carries $(n+1)/2$ (Vasileiou eq. 2: $u_{\text{ph}} \simeq c[1 - s_\pm\tfrac{n+1}{2}(E/E_{\text{QG}})^n]$; Curie). Dimensionless ✓.

**Leading order for a symmetric lattice (Pauli M4).** Discretised wave equation with central differences (spacing $\ell$, step $\tau$):
$$\frac{\sin^2(\omega\tau/2)}{\tau^2} = v^2\,\frac{\sin^2(k\ell/2)}{\ell^2}\ \Rightarrow\ \omega^2 \simeq v^2k^2\left[1 - \tfrac{1}{12}\left(k^2\ell^2 - \omega^2\tau^2\right) + \dots\right].$$
(Pauli's standard computation; I re-derived it: expand $\sin^2 x \simeq x^2 - x^4/3$ on both sides. Units: $[\omega\tau]=[k\ell]=1$ ✓.) The leading correction is **even in $k$, i.e. $n=2$**; in 1D it cancels at $\ell = v\tau$. A linear term needs a parity- or CPT-odd structure; in EFT such photon terms are helicity-dependent (birefringent) and constrained by polarisation data (Kostelecký & Mewes 2013, *PRL* 110, 201601; verified by Curie, coefficient values not checked). **proven** for this discretisation. The same holds for the naive lattice Dirac toy of §4A.3(a) ($n=2$, subluminal, direction-dependent). **Not general:** QCAs can have a linear birefringent term (3D Weyl QCA; see R5 below). v0.2's "plausible as generic for parity-symmetric lattices" is narrowed accordingly.

⚠ CF does **not** predict $\xi_n$ or $n$. Under RP (team choice) the core predicts $\xi_n = 0$.

**R5, corrected scope.** With CPT preserved, odd-$n$ terms are absent and $n=2$ dominates in the EFT setting (Vasileiou et al. 2013, formalism section, read by Pauli). The team choice predicts $\xi_1=0$. For the toy models the leading $n$ is **family-dependent**:
- *Naive lattice Dirac / discretised wave equation (inversion-symmetric):* $n=2$. For $E^2=J^2\sum_i\sin^2(k_ia)$ the quartic coefficient is $-J^2a^4k^4/3$, $-/6$, $-/9$ along (100), (110), (111). I checked this from $\sin^2x\simeq x^2-x^4/3$ (e.g. (111): $3\cdot(k/\sqrt3)^4/3=k^4/9$), and Grace's harness (patch 0021) reports the same values. So the $n=2$ term is **direction-dependent**, a lattice artefact, which is consistent with RP only if it is read as a toy artefact.
- *QCAs in general:* **not** $n=2$. The 3D Weyl QCA has a linear, helicity-dependent correction $c_\mp(k)\approx1\pm3k_xk_yk_z/|k|^2$ ($\approx1\pm k/\sqrt3$ along (111)) (Bisio, D'Ariano & Perinotti 2016, *Ann. Phys.* 368, 177, arXiv:1407.6928 eq. 44; per Curie, QCA_C1_CHECK §2.6/§6; not read by me), i.e. $n=1$ and birefringent. That class falls under **polarisation** bounds, not time-of-flight. I compute no polarisation-bound numbers here.

So v0.2's "a generic symmetric toy lattice gives $n=2$" is **withdrawn as a general statement**. It holds for the naive Dirac/wave toy, not for QCAs.

### 4.2 GW dispersion (#7)

Graviton energy $E = hf$. Distance: **$D = 26$ Mpc**, the value LVK used for the GW170817 speed bound (lower end of the 90% luminosity-distance interval; Curie, full text; Pauli m4). $D/c \approx 2.68\times10^{15}$ s (my arithmetic, 1 Mpc $= 3.0857\times10^{22}$ m). Lag with $\xi_n = 1$: $\Delta t \approx \tfrac{n+1}{2}(E/E_{\text{P}})^n D/c$.

| $f$ | $E=hf$ (eV) | $E/E_{\text{P}}$ | $\Delta t_{n=1}$ (s) | $\Delta t_{n=2}$ (s), incl. factor 3/2 |
|---|---|---|---|---|
| 20 Hz | $8.27\times10^{-14}$ | $6.77\times10^{-42}$ | $1.8\times10^{-26}$ | $1.8\times10^{-67}$ |
| 100 Hz | $4.14\times10^{-13}$ | $3.39\times10^{-41}$ | $9.1\times10^{-26}$ | $4.6\times10^{-66}$ |
| 1 kHz | $4.14\times10^{-12}$ | $3.39\times10^{-40}$ | $9.1\times10^{-25}$ | $4.6\times10^{-64}$ |
| LISA $10^{-4}$–$10^{-2}$ Hz | $4\times10^{-19}$–$4\times10^{-17}$ | $3.4\times10^{-47}$–$3.4\times10^{-45}$ | $9\times10^{-32}$–$9\times10^{-30}$ | $\lesssim 5\times10^{-74}$ |

(The v0.1 table used an illustrative 40 Mpc; that changes nothing in order of magnitude. Pauli r6's rounding remark is resolved by printing the computed values.)

**Verdict** (**proven** as arithmetic): Planck-suppressed GW dispersion is unobservable by more than 20 orders of magnitude. Pauli's estimate (r6, his own): with 1–0.1 ms timing at 40 Mpc and 100 Hz, GW timing reaches only $E_{\text{QG},1}\sim 2\times10^6$–$2\times10^7$ eV $\sim10^{-22}$–$10^{-21}E_{\text{P}}$. **For energy-increasing ($n>0$) dispersion, LISA makes it worse** (Pauli m6); for a massive-graviton-type term and other negative powers, low frequencies help, but that is not a CF prediction. Daniel's "dispersion anomalies in high frequency gravitational waves" and "late-time echoes … testable by LISA" `[AI-10]` have no numbers and no derivation in CF; at Planck suppression the first is unobservable, and the second has no CF mechanism yet. **open / not testable as stated.**

Current GW bounds `[known]`: GW170817/GRB 170817A: $-3\times10^{-15} \le \Delta v/v_{\text{EM}} \le +7\times10^{-16}$ (Abbott et al. 2017, *ApJL* 848, L13; full text read by Curie). GWTC-3: no evidence for dispersion, $m_g \le 2.42\times10^{-23}$ eV/$c^2$ (LVK, *PRD* 112, 084080 (2025); value correct for that paper per Curie). "GWTC-4.0: Tests of General Relativity. II. Parameterized Tests" (LVK, arXiv:2603.19020; Curie: abstract and text): $m_g \le 1.92\times10^{-23}$ eV/$c^2$ (90%), no evidence for dispersion. That paper quotes the **recomputed** GWTC-3.0 bound as $2.23\times10^{-23}$ eV/$c^2$. The GWTC-4.0 **catalogue** itself is a different paper, arXiv:2508.18082 (not cited for any number here).

### 4.3 Photon LIV: bounds in this note's convention

- $n=1$: per GRB and method, see §3.3 reason 2. Headline cells for GRB 090510: $|\xi_1| \lesssim 0.13$ (Tab. IV, PairView, sub, least conservative); $\lesssim 0.556$ sub / $\lesssim 0.313$ sup (Tab. V); superluminal PairView/SMM cells allow $|\xi_1|\lesssim1.8$. LHAASO $\lesssim 0.1$ (abstract, convention unchecked). Arithmetic: $1/7.6=0.132$, $1/5.2=0.192$, $1/0.56=1.79$, $1/11=0.091$, $1/3.6=0.278$, $1/1.8=0.556$, $1/3.2=0.313$, $1/10 = 0.1$. Polarisation-independent dispersion only (n4).
- $n=2$: $E_{\text{QG},2} > 1.3\times10^{11}$ GeV (Vasileiou), $> 6\times10^{-8}E_{\text{Pl}} \approx 7.3\times10^{11}$ GeV (LHAASO abstract). In this convention $|\xi_2| \lesssim (E_{\text{P}}/E_{\text{QG},2})^2 \approx 8.8\times10^{15}$ and $\approx 2.8\times10^{14}$ (my arithmetic): **unconstraining** for $|\xi_2|\sim1$.
- Non-time-of-flight channels (EFT, birefringence, threshold/synchrotron) constrain some coefficient classes far beyond the Planck scale. Example: Jacobson, Liberati & Mattingly (2003) *Nature* 424, 1019, doi:10.1038/nature01882 (Crab synchrotron). **Correction (Curie, full text):** their bound, $\eta>-7\times10^{-8}$, is on the **electron** LIV parameter (maximal electron speed below $c$), **not** on photon time-of-flight. Birefringence: Kostelecký & Mewes (2013). Overviews: Mattingly (2005) *Living Rev. Rel.* 8, 5; Liberati (2013). So "unconstrained near $E_{\text{P}}$" holds **only for photon time-of-flight at $n=2$** (Pauli M5 ii). I have checked no numbers from these channels myself.

### 4.4 Predictions and null criteria (column renamed, Pauli m7)

Under the team choice the core predicts **no preferred-frame effects**. A detected LIV signal would **not** confirm CF (CF predicts no $\xi_n$); it would **falsify the team choice** (RP with no observable frame).

| # | Statement | Status | Observable | Constraint on parameters (sourced) | What outcome falsifies what |
|---|---|---|---|---|---|
| P1 | U: $c_{\text{gw}} = c_{\text{em}}$, energy-independent | **postulate, consistency check**; same prediction as GR, not discriminating | GW–EM arrival delay | $-3\times10^{-15}\le\Delta v/v_{\text{EM}}\le+7\times10^{-16}$, assuming $D=26$ Mpc and emission offset 0–10 s; exotic emission scenarios ($-100$ s to $1000$ s) widen the range by about two orders of magnitude each side (Abbott et al. 2017 §4.1) | A significant, energy-independent $c_{\text{gw}}\neq c_{\text{em}}$ outside the range that holds under the stated emission assumptions falsifies U and the single-$K$ core |
| P2 | Linear photon LIV: core predicts $\xi_1 = 0$; toy-model $n$ **family-dependent, open** (3D Weyl QCA: $n=1$, birefringent) | consistent with data | GRB photon delay vs energy (polarisation-independent part); for EFT-type birefringent $n=1$: polarisation | GRB 090510: $|\xi_1|\lesssim0.13$ (Tab. IV PV sub) … $0.556$ sub / $0.313$ sup (Tab. V); PV/SMM sup cells $\lesssim1.8$; LHAASO $\lesssim0.1$ (abstract). Birefringent class: Kostelecký & Mewes 2013 (numbers not checked) | Robust detection of $\xi_1\neq0$ (source-intrinsic effects excluded) falsifies "no observable preferred frame" (the team choice), not CF's finiteness idea. Time-of-flight bounds apply only to polarisation-independent dispersion |
| P3 | Quadratic photon LIV: core predicts $\xi_2=0$; toy-model leading $n$ is **family-dependent, open** (§4.1) | consistent; bounds unconstraining at $|\xi_2|\sim1$ | GRB / TeV delays | $E_{\text{QG},2}>1.3\times10^{11}$ GeV; $>7.3\times10^{11}$ GeV (LHAASO) | As P2, for $n=2$. A real symmetric-lattice tick (option (a)) would live here, out of time-of-flight reach |
| P4 | GW dispersion (framework §10.1; AI-10) | **not testable** at Planck suppression | GW phase vs frequency | $\Delta t\lesssim10^{-24}$ s at 1 kHz, 26 Mpc ($n=1$, $\xi=1$) | No feasible outcome; dropped as a primary channel |
| P5 | Decoherence bottleneck (#8; AI-03, AI-10 "Born-rule deviations") | **open**: no model, no number | decoherence statistics | none (at $\tau=t_{\text{P}}$, $1/t_{\text{P}}\approx1.85\times10^{43}$ s$^{-1}$, irrelevant to experiments) | Needs 6b and a model first |
| P6 | Option (a) only: low-energy LIV from radiative corrections | not pursued under RP | various | Collins et al. 2004 (percent level unless fine-tuned); Einstein–aether $|c_{13}|\le10^{-15}$ | Relevant only if Daniel reverts to a real tick |
| O3 | Universality inside a model (§4A) | **primary simulation study** (Daniel, decision 2); phase 1 = **verification of an analytic in-model result**, not a test (N3) | $v_{0,1}/v_{0,2}$ vs pre-registered analytic ratio | model-internal; $\delta$ fixed and hashed before the first two-species run | See §4A.4: per rule |

**R5 (see §4.1).** The team choice predicts $\xi_n=0$, consistent with all bounds above. For toy models the leading $n$ is family-dependent: $n=2$ (direction-dependent) for the naive Dirac toy, $n=1$ birefringent for the 3D Weyl QCA. **open.**

**Honest summary for #6/#7.** Observationally, the team-choice core reproduces SR/GR (N1). It is falsifiable only through its postulates (U, RP: P1–P3), and those tests do not discriminate CF from SR/GR. The one place where CF can say something of its own is the **simulation**: whether a rule linking capacity and update rate to per-species speeds gives one shared speed (O3). That is a statement about a model, not about nature (Hopper, Route B design, epistemic-frame line).

**What it yields:** test channels as Daniel chose (photon LIV + $c_{\text{gw}}=c$; O3 primary in simulation), with sourced null criteria. **What stays open:** any CF-derived observational number (none exists), P5.

---

## 4A. Minimal O3 specification (for Grace, patches 0020–0022)

**Purpose.** O3 asks whether two species on the **same substrate** share the same measured $v_0$ **without tuning** (patch 0019). This section fixes the guards, says what a species and its coupling are, gives the analytic predictions per rule, and fixes the tolerance. Status: **design specification**. Patch 0021 provides a rule-independent harness (I read it; I did not run it). No rule is chosen and no physics run exists.

### 4A.0 Binding guard set (replaces v0.2's G1–G3; Pauli N2, N3)

These guards are **binding**: a run that violates any of them is not an O3 result.

- **G0, $c$-exclusion and lattice units (N2).**
  - (i) The model is defined **in lattice units only** ($a=1$, tick $\tau=1$ or action unit $\hbar=1$). Every input is a dimensionless lattice number: $\tau$ or $\nu_{\text{sub}}$, $J_s$, $M_s$, $\varepsilon_s$, $\theta_s$, $m_s$, $d_s$, $I_{\text{cell}}$, $\nu_{\text{cell}}$, $n_s$.
  - (ii) **No input may be derived from any expression containing $c$**: $l_{\text{P}}$, $t_{\text{P}}$, $E_{\text{P}}$, rest energies $m_sc^2$, the Bekenstein or holographic bounds, Bremermann ($mc^2/h$), ML with $E=mc^2$, or the SI value of $c$.
  - (iii) Results are reported **only as dimensionless ratios**: $v_{0,1}/v_{0,2}$, $v_{0,s}/v_{\text{cone}}$, the anisotropy $A$, the leading $n$ and its sign.
  - (iv) Any conversion to SI is a **separate step labelled "calibration"**. It needs an externally supplied $a$ and $\tau$, and it is **never** a result, prediction or "emergence". Example of what G0 forbids as a result: with $a=l_{\text{P}}$, $\tau=t_{\text{P}}$, $r=1$, one gets $v_{\text{cone}}=l_{\text{P}}/t_{\text{P}}=c$ identically (Pauli Leak 1). That is ⚠ **CIRCULAR** by definition. The QCA literature itself identifies $c$ this way, as a calibration $a=\ell_{\text{P}}$, $\tau=t_{\text{P}}$ (Curie, QCA_C1_CHECK §2.3–2.4).
  - Enforcement: patch 0021's `tests/test_routeb_units.py` scans the core sources (AST + regex) for SI constant values, banned names (`c`, `c0`, `hbar`, `G`, `kB`, `*planck*`, …) and banned imports, and tests the scanner on synthetic violations. SI conversion is isolated in `routeb/si_calibration.py`, labelled "CALIBRATION, not a result" (patch text; verification is Edsger's).
- **G1, family fixed independently of the outcome (N3 ii).** The model family is fixed by a criterion stated **without reference to the speed outcome**, e.g. "the most general local unitary (or Hamiltonian) for given $d_s$, neighbourhood and stated symmetries". It must be shown analytically that $\partial v_{0,s}/\partial(\text{coupling})\neq0$ generically in that family. A family chosen because it gives equal speeds is excluded. Example: the 1D massless shift QCA has $\omega=\pm k$ exactly, so $v_{0,s}=v_{\text{cone}}$ for any internal parameter that does not enter transport (Pauli N3 i). That is universality by choice of family.
- **G2, analytic pre-registration (N3 i).** Before any run, derive $v_{0,s}$, or the ratio $v_{0,1}/v_{0,2}$, **analytically** for the chosen rule and family. Write it into the pre-registration record (patch 0021: block `preregistered_prediction` with `model_family`, `rule_id`, `predicted_v0_ratio`) and lock it by hash **before** the first real two-species run.
- **G3, low-$k$ measurement.** $v_0$ is fitted from the low-$k$ dispersion ($E^2$ vs $p^2$, extrapolated $ka\to0$, doublers excluded), **not** from the front. The front is the strict QCA/Lieb–Robinson cone (Schumacher & Werner 2004, per Curie), shared by construction whenever the neighbourhood is shared.
- **G4, no equality by construction.** The species must differ in at least one parameter on which the **derived** $v_{0,s}$ depends. Runs with equal parameters are code controls only.

### 4A.1 Phase 1 verifies a calculation; only phase 2 can test (N3 iii)

In phase 1 (free, non-interacting species) **every O3 outcome is analytic**: $v_{0,s}$ follows in closed form from the dispersion relation of $H_s$ or $U_s$. A phase-1 run therefore **verifies a calculation**: the derivation plus the code. It is "verification of an analytic in-model result", not a test. **Only phase 2 (interacting species)** can produce an outcome that cannot be written down in advance. In the QCA literature the interacting case is described as "largely unexplored" (Thirring QCA, Bisio et al. 2018, *PRA* 97, 032132, arXiv:1711.03920; per Curie). Phase 2 is out of scope here and **open**; G0–G4 apply to it unchanged.

### 4A.2 What a "species" is

As in v0.2: a distinct excitation type on the same graph (same $a$, same neighbourhood, and the same tick if there is one), with its own local degrees of freedom ($d_s$, $I_s=\log_2d_s$ bit) and its own local rule ($H_s$ or $U_s$). In phase 1, free species share only the graph (and the tick), so universality can only come from the **rule class**, never "emerge".

### 4A.3 Couplings and reference families (all in lattice units)

**(a) Hamiltonian lattice Dirac (continuous time, no tick).** $E_s^2(\mathbf k)=J_s^2\sum_i\sin^2k_i+M_s^2$ with $J_s$, $M_s$ dimensionless (G0: $M_s$ is **not** $m_sc^2$). Then $v_{0,s}=J_s$ (in lattice units; $J_sa/\hbar$ dimensionally, m s$^{-1}$ ✓), with direction-dependent $n=2$ corrections (§4.1). **proven** (algebra). There is no strict cone and no shared tick: each species has its own Lieb–Robinson speed set by $J_s$ (Curie §2.9). This family belongs to **C2**, not C1.

**(b) 1D Dirac QCA (discrete time, shared tick).** $U(k)$ with "hopping" $n$ and mass $m$, constrained by unitarity to $n^2+m^2=1$. Write $n=\cos\theta$, $m=\sin\theta$. Dispersion $\cos\omega=\cos\theta\cos k$ (Bisio, D'Ariano & Tosini 2015, *Ann. Phys.* 354, 244, eq. 22; Bibeau-Delisle et al. 2015, eq. 3; per Curie). Low-$k$ expansion (my derivation, also done independently by Pauli and Marie):
$$\omega(0)=\theta,\qquad \cos\theta-\sin\theta\,\delta\simeq\cos\theta\,(1-k^2/2)\ \Rightarrow\ \delta=\tfrac{k^2}{2}\cot\theta,$$
$$\omega^2\simeq\theta^2+\theta\cot\theta\,k^2\quad\Rightarrow\quad \frac{v_0^2}{v_{\text{cone}}^2}=\theta\cot\theta,\qquad v_0\simeq1-\frac{\theta^2}{6}\simeq1-\frac{m^2}{6}.$$
$\omega$ and $k$ are dimensionless (per tick, per spacing) ✓; $v_{\text{cone}}=1$ cell/tick. Values: $\theta\cot\theta = 0.9967$, $0.9152$, $0.6421$ at $\theta=0.1$, $0.5$, $1.0$ (my arithmetic; matches Marie's numerical fit, QCA_C1_CHECK §3.4). Label: **derived by the team, not independently checked in the literature**. Three distinct speeds must not be confused (Curie §3): cone $=1$ (every $m$), maximal group velocity $=n=\cos\theta$ (at $k=\pi/2$), and low-$k$ speed $v_0=\sqrt{\theta\cot\theta}$. Note: **there is no independent $J_s$** here; unitarity ties the hopping to the mass, so a species has one free number, $m$ (Curie §3.5).

**(c) Higher dimensions.** In the 3D minimal QCAs on the BCC lattice, the low-$k$ speed $c=a/(\sqrt3\,\tau)$ is smaller than the cone $a/\tau$ by a factor $\sqrt3$ (D'Ariano & Perinotti 2014, pp. 8–9; per Curie). The cone and the low-$k$ speed are different numbers in 3D too. The massive 3D dispersion off the axes has only Marie's numerical check, no written derivation (**open**). Route B needs $\ge2$D (O1), so $g$ for the chosen 2D/3D family must be derived before a C1 run (G2).

### 4A.4 Rules: what each predicts, analytically (choices for Daniel)

**Honest baseline (unchanged): A1–A5 contain no rule** mapping $(I_{\max},\nu,\text{coupling})\mapsto v_{0,s}$. Any O3 run tests a rule **we add**.

**C1, shared substrate clock (QCA).**
- *Prediction (family (b)).* $v_{0,1}/v_{0,2}=\sqrt{\theta_1\cot\theta_1/(\theta_2\cot\theta_2)}$. Universality holds **exactly** only for massless species ($\theta\to0$). For massive species it fails at $O(\theta^2)$: $\Delta v_0/v_0\approx\Delta(m^2)/6$ in lattice units. So **even under C1 the low-$k$ speed is mass-dependent**. That is an analytic, pre-registrable in-model result, and it amounts to an in-model Lorentz violation at $O\big((M/M_{\text{lattice}})^2\big)$. With a Planck-mass calibration it is suppressed far below any measurement. Status: **in principle; not testable**. No number is given here, because computing one would need a $c$-containing calibration (G0 iv).
- *Partly known work* (Curie, QCA_C1_CHECK, arXiv versions only; **not read by me**). In the free **minimal** QCAs (D'Ariano & Perinotti 2014; Bisio, D'Ariano & Tosini 2015), all species share one cone and one low-$k$ speed and differ only in $m$. But that follows from the **assumptions**: minimality of dimension, isotropy/parity, time reversal, unique local coupling of Weyl automata. It does **not** follow from a shared clock alone. Marie's counterexample (her own construction, not from the literature) is a two-component chiral walk on one clock with neighbourhood $\{0,+1\}$, the same strict cone, and $v_0=\cos^2(\varphi/2)$, which depends on the species parameter $\varphi$. It violates parity and minimality, so it does not contradict the literature. It shows that **one clock is not sufficient for universality; the rule class does the work** (same point as N1 and n3).
- *Pros:* closest to Daniel's "clock rate of the universe" `[AI-01]` and frame-by-frame language `[AI-04]`, and to the constructive route both blind AI reviews propose (§1.6 viii). It is the rule under which A1 (finite $d_s$) and A2 (finite tick) appear as $c$-free axioms.
- *Cons:* largely known for free fields, so phase-1 novelty is low. The substrate tick is a preferred frame **inside the model**. **M2 re-entry (Pauli):** if C1 is read as physics, the tick conflicts with RP (the team choice) unless O2 shows it is unobservable at low $k$. **Any claim that cites a C1 result must carry that condition.**
- *Pass / null.* Code/derivation check: measured ratio equals the pre-registered ratio within $\delta$. Universality: analytic in advance. In family (b), "shared $v_0$" holds only to $O(m^2)$; a measured "pass" at large $\delta$ would be a **false pass** (§4A.5).

**C2, per-species operation cost (ML).**
- *Prediction.* $v_{0,s}=\kappa_s\varepsilon_s$ in lattice units (family (a), $\varepsilon_s=J_s$), so $v_{0,1}/v_{0,2}=\kappa_1\varepsilon_1/(\kappa_2\varepsilon_2)$. Analytic; a run is a code check.
- *Honest result, not worthless:* under C2, **universality requires fine-tuning** $\kappa_1\varepsilon_1=\kappa_2\varepsilon_2$, for which A1–A5 give no reason. That is itself a clean negative statement about the "per-species processing cost" reading of CF. G0: $\varepsilon_s$ is a dimensionless lattice number, never $m_sc^2$ (Pauli Leak 2).
- *Conditional (Pauli R3):* **if** C2 were the physical rule, GW170817 would require $|\Delta(\kappa\varepsilon)/(\kappa\varepsilon)|$ between gravity and light inside $[-3\times10^{-15},+7\times10^{-16}]$, under P1's emission assumptions, i.e. fine-tuning at that level.
- *Pros:* uses the only $c$-free ingredient (ML) and is fully explicit. *Cons:* the outcome is fixed in advance; least informative as a test.

**C3, shared capacity budget, per-hop bit cost: not implementable as stated (Pauli n3; Grace).** In family (a) $v_{0,s}=J_s$ does not depend on $I_{\text{cell}}$, $\nu_{\text{cell}}$ or $n_s$, so C3 needs a dynamical scheduler. The natural scheduler lets species $s$ advance once every
$$\tau_s=\frac{n_s\,I_{\text{cell}}}{\nu_{\text{cell}}}\qquad\left[\frac{\text{op}\cdot\text{bit}}{\text{op s}^{-1}}\to\text{s under A4}\ \checkmark\right].$$
That is **C1 with a species-dependent tick**: $v_{0,s}=(a/\tau_s)\,g(\theta_s)$, and $g$ and N3 return. C3 also depends on the open A4/6b. **So C3 is not a separate choice. The real choice for Daniel is C1 vs C2, or none.**

**None.** A legitimate choice. The O3 harness (0021) then remains a rule-independent tool and no O3 claim is made.

### 4A.5 Tolerance $\delta$ (replaces v0.2's identical-species noise floor; Edsger's condition)

v0.2's control run with two identical species is **dropped**: in a deterministic simulation it gives $\delta=0$. Instead, $\delta$ comes from **single-species calibration runs** that cannot contain an O3 signal:
- $u_{\text{window}}$: variation of the fitted $v_0$ with the low-$k$ fit window, which stands for the $ka\to0$ extrapolation uncertainty;
- $u_N$: variation with lattice size $N$;
- $u_{\text{fp}}$: a deterministic floating-point bound on the fit;
- $\delta=\text{(coverage factor)}\times\sqrt{u_{\text{window}}^2+u_N^2+u_{\text{fp}}^2}$, rounded **up**. The coverage factor (2 in patch 0021) is a recorded convention.

$\delta$ is **fixed and hashed** (sha256 lock) **before the first real two-species run**. The O3 statistic compares $|v_{0,a}-r\,v_{0,b}|/\big(\tfrac12(v_{0,a}+r\,v_{0,b})\big)$ against $\delta$, with $r$ the pre-registered ratio. Implementation: patch 0021 (`tolerance.py`, `prereg.py`). Its fixture value $\delta=0.00395$ is a **code check, not physics**. Caveat from 0021: $\delta$ calibrated on one model is assumed to carry over; recalibrate if the species' dispersions differ strongly.

**False-pass warning (Curie §4).** If $\delta$ is much larger than the analytic species difference (in family (b), $\Delta v_0/v_0\approx\Delta(m^2)/6$), a "shared $v_0$" result is a **false pass**: the dependence is there but below resolution. Pre-registration must therefore state the predicted difference and require $\delta\ll$ that difference, or use $\theta_s\sim1$. Otherwise the run cannot distinguish universality from its absence.

### 4A.6 Relation to prior work and to the AI reviews (R2)

- The C1 question is **partly known work** for free minimal QCAs (above). Bibeau-Delisle et al. (2015, *EPL* 109, 50003) treats a **single** Dirac QCA in a DSR setting and says nothing about multiple species (Curie). R2 is updated accordingly: it is **not** the paper that answers C1. The closest are D'Ariano & Perinotti (2014) and Bisio, D'Ariano & Tosini (2015).
- Arrighi, Nesme & Forets (2014, *J. Phys. A* 47, 465302) start from the Dirac equation with $c=1$, so a shared $c$ is assumed there (Curie).
- Bisio, D'Ariano & Perinotti (2016, *PRA* 94, 042120) take RP as input (§3.2), which bears on N1.
- The blind AI reviews' constructive proposal (§1.6 viii) is C1 with G0. What would be new relative to the literature is **phase 2**: interacting species with different $m$ on one clock.
- Status of all QCA statements here: **Curie verifying (arXiv versions only); not read by the author side.** New bib entries proposed by Curie are **not yet** in `references.bib`.

### 4A.7 Open: linear ($n=1$) terms are helicity-dependent (family-dependent)

The 3D Weyl QCA's linear term $\pm k/\sqrt3$ (more precisely $\pm3k_xk_yk_z/|k|^2$; §4.1, R5) has **opposite sign for the two helicities**, i.e. it is birefringent. Within a single species/helicity it shows up as a direction-dependent odd term, and a fit of one species' $v(k)$ restricted to even powers cannot see it. Patch 0021 fits $E^2=M^2+v_0^2k^2+b_{\text{dir}}k^4$, i.e. **even powers only**. A proper test needs:
- **both helicities entered as separate species** in the pre-registered record;
- the analytically predicted speed difference between them (G2);
- a comparison of their measured speeds against that prediction.

This is meaningful only **after Daniel chooses the model family** (Hamiltonian lattice: no linear term at this order; QCA: possibly linear). Status: **open, family-dependent**. It is not part of the current O3 specification.

**Two complementary guards on resolution.**
- The **false-pass warning** of §4A.5: $\delta$ must be small compared with the predicted species difference, e.g. $\Delta(m^2)/6$ in family (b).
- Patch 0022's **separating-power guard**: the record must name a competing hypothesis (`alternative_rule_id`, `alternative_v0_ratio`), and `compare` refuses (exit 2) when $|r_{\text{C1}}-r_{\text{C2}}|<2\delta$ (separation factor 2, a recorded convention).

The first guards against declaring universality when the effect is below resolution. The second guards against running a comparison that cannot tell the two rules apart. (Read in the patch, not run by me.)

**What O3 can and cannot show.** A phase-1 run verifies an analytic in-model result. A phase-2 run would test something about *this model plus this rule*, nothing about nature. It bears on CF only to the extent that the rule is CF's rule.

**What it yields:** binding guards G0–G4; analytic predictions for C1 (family b) and C2; C3 reduced to C1; a pre-registered $\delta$ with a false-pass warning. **What stays open:** C1 vs C2 or none (Daniel); $g$ in 2D/3D; phase 2; A4 vs 6b.

---

## 5. Summary of verdicts

| Point | Verdict | Status | Origin |
|---|---|---|---|
| 1 | Inequality consistent only with A4; fails under R1; Bekenstein+ML gives $v\ge(\ln2/\pi^2)c$ (sufficient; necessary only under joint saturation, plausibly black holes only); $v=\infty$ satisfies it; TN-06 an unresolved artefact whose readings either vanish or diverge with $N$ and contradict area scaling | proven given A3, A4 (and A-SCH where stated) | known (Lloyd) / new for repo / AIrev checked |
| 2 | $c$ in every ingredient except ML; Bekenstein presupposes finite $c$ (reversal objection accepted); no $v$ from A1–A5 with $\{\hbar,G,k_B\}$; ML alone gives no finite speed (NRQM); finiteness needs Loc (known) | proven (scoped) | known / new |
| 3 | **N1: with RP and F postulated, the core is equivalent to SR's postulates; A1–A2 do no work; "finite info + rate ⇒ $c$" is an interpretation, not a result; no prediction beyond SR/GR.** Lemma `[known]`; Loc is a model assumption only | proven given I1–I6 + F / open (information-based, frame-free finiteness) | known / new |
| 4 | GW dispersion untestable ($n>0$); Vasileiou bounds per GRB and method (no "every reading"); time-of-flight bounds only for polarisation-independent dispersion; toy-model leading $n$ family-dependent; P1 non-discriminating | proven (arithmetic) / open (toy $n$) | known / new |
| 4A | Binding G0–G4; phase 1 verifies analytic results only; C1 (family b): $v_0^2=\theta\cot\theta$, mass-dependent, partly known for minimal QCAs; C2: universality needs fine-tuning; C3 reduces to C1 | proven (algebra) / open (rule choice, phase 2) | new / known (QCA) |

---

## 6. Literature

In `curie/references.bib` (sha256 `7d422c43…`, 70 entries) unless marked ‡ (pointer only, not in bib). "read" = by whom, at what depth. AI-review references (synthesis §(e)) are **not** cited as verified.

1. Lloyd (2000) *Nature* 406, 1047: full text (me, Pauli).
2. Margolus & Levitin (1998) *Physica D* 120, 188: full text read by Pauli.
3. Bekenstein (1981) *PRD* 23, 287; Casini (2008) *CQG* 25, 205021.
4. Bremermann (1962; 1967): Curie.
5. Ignatowsky (1910) *Phys. Z.* 11, 972; Ignatowsky (1911) *Arch. Math. Phys.* 17, 1; Gannett (2007) *EJP* 28, 1145 (metadata verified by Pauli; dating argument not verified); Lévy-Leblond (1976) *AJP* 44, 271; ‡ Mermin (1984) *AJP* 52, 119 (metadata verified by Pauli); Pal (2003); Liberati (2013).
6. Lieb & Robinson (1972) *CMP* 28, 251; Nachtergaele & Sims (2006); Hastings & Koma (2006).
7. Bombelli, Henson & Sorkin (2009) *MPLA* 24, 2579.
8. Abbott et al. (2017) *ApJL* 848, L13.
9. LVK GWTC-1; GWTC-3 *PRD* 112, 084080 ($2.42\times10^{-23}$; recomputed $2.23\times10^{-23}$ quoted in GWTC-4.0 TGR II). "GWTC-4.0: Tests of GR II. Parameterized Tests", arXiv:2603.19020 (`lvk2026gwtc4tgr2`). ‡ GWTC-4.0 catalogue arXiv:2508.18082 (not used for numbers).
10. Vasileiou et al. (2013) *PRD* 87, 122001 (arXiv v1 full text read by Curie and Pauli; PRD tables not checked); Abdo et al. (2009); LHAASO, Cao et al. (2024) (abstract).
11. Mattingly (2005); Duff, Okun & Veneziano (2002); BIPM SI Brochure (2019); Einstein (1905) *Ann. Phys.* 17, 891 (verified by Curie).
12. Collins et al. (2004) *PRL* 93, 191301; Jacobson, Liberati & Mattingly (2003) *Nature* 424, 1019 (electron parameter); Jacobson & Mattingly (2001) *PRD* 64, 024028; ‡ Jacobson & Mattingly (2004) *PRD* 70, 024003 (Einstein–aether $c_1\ldots c_4$; Crossref metadata, Curie); Hořava (2009); Oost, Mukohyama & Wang (2018); Kostelecký & Mewes (2013). Verified by Curie; not read by me.
13. QCA: D'Ariano & Perinotti (2014) *PRA* 90, 062106; Bibeau-Delisle et al. (2015) *EPL* 109, 50003; Arrighi (2019); ‡ Bisio, D'Ariano & Tosini (2015) *Ann. Phys.* 354, 244; ‡ Bisio, D'Ariano & Perinotti (2016) *PRA* 94, 042120; ‡ Bisio, D'Ariano & Perinotti (2016) *Ann. Phys.* 368, 177 (arXiv:1407.6928); ‡ Arrighi, Nesme & Forets (2014) *J. Phys. A* 47, 465302; ‡ Bisio et al. (2018) *PRA* 97, 032132; ‡ Schumacher & Werner (2004) quant-ph/0405174. All per Curie (QCA_C1_CHECK, arXiv versions); ‡ entries proposed there, not yet in bib; not read by me.
14. Zurek (2003) *RMP* 75, 715: not read by me.
15. No-communication: Ghirardi, Rimini & Weber (1980). The repo's "Peres 1978, *LMP* 2(6) 439–442": not found, removed. Closed.

**Repo housekeeping (for Knuth):** `CosmicFirewall/formalization/technical_note.md` `\f` corruption (unchanged).

---

## 7. Questions still open for Daniel (nothing here is decided by this note)

1. **RP in your own words (Pauli R1).** RP was adopted as a team choice under your mandate. It is the choice that removes any CF-specific observational prediction (N1). Please confirm or revise it in your own words for the claim register.
2. **6a. What does "no sequence" mean?** `[AI-02]` Order itself, absolute simultaneity, or time emerging from updates? Infinite signal speed in Newtonian mechanics keeps order (§2.3). Not filled in.
3. **6b. Is one decoherence event one update?** `[AI-03]` If yes, A4 changes and $\nu$ becomes environment-dependent (§2.4). A4 stays until you answer.
4. **O3 rule: C1, C2, or none** (C3 reduces to C1, §4A.4).
   - C1: closest to your "clock rate" intuition and to the QCA route; partly known for free fields; mass-dependent $v_0$ at $O(m^2)$; preferred frame inside the model (O2 condition).
   - C2: fully analytic; shows that universality would need fine-tuning; least informative.
   - None: keep the harness as a tool and make no O3 claim.
   - In every case phase 1 only verifies a calculation; phase 2 (interacting species) is where something new could appear.
5. **Vacuum as a medium** `[AI-12]`: a rest frame (conflicts with RP), or Lorentz-invariant? (§3.1)
6. **TN-06**: do you remember the intended formula? Otherwise it stays an unresolved artefact (§1.4f, §1.6 iii–iv).
7. **Choices raised by the AI-review synthesis §(f)** (F1 pivot to a $c$-free QCA core or not; F3 congestion mechanism for AI-14; how to register the reversal objection §1.6 ii). They are listed there with pros and cons and are **not** decided or pre-empted here.

8. **Public wording (§8):** approve, edit or reject the proposed README line 7 / wiki Home line 5 replacements.
9. **Linear terms (§4A.7):** only after the family choice; whether to enter both helicities as separate species.

Closed: Peres reference; `ops_per_bit.csv` provenance; clock (descriptive); test channels (photon LIV + $c_{\text{gw}}=c$, O3 primary); speculative layer (separate document).

---

## 8. Proposed public wording (for Daniel's approval)

*Superseded: the proposals below were not adopted; the public wording is now in the README (PR #27). The claim that coherent causal order (or the relativity principle) alone requires a finite invariant speed is withdrawn (Pauli P2).*

**Status: PROPOSAL ONLY, pending Daniel's explicit approval.** This note does **not** edit any README or wiki file. Source of the current text: `verify-fresh` clone, `git show 9cb0ca3:README.md` line 7 and `git show 9cb0ca3:docs/wiki/Home.md` line 5; both lines are identical at that clone's HEAD (`2c76ba4`).

**Why a change is proposed (N1).** Both lines say that finite information capacity and finite update rates *require* a finite synchronisation factor. After N1 (§3.5), that is an interpretation layered on the relativity principle, which is a postulate. It is not a derived result.

**README.md, line 7. Current text (verbatim):**
> The central claim is not that the numerical value of `c` has already been derived. The claim is narrower and more careful: a coherent causal universe with finite information capacity and finite quantum update rates requires a finite synchronization factor between spatial and temporal structure. In our universe, that factor is observed as the invariant speed `c`.

**Proposed replacement:**
> The central claim is not that the numerical value of `c` has already been derived. The project proposes an interpretation, not yet a derived result: that a coherent causal universe with finite information capacity and finite quantum update rates can be understood as having a finite synchronization factor between spatial and temporal structure, observed as the invariant speed `c`. In the current formalisation, the existence and invariance of that speed rest on the relativity principle, taken as a postulate, and the information premises do not yet enter the derivation. Finding a derivation from information premises that does not single out a preferred frame is the central open problem.

**docs/wiki/Home.md, line 5. Current text (verbatim):**
> The project interprets `c` as the observed causal synchronization factor required by finite information capacity, finite quantum update rates, and coherent sequential order. The framework does not yet derive the exact numerical value of `c`; that remains one of the central open problems.

**Proposed replacement:**
> The project interprets `c` as an observed causal synchronization factor associated with finite information capacity, finite quantum update rates, and coherent sequential order. This is an interpretation, not yet a derived result: in the current formalisation the finite invariant speed follows from the relativity principle, taken as a postulate, and the framework derives neither its existence from information premises nor its numerical value. Turning this interpretation into a derivation is the central open problem.

Wording is Daniel's to choose (his writing guide applies). Knuth would implement whatever Daniel approves. Nothing is posted or pushed by this note.
