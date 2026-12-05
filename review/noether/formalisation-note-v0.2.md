# CosmicFirewall: formalisation note v0.2

**Author side:** Emmy Noether (theoretical physics, SAIS One team), for Daniel Demure (co-author, decides)
**Date:** 2026-12-05 (Europe/Amsterdam)
**Supersedes:** `noether/formalisation-note-v0.1.md` (sha256 `3e8f0002…a3a6`). Change log: `noether/CHANGES-v0.1-to-v0.2.md`. Point-by-point reply to the review: `noether/response-to-pauli-v0.1.md`.
**Inputs used (all local, read in full unless stated):**
- Pauli, `pauli/review-noether-formalisation-v0.1.md` (sha256 `4e77ecae…`), majors M1–M5, minors m1–m10, remarks r1–r8.
- Curie, `curie/NOETHER_LIT_CHECK.md` (sha256 `4fbbeaa7…`), `curie/CITATION_AUDIT.md`, `curie/CLAIMS.csv` (sha256 `890ff461…0672c`, incl. AI-01…AI-15), `curie/references.bib`.
- Daniel's intuition extract, `daniel-intuition/author-intuition-sources-v0.1.md` (sha256 `dcdf081b…`). Verbatim quotes; treated as **author's intuition**, never as derivation.
- Hopper, `verify-fresh/docs/route-b-design.md` and patch `patches-followup/0019-…` (O1, O2, O3).
- Dijkstra, `dijkstra/RECOMPUTE-LIST.md` (TN-06, TN-07).
- Daniel's decisions of 2026-12-05 21:43 (Europe/Amsterdam), relayed by Mario (summary, not verbatim).
**Repo snapshot:** `DanielDemure/CosmicFirewall` at `9cb0ca3` (read-only). **Status:** local working draft. Not posted, not pushed.

### Labels used

- **Origin:** `[known]` = established in the literature (source given) · `[new]` = new in this note or in the repo · `[spec]` = speculative · `[AI]` = author's intuition (Daniel), with its register ID.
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

### 0.3 Postulates added in v0.2 (stated, not derived)

- **RP (relativity principle).** The laws of physics take the same form in all inertial frames; there is no observable preferred frame. **[team choice, author's mandate]** (Daniel, decision 1: "pick what holds"). Justification in §3.3. It is a **postulate**, not a result of A1–A5.
- **Loc (locality).** In a model with an embedding space, every update depends only on a finite, fixed neighbourhood. This was hidden inside "homogeneity" in v0.1 §2.3 (Pauli M3). It is now explicit and used only in §2.3 and §4A.
- **U (universality).** All fields share one invariant speed. **Postulate**, not derived (Pauli m7). Its observational test (P1) is identical to SR/GR. Its model-internal test is O3 (§4A).

The clock is **descriptive**, not a real universal tick (Daniel, decision 1). "Frame-by-frame" language `[AI-04]` is read as a description of ordering, with no observable preferred foliation.

### 0.4 What this section yields / what stays open

Yields: one notation, A1–A5 unchanged, three explicit postulates (RP, Loc, U), and the scope boundary. Open: the physical content of A4 (6b).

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
**Status (corrected per Pauli m1):** **proven given A3, A4 and joint saturation** ($I=I_{\max}$ and $\nu=\nu_{\text{ML}}$ together). Logically it is a **sufficient** condition: any $v \ge (\ln2/\pi^2)c$ satisfies the inequality at full capacity. It is **necessary** only if joint saturation is attainable, which Lloyd defers to quantum gravity (Lloyd 2000, §3.1). Whichever way, it is a lower bound, never an upper bound.

**ML regime (Pauli r1).** $2E/(\pi\hbar)$ is the one-step (or two-state oscillation) ML rate, appropriate for "every bit flipped once, in parallel" (R1). For a long serial sequence of orthogonal states ML give half that rate, $E/(\pi\hbar)$, and the constant becomes $\ln2/(2\pi^2) \approx 0.0351$. Direction unchanged. This note uses the one-step rate unless stated.

**(c) Black-hole case.** In Lloyd's diameter convention the Bekenstein bound gives $t_{\text{com}}/t_{\text{flip}} \ge 2\ln2/\pi^2 \approx 0.140$. A black hole saturates Bekenstein; for it Lloyd gives $t_{\text{com}}/t_{\text{flip}}=\ln2/\pi$ with $t_{\text{com}} = \pi R_S/c$, i.e. **half** the horizon circumference ("from one side of the hole to the other by going around the horizon"). Two separate Lloyd passages (quote splice of v0.1 removed, Pauli m3):
> "computation at the horizon of a black hole is highly serial" (Lloyd 2000, §3, body text, p. 14 of arXiv v3).
> "the time it takes to flip a bit and the time it takes a signal to communicate around the horizon of the hole are the same" (Lloyd 2000, Figure 2 caption).

Status: **plausible (semiclassical estimate)**, not "proven" (Pauli m1). I no longer cite Lloyd's loose phrase "remain greater than one" (Pauli r4).

**(d) Infinite $v$ satisfies the inequality.** $v\to\infty \Rightarrow T_{\text{cross}}\to0$. **proven.** The inequality cannot encode framework §3's claim that $v=\infty$ produces an "Ontological Singularity". It caps processing *given* a finite $v$ (a "throttle on processing"). It does not say why $v$ is finite.

**(e) Only $c$ survives.** $E$ and $\hbar$ cancel; the only speed left is the $c$ inside Bekenstein. ⚠ **CIRCULAR** (C-26). Daniel's step "Equating the spatial capacity bound (Bekenstein) with the temporal transition limit (Margolus-Levitin) necessitates a synchronization factor ... c emerges mathematically as this rate" `[AI-06]` is exactly this step: it is ⚠ **CIRCULAR** and yields only the lower bound above (C-27/C-28).

**(f) Packing remark, TN-06** (`technical_note.md:30`). The repo has **no formula** here, only "spacing ∼ R/N^{1/3} … yields v_max scaling with c up to prefactors". No historical formula was found (Mario's search). TN-06 is therefore an **unresolved historical artefact**. The form
$$\frac{v}{c} = \frac{\ln 2}{\pi^2\,N^{1/3}}$$
(spacing $L/N^{1/3}$ [m] times per-bit rate $c\ln2/(\pi^2L)$ [s$^{-1}$] gives m s$^{-1}$ ✓) is **our reconstruction** (Dijkstra TN-06 "natural reading"; C-28), not the repo's statement. A ChatGPT reconstruction with the same form is **not** independent confirmation and is not cited as such. As reconstructed: it is the §1.4 lower bound per cell, it goes to 0 as $N$ grows ($\approx 2.3\times10^{-11}c$ at the TN-07 toy point, Dijkstra), $v = c$ and $v=\infty$ also satisfy it, and $c$ enters via Bekenstein. ⚠ **CIRCULAR**, **not a prediction**.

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

> **Lemma (proven, given I1–I6).** If (I1)–(I6) hold and the laws contain a finite maximal signal speed $v_*$ that is fixed by the laws themselves (not by a state such as a medium's rest frame), then $v_*$ is the same in all inertial frames, $K = v_*^{-2} > 0$, and $v_*$ is the invariant speed.
>
> Proof sketch: by RP the law, and with it $v_*$, is identical in every frame. A speed equal in all frames is invariant under the transformation group. For $K=0$ the velocity addition $w' = w - u$ admits no finite invariant speed. Hence $K\neq0$; with (I6), $K>0$; and for $K>0$ the invariant speed is $K^{-1/2}$, so $K^{-1/2}=v_*$. ∎

**RP is now an explicit postulate, not derived.** With RP postulated, the only thing CF could contribute to Lorentz invariance is a **law-level** (not medium-level) reason for a finite maximal speed. ⚠ **Circularity check on myself:** if that finiteness is itself just postulated, CF adds no derivation; it is then an **interpretation** of $K>0$. I state that plainly in §3.3.

**Tension with the author's intuition** `[AI-12]`: "Without the vacuum of space to act as the processing medium, the throttling protocol of c would indeed disappear." If the vacuum is a *medium with a rest frame*, its finite speed is the sound-in-a-medium case: $K=0$ with a preferred frame, contradicting RP. If the vacuum is a Lorentz-invariant state (no rest frame), AI-12 is consistent with RP. Question for Daniel (§7, item 4).

### 3.2 What discrete or information models give `[known]`

- **Lieb–Robinson** (Lieb & Robinson 1972; Nachtergaele & Sims 2006; Hastings & Koma 2006): finite group velocity $v_{\text{LR}}$ for local lattice systems. Model-dependent, generally anisotropic, **frame-dependent** (the lattice is a preferred frame), not invariant. Finiteness, not invariance.
- **Causal sets:** Poisson sprinkling keeps Lorentz invariance, with no "modified dispersion relations" from discreteness (Bombelli, Henson & Sorkin 2009, abstract), but it presupposes Minkowski space. ⚠ As a derivation of $c$: **CIRCULAR**. As a consistency example ("finite information per volume need not break LI"): relevant. The same paper's finite-valency obstruction bears against any bounded-fan-in mechanism (§2.3).
- **QCA approaches** (D'Ariano & Perinotti 2014, *PRA* 90, 062106; Bibeau-Delisle et al. 2015, *EPL* 109, 50003; Arrighi 2019 overview; in `references.bib`, verified by Curie; **I have not read them**) are the closest existing programme to "information processing → relativistic wave equations". Their relation to CF is **open** and should be checked before CF claims novelty.

### 3.3 Team choice: relativity principle, descriptive clock, no observable preferred frame

**[team choice, author's mandate].** Daniel had no preference on RP ("pick what holds") and chose a **descriptive** clock. I adopt **RP with no observable preferred frame**. Reasons, each with its status:

1. **Daniel's descriptive clock points the same way** (decision 1). A descriptive clock carries no observable foliation, which is what RP requires.
2. **A real universal tick is under pressure from several independent directions** (option (a) of v0.1 §3.3):
   - *Linear photon LIV.* **If** the leading term is linear and $O(1)$ ($|\xi_1|\sim1$), it is excluded. Vasileiou et al. (2013, *PRD* 87, 122001; full text read by Curie): $|\xi_1| \lesssim 0.13$ in the least conservative reading (subluminal, GRB 090510, PairView, 95% one-sided, no source-intrinsic dispersion; Tab. IV), and $|\xi_1| \lesssim 0.56$ (subluminal) / $\lesssim 0.31$ (superluminal) in the conservative Tab. V (95%, averaged over three methods, **with** source-intrinsic effects). **Caveat I must state:** Curie notes that the single-method superluminal Tab. IV values (PairView 0.56 $E_{\text{Pl}}$, SMM 0.57 $E_{\text{Pl}}$) correspond to $|\xi_1| \lesssim 1.8$, which does **not** exclude $|\xi_1|=1$. So "$\xi_1 = 1$ excluded in every reading" holds for both subluminal tables and for the conservative Tab. V in both signs, **not** for every single-method superluminal entry. LHAASO (Cao et al. 2024, *PRL* 133, 071501, abstract only): $E_{\text{QG},1} > 10\,E_{\text{Pl}}$, i.e. $|\xi_1|\lesssim0.1$; sign and prefactor convention **not checked** in the full text.
   - *But (Pauli M4):* a parity-symmetric lattice generically gives **quadratic** ($n=2$) leading corrections, not linear (§4.1). So the linear-LIV argument alone does **not** exclude a real tick. It excludes only a real tick with a parity- or CPT-odd structure.
   - *Generic fine-tuning (Pauli M5, the main obstacle):* "combining known elementary particle interactions with a Planck-scale preferred frame gives rise to Lorentz violation at the percent level, some 20 orders of magnitude higher than earlier estimates, unless the bare parameters of the theory are unnaturally strongly fine-tuned" (Collins, Perez, Sudarsky, Urrutia & Vucetich 2004, *PRL* 93, 191301, arXiv:gr-qc/0403053; abstract read by Pauli; **not in references.bib, not read by me**). This hits a real tick regardless of $n$.
   - *Dynamical preferred-frame gravity is confronted with data:* Einstein–aether (Jacobson & Mattingly 2001, *PRD* 64, 024028) after GW170817: $|c_{13}| \le 10^{-15}$ (Oost, Mukohyama & Wang 2018, *PRD* 97, 124023; abstract read by Pauli). Hořava–Lifshitz gravity (Hořava 2009, *PRD* 79, 084008) has an emergent "effective speed of light" and a known LIV problem (Liberati 2013). These are the closest existing analogues of "universal update clock + emergent invariant speed". **Not in references.bib**; abstracts read by Pauli only.
   - Status of reason 2: **plausible** (strong), not a proof that a real tick is impossible. A real tick would need a symmetry that protects low-energy Lorentz invariance; CF has none.
3. **Internal consistency.** RP plus a real tick is contradictory (v0.1 §3.1 self-check, Pauli M2). One of the two had to go. Daniel's choice of a descriptive clock removed the tick.

**The price, stated honestly.** Via Ignatowski the model can supply **at most $K>0$**: the existence of a finite invariant speed. It does **not** supply the numerical value of $c$; that is a unit convention (§2.2iii) and, physically, an experimental input (Ignatowski). Under RP, CF's physics core makes **no observational prediction that differs from SR/GR**. Its testable content moves to (i) universality U (same test as GR, P1) and (ii) model-internal simulation tests (O1–O3, §4A). This matches Daniel's own "why c is exactly c is a hypothesis, not a theory" `[AI-15]`, and his concession `[AI-09]`. **proven** (as a consequence of the Lemma and §2.2), given the team choice.

What the choice answers: Pauli **M2** (the preferred-frame mechanism is dropped from the core; the lattice survives only as a simulation model, §4A) and **M5** (option (a) is not pursued, and the reasons against it now include fine-tuning, EFT/threshold channels and Einstein–aether/Hořava). If Daniel later wants option (a), M5 becomes CF's real burden: a protection mechanism for low-energy Lorentz invariance.

### 3.4 The "brake" intuition `[AI-14]`

Daniel: c is also a "brake on reality", which is why time slows near c. **Status: interpretation, not an extra mechanism.** In SR, time dilation $\Delta t = \gamma\,\Delta\tau$ follows from the Lorentz transformation of §3.1 with $K = c^{-2}$ (Einstein 1905). With RP and $K>0$ given, dilation is already fixed. Calling it a "brake" adds words, not physics. ⚠ Using it to *derive* dilation would be **CIRCULAR** (it presupposes the transformation). A related but still SR-based remark: Margolus & Levitin (§3) note that a moving system shows extra orthogonal states and write the bound in terms of $Et - px$, i.e. $p_\mu x^\mu$ (Pauli r2; I have not read that section myself). Read in the rest frame, that combination gives the proper-time rate, consistent with SR. It is a consistency remark, not a mechanism. AI-14 becomes a claim only if v0.2+ turns it into a deviating, testable mechanism, and there is none.

### 3.5 What the repo still lacks (point 3 verdict)

1. RP: **now adopted as a postulate** [team choice]. Closed for the core.
2. A law-level, frame-free finiteness argument: **open**. Fan-in withdrawn (§2.3).
3. Universality U: **postulate**; model test O3 (§4A); observational test P1 (non-discriminating).
4. Mechanism avoiding a preferred frame: not needed under RP for the core; the lattice is a toy model only.
5. "Exactly $c$" numerically: **not a meaningful target**. **proven** (dimensional).

**What it yields:** a consistent core: RP + finiteness ⇒ $K>0$, with the price stated. **What stays open:** why finiteness at law level (item 2), 6a, and the vacuum-as-medium question.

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
(Pauli's standard computation; I re-derived it: expand $\sin^2 x \simeq x^2 - x^4/3$ on both sides. Units: $[\omega\tau]=[k\ell]=1$ ✓.) The leading correction is **even in $k$, i.e. $n=2$**; in 1D it cancels at $\ell = v\tau$. A linear term needs a parity- or CPT-odd structure; in EFT such photon terms are helicity-dependent (birefringent) and constrained by polarisation data (Kostelecký & Mewes 2013, *PRL* 110, 201601, abstract read by Pauli, no numbers checked; not in references.bib). **proven** for this discretisation; **plausible** as "generic for parity-symmetric lattices". The same holds for the lattice Dirac model of §4A ($n=2$, subluminal).

⚠ CF does **not** predict $\xi_n$ or $n$. Under RP (team choice) the core predicts $\xi_n = 0$.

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

Current GW bounds `[known]`: GW170817/GRB 170817A: $-3\times10^{-15} \le \Delta v/v_{\text{EM}} \le +7\times10^{-16}$ (Abbott et al. 2017, *ApJL* 848, L13; full text read by Curie). GWTC-3: no evidence for dispersion, $m_g \le 2.42\times10^{-23}$ eV/$c^2$ (LVK, *PRD* 112, 084080 (2025); journal verified by Curie, number **not checked in the text**). GWTC-4.0: $m_g \le 1.92\times10^{-23}$ eV/$c^2$, no dispersion (LVK, arXiv:2603.19020; abstract read by Pauli; not in references.bib).

### 4.3 Photon LIV: bounds in this note's convention

- $n=1$: see §3.3 reason 2. $|\xi_1| \lesssim 0.13$ (least conservative), $\lesssim 0.56$ sub / $\lesssim 0.31$ super (conservative Tab. V), $\lesssim 0.1$ (LHAASO abstract, convention unchecked). Arithmetic: $1/7.6=0.132$, $1/1.8=0.556$, $1/3.2=0.313$, $1/10 = 0.1$.
- $n=2$: $E_{\text{QG},2} > 1.3\times10^{11}$ GeV (Vasileiou), $> 6\times10^{-8}E_{\text{Pl}} \approx 7.3\times10^{11}$ GeV (LHAASO abstract). In this convention $|\xi_2| \lesssim (E_{\text{P}}/E_{\text{QG},2})^2 \approx 8.8\times10^{15}$ and $\approx 2.8\times10^{14}$ (my arithmetic): **unconstraining** for $|\xi_2|\sim1$.
- Non-time-of-flight channels (EFT, birefringence, threshold/synchrotron) constrain some coefficient classes far beyond the Planck scale, e.g. Jacobson, Liberati & Mattingly (2003) *Nature* 424, 1019 (Crab; abstract read by Pauli; not in references.bib); overviews in Mattingly (2005) *Living Rev. Rel.* 8, 5 and Liberati (2013). So "unconstrained near $E_{\text{P}}$" holds **only for photon time-of-flight at $n=2$** (Pauli M5 ii). I have checked no numbers from these channels.

### 4.4 Predictions and null criteria (column renamed, Pauli m7)

Under the team choice the core predicts **no preferred-frame effects**. A detected LIV signal would **not** confirm CF (CF predicts no $\xi_n$); it would **falsify the team choice** (RP with no observable frame).

| # | Statement | Status | Observable | Constraint on parameters (sourced) | What outcome falsifies what |
|---|---|---|---|---|---|
| P1 | U: $c_{\text{gw}} = c_{\text{em}}$, energy-independent | **postulate, consistency check**; same prediction as GR, not discriminating | GW–EM arrival delay | $-3\times10^{-15}\le\Delta v/v_{\text{EM}}\le+7\times10^{-16}$, assuming $D=26$ Mpc and emission offset 0–10 s; exotic emission scenarios ($-100$ s to $1000$ s) widen the range by about two orders of magnitude each side (Abbott et al. 2017 §4.1) | A significant, energy-independent $c_{\text{gw}}\neq c_{\text{em}}$ outside the range that holds under the stated emission assumptions falsifies U and the single-$K$ core |
| P2 | Linear photon LIV: core predicts $\xi_1 = 0$ | consistent with data | GRB photon delay vs energy | $|\xi_1|\lesssim0.13$ / $0.56$ sub / $0.31$ super (Vasileiou); $\lesssim0.1$ (LHAASO, abstract) | Robust detection of $\xi_1\neq0$ (source-intrinsic effects excluded) falsifies "no observable preferred frame" (the team choice), not CF's finiteness idea |
| P3 | Quadratic photon LIV: core predicts $\xi_2=0$ | consistent; bounds unconstraining at $|\xi_2|\sim1$ | GRB / TeV delays | $E_{\text{QG},2}>1.3\times10^{11}$ GeV; $>7.3\times10^{11}$ GeV (LHAASO) | As P2, for $n=2$. A real symmetric-lattice tick (option (a)) would live here, out of time-of-flight reach |
| P4 | GW dispersion (framework §10.1; AI-10) | **not testable** at Planck suppression | GW phase vs frequency | $\Delta t\lesssim10^{-24}$ s at 1 kHz, 26 Mpc ($n=1$, $\xi=1$) | No feasible outcome; dropped as a primary channel |
| P5 | Decoherence bottleneck (#8; AI-03, AI-10 "Born-rule deviations") | **open**: no model, no number | decoherence statistics | none (at $\tau=t_{\text{P}}$, $1/t_{\text{P}}\approx1.85\times10^{43}$ s$^{-1}$, irrelevant to experiments) | Needs 6b and a model first |
| P6 | Option (a) only: low-energy LIV from radiative corrections | not pursued under RP | various | Collins et al. 2004 (percent level unless fine-tuned); Einstein–aether $|c_{13}|\le10^{-15}$ | Relevant only if Daniel reverts to a real tick |
| O3 | Universality inside a model (§4A) | **primary simulation test** (Daniel, decision 2) | shared $v_0$ across species | model-internal; tolerance pre-registered | See §4A: per candidate rule |

**Honest summary for #6/#7.** Observationally, the team-choice core reproduces SR/GR. It is falsifiable only through its postulates (U, RP: P1–P3), and those tests do not discriminate CF from SR/GR. The one place where CF can say something of its own is the **simulation**: whether a rule linking capacity and update rate to per-species speeds gives one shared speed (O3). That is a statement about a model, not about nature (Hopper, Route B design, epistemic-frame line).

**What it yields:** test channels as Daniel chose (photon LIV + $c_{\text{gw}}=c$; O3 primary in simulation), with sourced null criteria. **What stays open:** any CF-derived observational number (none exists), P5.

---

## 4A. Minimal O3 specification (for Grace, patch 0020)

**Purpose.** O3 asks: do two species on the **same substrate** share the same measured $v_0$ **without tuning**? (patch 0019). This section answers what a species is, which parameter is its coupling, and how $v_0$ per species follows from capacity and update rate. Status throughout: **design specification**, nothing run.

**Circularity guard (my caveat, in force for every rule below).** ⚠ Any rule in which $v_{0,s}$ is **identical by construction** (same hopping $J_s$, same mixing angle $\theta_s$, same per-hop cost, or any parameter set equal *because* it gives equal speeds) makes O3 **non-informative**: you put $c$ in to get $c$ out. O3 is informative only if all three hold:
- (G1) the species differ in at least one parameter that the chosen rule says $v_0$ depends on;
- (G2) the rule and its predicted $v_{0,1}/v_{0,2}$ are written down and fixed **before** the run (pre-registered);
- (G3) $v_0$ is measured from the **low-$k$ dispersion** (fit of $E^2$ vs $p^2$, extrapolated $ka\to0$), **not** from the front speed. The front is bounded by the Lieb–Robinson/QCA cone, which is shared by construction whenever the species share the neighbourhood, so front equality is built in (Route B §1).

### 4A.1 What a "species" is

A **species** $s$ is a distinct type of excitation on the same substrate:
- same graph (spacing $a$ [m], same neighbourhood/offset set, so Loc is shared), and, in a QCA, the same substrate tick if there is one;
- its own local degrees of freedom per site, of dimension $d_s$, i.e. $I_s = \log_2 d_s$ bits per site [bit];
- its own **local update rule**: a Hamiltonian term $H_s$ (continuous time) or a local unitary step $U_s$ (QCA).

Phase 1 (Route B §3): species are **free and non-interacting**. ⚠ Consequence I must flag: free species share only $a$ (and the tick). Nothing dynamical can make their $v_0$ converge. In phase 1, universality can therefore only come from the **rule**, never "emerge". Emergent universality would need interacting species (phase 2, out of scope, **open**).

### 4A.2 The per-species coupling: parameter and units

Reference model, continuous time: the naive lattice Dirac Hamiltonian per species (3D cubic; my elementary computation; standard lattice field theory, no source read for this note):
$$H_s(\mathbf k) = J_s\sum_{i=1}^{3}\alpha_i \sin(k_i a) + M_s\,\beta,\qquad E_s^2(\mathbf k) = J_s^2\sum_i \sin^2(k_i a) + M_s^2 .$$
- $J_s$ [J]: **hopping energy (the coupling)**; $M_s$ [J]: rest-energy parameter; $\alpha_i,\beta$: Dirac matrices (dimensionless).
- Low $k$: $\sin^2(k_ia)\simeq k_i^2a^2 - k_i^4a^4/3$, so with $p=\hbar k$:
$$E_s^2 \simeq M_s^2 + v_{0,s}^2 p^2\Big[1 - \tfrac{a^2}{3}\tfrac{\sum_i k_i^4}{k^2}\Big],\qquad v_{0,s} = \frac{J_s\,a}{\hbar}.$$
Units: $\text{J}\cdot\text{m}/(\text{J s}) = \text{m s}^{-1}$ ✓. **proven** (algebra). The correction is $n=2$, subluminal and anisotropic at $O((ka)^2)$, consistent with O1 and with §4.1. Doubler modes at $k_i = \pi/a$ are a known artefact of this discretisation and must be excluded from the fit (**plausible**, standard).
- QCA alternative: per-species step $U_s(\theta_s)$ with a dimensionless mixing angle $\theta_s$ [rad] and substrate tick $\tau$ [s]; $v_{0,s} = (a/\tau)\,g(\theta_s)$ with $g$ a dimensionless function fixed by the rule. Its form is **not derived here**.

In lattice units ($a=1$, $J_{\text{ref}}/\hbar = 1$ or $\tau=1$), no $c$ appears (Route B guard 1).

### 4A.3 How $v_0$ per species follows from $I_{\max}$ and $\nu$

**Honest answer: in the current model (A1–A5), there is no rule.** A1 and A2 bound how much a region stores and how fast it operates. A4 says what one op does to one bit. Nothing in A1–A5 says **how far** an excitation moves per op, or **how a species' coupling relates to** $\nu$ or $I_{\max}$. The map $(I_{\max}, \nu, \text{coupling}) \mapsto v_{0,s}$ is **OPEN**. Any O3 run therefore tests a **rule that we add**, not A1–A5.

One remark applies to all candidates. In the Hamiltonian model, $J_s/\hbar$ is a rate [s$^{-1}$]. The ML rate for energy $J_s$ is $\nu_{\text{ML}}(J_s) = 2J_s/(\pi\hbar)$, so
$$v_{0,s} = \frac{\pi}{2}\,a\,\nu_{\text{ML}}(J_s)\qquad[\text{m}\cdot\text{s}^{-1}\ \checkmark].$$
This holds **only if** $J_s$ is identified with the ML energy above the ground state per update, which is an extra assumption (A3-like) and **plausible**, not derived. ⚠ Per Route B guard 4, the per-cell rate and capacity are **inputs** in lattice units. They may **not** be computed from Bekenstein ($\nu_{\text{ML}}/I_{\max} = c\ln2/(\pi^2L)$ contains $c$; C-26), otherwise **CIRCULAR**.

Three candidate rules, **for Daniel to choose** (none is adopted):

**Candidate C1: shared substrate clock (QCA).** Every species is updated once per substrate tick $\tau = 1/\nu_{\text{sub}}$ with the same neighbourhood range $r$ (dimensionless count of spacings).
- Rule: cone speed $v_{\text{cone}} = r\,a\,\nu_{\text{sub}}$ (shared); $v_{0,s} = a\,\nu_{\text{sub}}\,g(\theta_s)$ with $g\le r$. Units: m · s$^{-1}$ ✓.
- Coupling: $\theta_s$ (dimensionless).
- Pros: closest to Daniel's "clock rate of the universe" `[AI-01]` and frame-by-frame language `[AI-04]`; $\nu$ enters directly.
- Cons: the substrate clock is a preferred frame inside the model (fine for a toy, but O2 must then show it is unobservable at low $k$). The cone is shared **by construction**, so front-level O3 is circular (G3). Whether $g(\theta_s)$ is the same for different $\theta_s$ is not known to me. If it is not, the clock alone does not give universality.
- **Pass:** species with different $\theta_s$ share $v_0$ within tolerance ⇒ in this QCA the substrate clock fixes the low-energy speed. That would be a non-trivial model result (**speculative** that it happens).
- **Null:** $v_0$ depends on $\theta_s$ ⇒ a shared clock does not imply universality; CF needs a further rule.
- **Non-informative:** comparing fronts only, or choosing $\theta_1=\theta_2$.

**Candidate C2: per-species operation cost (ML).** Each species has its own energy per elementary update $\varepsilon_s$ [J]; its local rate is $\nu_s = 2\varepsilon_s/(\pi\hbar)$ (ML, $c$-free); hopping $J_s = \varepsilon_s$.
- Rule: $v_{0,s} = \tfrac{\pi}{2}\kappa_s\,a\,\nu_s = \kappa_s a\varepsilon_s/\hbar$, with $\kappa_s$ a dimensionless geometry factor of the species' rule ($\kappa=1$ for §4A.2). Units ✓.
- Coupling: $\varepsilon_s$ [J].
- Pros: uses the only $c$-free ingredient (ML); fully explicit; ties "processing rate" to speed.
- Cons: in the free model the outcome is **known in advance**: $v_{0,1}/v_{0,2} = \kappa_1\varepsilon_1/(\kappa_2\varepsilon_2)$ (**proven** for §4A.2). Universality requires $\kappa_s\varepsilon_s$ to be equal, and A1–A5 give no reason for that. Setting it equal is identical hopping by hand. ⚠ **CIRCULAR**. As a physics rule, C2 predicts species-dependent speeds. With P1 it would require $|\Delta(\kappa\varepsilon)/(\kappa\varepsilon)|$ between gravity and light inside $[-3\times10^{-15}, +7\times10^{-16}]$ (GW170817, assumptions as in P1): fine-tuning.
- **Pass (of the rule):** measured ratio equals the pre-registered $\kappa_1\varepsilon_1/(\kappa_2\varepsilon_2)$. That only verifies the code (positive control).
- **Null (for universality):** a split, which is expected. For C2 this is a clean demonstration that per-species operation cost does **not** give one invariant speed.
- **Non-informative:** $\varepsilon_1 = \varepsilon_2$.

**Candidate C3: shared capacity budget, per-hop bit cost.** Each cell has capacity $I_{\text{cell}}$ [bit] and rate $\nu_{\text{cell}}$ [op s$^{-1}$] (A1, A2; inputs). Under A4, a uniform scheduler gives every bit the same rate $\nu_{\text{bit}} = \nu_{\text{cell}}/I_{\text{cell}}$ [s$^{-1}$ under A4]. Moving species $s$ by one spacing costs $n_s$ bit-updates [op; integer $\ge1$, $\le I_s$], fixed by its rule.
- Rule: $v_{0,s} = \kappa_s\,a\,\nu_{\text{bit}}/n_s = \kappa_s\,a\,\nu_{\text{cell}}/(I_{\text{cell}}\,n_s)$. Units: m · op s$^{-1}$ · bit$^{-1}$ · op$^{-1}$ → m s$^{-1}$ under A4 ✓.
- Coupling: the per-hop cost $n_s$ (and $\kappa_s$).
- Pros: the only candidate that actually uses **both** $I_{\max}$ and $\nu$, in the spirit of the repo's packing idea (TN-06). It makes a quantitative **in-model prediction**: $v_{0,1}/v_{0,2} = (\kappa_1/\kappa_2)(n_2/n_1)$.
- Cons: depends on A4, which is open (6b). Universality becomes a counting postulate ("all species have equal $\kappa_s/n_s$"), which is a new assumption, not a derivation. A scheduler that is not uniform per bit (e.g. per species) changes the rule. Like TN-06, if $\nu_{\text{cell}}/I_{\text{cell}}$ were taken from Bekenstein + ML, it would be ⚠ **CIRCULAR**.
- **Pass (of the rule):** measured ratio matches $(\kappa_1/\kappa_2)(n_2/n_1)$ for species with different $n_s$. That supports C3 *as a model rule*. Universality passes only for species with equal $\kappa_s/n_s$, which must be a consequence of something stated, not chosen.
- **Null:** the measured ratio deviates beyond tolerance ⇒ C3 is falsified in this model.
- **Non-informative:** $n_1=n_2$ and $\kappa_1=\kappa_2$ by choice.

**Tolerance (no number invented).** Two pre-registered quantities:
- $\delta_{\text{noise}}$ from a **control run with two identical species** (circular by construction, used **only** as a noise floor);
- the $ka\to0$ extrapolation uncertainty.

"Shared $v_0$" means $|v_{0,1}-v_{0,2}|/\bar v_0 \le \delta$, with $\delta$ set from these two **before** the physics runs. Daniel and Edsger fix the value (Route B §5). Report $v_{0,s}$, the leading $n$ and the sign of the dispersion correction per species (link to §4.1).

**What O3 can and cannot show.** A pass says something about *this model plus this rule*, nothing about nature (Route B design, epistemic-frame line). It bears on CF only to the extent that the rule is CF's rule. A1–A5 do not yet specify one.

**What it yields:** a buildable O3 with explicit pass/null per rule. **What stays open:** which rule (Daniel), A4 vs 6b (affects C3), $g(\theta)$ for C1, and phase-2 interacting species.

---

## 5. Summary of verdicts

| Point | Verdict | Status | Origin |
|---|---|---|---|
| 1 | Inequality consistent only with A4; fails under R1 (even for every finite $v$ at $I=1$ bit); with Bekenstein+ML gives $v\ge(\ln2/\pi^2)c$ (sufficient; necessary only under joint saturation); $v=\infty$ satisfies it; TN l.25 invalid; TN-06 an unresolved artefact, reconstruction circular | proven given A3, A4 (and saturation where stated) | known (Lloyd) / new for repo |
| 2 | $c$ in every ingredient except ML; no $v$ from A1–A5 with $\{\hbar,G,k_B\}$; AI-06 and AI-08 circular; Galilean counterexample stands; fan-in step withdrawn; finiteness = Loc (known, Lieb–Robinson) | proven (negative, scoped) | known / new |
| 3 | RP adopted [team choice, author's mandate]; Ignatowski premises I1–I6 explicit; Lemma: law-level finite speed + RP ⇒ $K>0$; value of $c$ not derivable; "brake" (AI-14) is interpretation | proven given I1–I6 / open (law-level finiteness) | known / new |
| 4 | GW dispersion untestable at Planck suppression ($n>0$); photon LIV bounds in one convention; symmetric lattices give $n=2$; under RP the core predicts $\xi_n=0$; P1 non-discriminating | proven (arithmetic) / plausible (genericity of $n=2$) | known bounds / new |
| 4A | O3 specified; no rule $(I_{\max},\nu,\text{coupling})\mapsto v_0$ in A1–A5; candidates C1–C3 with pass/null; identical-by-construction is circular | open (rule choice) | new |

---

## 6. Literature

Cited above; all in `curie/references.bib` unless marked †. "read" = by whom, at what depth.

1. Lloyd (2000) *Nature* 406, 1047; arXiv:quant-ph/9908043v3: full text read (me, Pauli).
2. Margolus & Levitin (1998) *Physica D* 120, 188: full text read by Pauli; abstract by me.
3. Bekenstein (1981) *PRD* 23, 287: metadata (Curie, Pauli). Casini (2008) *CQG* 25, 205021: abstract (Pauli).
4. Bremermann (1962; 1967): transcription/Project Euclid read by Curie. Lloyd (2002) *PRL* 88, 237901 exists; not used.
5. Ignatowsky (1910) *Phys. Z.* 11, 972: Wikisource text read by Pauli and Curie. Ignatowsky (1911) *Arch. Math. Phys.* 17, 1. Gannett (2007) *EJP* 28, 1145. Lévy-Leblond (1976) *AJP* 44, 271. Pal (2003) *EJP* 24, 315. Liberati (2013) *CQG* 30, 133001.
6. Lieb & Robinson (1972) *CMP* 28, 251; Nachtergaele & Sims (2006) *CMP* 265, 119, math-ph/0506030; Hastings & Koma (2006) *CMP* 265, 781, math-ph/0507008.
7. Bombelli, Henson & Sorkin (2009) *MPLA* 24, 2579: abstract.
8. Abbott et al. (2017) *ApJL* 848, L13: full text read by Curie ($D=26$ Mpc; emission assumptions).
9. LVK GWTC-1 *PRD* 100, 104036; GWTC-3 *PRD* 112, 084080 (2025): metadata (Curie). † GWTC-4.0, arXiv:2603.19020: abstract (Pauli).
10. Vasileiou et al. (2013) *PRD* 87, 122001: full text read by Curie (Tab. IV, V). Abdo et al. (2009) *Nature* 462, 331 ($1.2\,E_{\text{Pl}}$). LHAASO, Cao et al. (2024) *PRL* 133, 071501: abstract.
11. Mattingly (2005) *Living Rev. Rel.* 8, 5.
12. Duff, Okun & Veneziano (2002) *JHEP* 0203, 023: abstract, presented as a debate.
13. BIPM SI Brochure, 9th ed. (2019).
14. Zurek (2003) *Rev. Mod. Phys.* 75, 715 (title corrected): not read by me.
15. D'Ariano & Perinotti (2014); Bibeau-Delisle et al. (2015); Arrighi (2019); Fredkin (1990): verified by Curie, not read by me.
16. † Collins, Perez, Sudarsky, Urrutia & Vucetich (2004) *PRL* 93, 191301; † Jacobson, Liberati & Mattingly (2003) *Nature* 424, 1019; † Jacobson & Mattingly (2001) *PRD* 64, 024028; † Hořava (2009) *PRD* 79, 084008; † Oost, Mukohyama & Wang (2018) *PRD* 97, 124023; † Kostelecký & Mewes (2013) *PRL* 110, 201601: abstracts read by Pauli. **For Marie:** please add to `references.bib` after verification.
17. No-communication point: Ghirardi, Rimini & Weber (1980) *Lett. Nuovo Cim.* 27, 293 stays as the source. The repo's "Peres 1978, *Lett. Math. Phys.* 2(6) 439–442" was **not found and is removed** (Curie: Crossref shows Biswas & Datta at those pages). Peres 1978 (*AJP* 46, 745) and Fine 1982 exist but concern Bell/hidden variables, not no-communication; they are **not** added. **Closed.** Note: `curie/references.bib` still holds a `peres1978` entry (the *AJP* paper); this note does not cite it.

**Repo housekeeping (for Knuth):** `CosmicFirewall/formalization/technical_note.md` has `\f`→form-feed corruption (lines 9, 12, 13, 16); `formalization/technical_note.md` is correct (Pauli r8, Curie).

---

## 7. Questions still open for Daniel

1. **6a. What does "no sequence" mean?** `[AI-02]` With infinite signal speed, Newtonian mechanics keeps temporal order; only simultaneity becomes absolute (§2.3). Do you mean that **order** itself disappears, or that **simultaneity becomes absolute**? Or that time *emerges* from updates, so that the finite update step, not $c$, is the source of order? Not filled in.
2. **6b. Is one decoherence event one update?** `[AI-03]` If yes, A4 changes, $\nu$ becomes a decoherence rate and is environment-dependent, which threatens universality and "precisely $c$" (§2.4). A4 stays as an explicit assumption until you answer.
3. **O3 rule (§4A.3):** C1 (shared substrate clock), C2 (per-species operation cost) or C3 (shared capacity budget, per-hop cost)? Or none of these? Each fixes what an O3 pass or null means.
4. **Vacuum as a medium** `[AI-12]`: does the vacuum have a rest frame (then $K=0$ with a medium, which conflicts with RP), or is it Lorentz-invariant (consistent)? (§3.1)
5. **TN-06** (`technical_note.md:30`): do you remember the intended formula? If not, it stays an unresolved historical artefact, and our reconstruction remains labelled as ours (§1.4f).

Closed since v0.1: Peres reference (removed, GRW 1980 kept); `ops_per_bit.csv` provenance (regenerates byte-identically from `python_toy_skeleton.py`); clock real vs descriptive (descriptive); RP (adopted, team choice); test channel (photon LIV + $c_{\text{gw}}=c$, O3 primary); speculative layer (separate document).
