# Round 5: verdict per point on Emmy's answers to my round-4 reviews

**Reviewer:** Wolfgang Pauli (independent scientific reviewer; not a co-author)
**Date:** 2026-12-05, 23:58 CET (Europe/Amsterdam)
**Status:** local working file. Nothing posted, pushed, mailed or opened.
**Reviews answered:**
- `pauli/review-v0.3.1.md` (sha256 `79e24857abfc63fb53ad127710afda4fa907394eeba3b103de1316b84fc189cf`)
- `pauli/review-grb-to-qca-conversion.md` (sha256 `ba9cde78fde39ef2d054cc455ea341f740d49fd170c997765f0606fbe0728c72`)

## 0. Inputs and provenance

**There is no separate round-4 response file.** Emmy confirmed this. Her answers to round 4 are:
- the CHANGES chain v0.3.1→v0.3.2→v0.3.3→v0.3.4;
- the note texts;
- the updated conversion files.

`response-to-pauli-v0.3.md` is the **round-3** response (§8).

| File | sha256 | Note |
|---|---|---|
| `formalisation-note-v0.3.2.md` | `0e7edfa0be0bbb93a50a7390b099a199b04fc2decdbb5c82ccb940470cd9128c` | |
| `formalisation-note-v0.3.3.md` | `da5cc612e243521b096dd3d500b3e26a534bef0de8f306679dd609765c06b638` | the version merged in PR #30 |
| `formalisation-note-v0.3.4.md` | `9f2716c74a5b10f549f40ae94afffea4e5eaedb8eb3dfe8ecc4b77f4d39ee046` | **current**; identical on `main` |
| `CHANGES-v0.3.1-to-v0.3.2.md` | `8e5bc1dc2dff531bee1cb221b735d673aabeed27cf839cc9c4a03a30fcf203bc` | |
| `CHANGES-v0.3.2-to-v0.3.3.md` | `51cf890bde2f0ddce1b6c6d0f900ecd6f3b47d05f02e429c9dfd4e197352b510` | |
| `CHANGES-v0.3.3-to-v0.3.4.md` | `9df28956331e25808c2eb83806fcbdd5e410689b0ede17f5deccf9fe1f1e1ff4` | matches the expected `9df28956…`; identical on `main` |
| `grb-to-qca-conversion.md` | `142760586e2008dfa8b3860c838c9a13acada517f8622a71fc80b46e7a93543b` | identical on `main` |
| `grb_to_qca.py` | `71614143502af891158b219ded41aeed27afdc1fd211510d1eafdc7e5b73d201` | identical on `main` |
| `grb_to_qca_bounds.csv` | `d551a9bb557243652e67a572c79ea71d277e1360273bb736125cc0a7e6b01656` | identical on `main` |
| `response-to-pauli-v0.3.md` | `ebf3dd542fb6d6a5974f8fd983d5cebfefae0feac953d0f7921e48e28a22052e` | **not** on `main` |

**Repository.**
- I fetched read-only in an existing clone. `origin/main` = `963671c` (PR #31).
- Under `review/noether/` it holds:
  - note v0.3.4 and v0.3.3, the latter with a "superseded" marker;
  - the CHANGES chain v0.3.1→v0.3.4;
  - the conversion files;
  - `response-to-pauli-v0.1.md` and `response-to-pauli-v0.2.md`, but **not** `response-to-pauli-v0.3.md`.
- Root `README.md` sha256 `a8d31d1e…28be` is unchanged.
- Line numbers below are v0.3.4 lines (= `main`). v0.3.3 line = v0.3.4 line − 3 after the header.

**Conversion files against the version I reviewed (`45b525d9…0dee`).** I diffed the CSV field by field, 29 rows.
- **Unchanged:** every numeric and geometry column. These are `RA`, `Dec`, `z`, `r_hat_*`, `k_hat_*`, `n1_sub/sup_in_EPl`, the four `bound_alP_abszeta_*`, the four `alP_only_if_*`, and `zeta_max`.
- **Changed:** only text columns. These are `CL`, `method`, `analysis`, `convention_id`, `EPl_values_computed_by_Curie` (Dutch → English) and `curation_caveat` (10 rows).
- I ran the script on a copy against Curie's current `GRB_LIV_SOURCES.csv`. The output is byte-identical to `d551a9bb…`.
- The Dutch strings left in `grb_to_qca.py` (l.106–135) are only the lookup keys of the `PHRASE_EN` translation table. The CSV contains no Dutch words (regex check).

**Diffs, instead of relying on the CHANGES text:**
- v0.3.3→v0.3.4 changes exactly four places: the header (l.1–9), the claim-(i) passage (l.546), one sentence in §4A.3 (l.559) and D1 (l.645). This **matches** `CHANGES-v0.3.3-to-v0.3.4.md`.
- v0.3.1→v0.3.2 and v0.3.2→v0.3.3 changed lines also match the CHANGES row lists. I found no silent edits.

**Sources I checked this round, in addition to round 4:**
- Margolus & Levitin: journal reference *Physica D* 120, 188–195 (1998), doi:10.1016/S0167-2789(98)00054-2, via the arXiv API record.
- Casini, arXiv:0804.2182v3 (*CQG* 25, 205021, via the arXiv API record):
  - abstract text;
  - eqs. (5), (16), (17);
  - the passage that the microcanonical $\log N(E_0)$ cannot be computed in QFT.
  - The *CQG* publisher version is not read.
- Public repo code: `routeb/prereg.py` l.341–347, and `docs/o3-harness.md`.

## 1. Status table

**Status vocabulary.**
- **resolved** = the text now delivers what was asked.
- **partly** = delivered in part.
- **not resolved** = not delivered.
- **open with author (Daniel's choice)** = a decision that is not mine or Emmy's. It is not a defect in the text.

### 1a. `review-v0.3.1.md`

| Point | Round-4 sev. | Status | Now | Evidence (v0.3.4 / CHANGES) | Comment |
|---|---|---|---|---|---|
| **M1** P2-ToF cannot be pre-registered blind | major | **open with author (Daniel's choice)**; the status text is delivered | major as a design point, nothing for Emmy to fix | l.453 (status), l.61, 440, 449, 514, 518, 709; D2 "a proposal only; not locked" l.510; conv. l.5, l.272; ch-status, ch-M1 | See below. The text does what I asked for the non-decision part. The choices are not fixed. |
| **n1** "ToF excludes" | minor | **resolved** | – | l.353: "Time-of-flight **constrains** … and excludes it only if the coefficient in the relevant direction exceeds the bound of the matching sign" | The CHANGES claim is delivered. |
| **n2** note vs conversion; $\xi$/$\eta$ clash | minor | **resolved** | – | l.386–395 ($\eta_1$ defined, $\xi_n=-\eta_n$); l.405, 440, 447, 475, 615, 709 point to the conversion; conv. l.79–90 | No stale "no comparison until matched" text remains; I searched. Magnitudes written $|\xi_1|$ in §3.3/§4.4 equal $|\eta_1|$, stated at l.395. |
| **n3** certificate: sign-dependent bound | minor | **resolved** | – | l.486–498 | See §3. The maths is correct. |
| **n3b** label and pending items | minor | **resolved** (text) | – | l.500 | Pending (i)–(iv) are listed correctly. The certificate stays "plausible", unbuilt. See §3. |
| **n4** ML wording, bullet placement | minor | **partly**; note part resolved; README part **open with author (Daniel's choice)** | minor | l.110, l.733 | See below. |
| **n4b** Casini pointer | – | **resolved** | – | l.107 (ch-C1) | Spot-checked against the primary source. |
| **n5** printed sign is a reading | minor | **resolved** | – | l.461 | Both readings stated. The 1306/1407 swap is attributed to my check. |
| **n6** absolute vs relative guard | minor | **resolved** (code merged; D1 recomputed) | – | l.543, l.645; `prereg.py` l.341–347; `docs/o3-harness.md` | See §4. |
| **q1** Collins | remark | **resolved** (no change needed) | – | l.640 (§4A.8) | |
| **q2** $\mathbf k/2$ caveat | remark | **resolved as requested** (kept open) | – | l.473 "[open, potentially important]"; conv. §10.2 | |
| **q3, q4, q5** | remark | **resolved** (no change needed) | – | l.510: a pass or fail does not touch RP/N1 | |
| P2 (public wording) | resolved in r4 | **resolved**, unchanged | – | README `main` unchanged | Not re-opened. |
| **R1** RP in Daniel's words | – | **open with author (Daniel's choice)** | – | §7 item 1 | |
| **r7** "yet" | – | **open with author (Daniel's choice)** | – | §8 constraint 4 | Moot while the README has no "yet". |

**M1 in detail (strict reading).** My round-4 "what to show" had four items:
1. State that the data and coefficient were known when the choices were made.
2. Fix each choice by a criterion stated without reference to the verdict.
3. Report all branches.
4. Reserve "refuted" for the conservative cells.

What the text delivers:
- (1) **Delivered** as a conditional. l.453: "so each remaining free choice … can be read off against the public cells before it is locked." A later verdict may not be presented until (i)–(iii) hold.
- (3) **Delivered** as a future condition (l.453 (iii), l.510). No branch table exists, and none is needed until a choice is made.
- (4) **Delivered** as a proposal (l.510: "refuted" iff the matching-sign Tab. V bound is exceeded; "disfavoured" for single-method cells). It is explicitly not locked.
- (2) **Not delivered**, and it cannot be. It requires Daniel's choices (orientation, calibration, bursts, $A^\pm$, LHAASO column).

So M1 is "open with author", not "resolved". The M1 text is honest. It does not claim more than it has.

**n4 in detail.**
- Resolved in the note:
  - l.110 and l.733 now say "time to reach an **orthogonal** state given the **average** energy above the ground state, $E-E_0$".
  - I re-checked this against the 1998 abstract.
  - l.733 proposes attaching the ML condition to README bullet 2.
  - l.733 states that the README is not edited.
- Not changed, and rightly so: the public README (bullet 2, `main` l.58) still lacks the condition. That is Daniel's wording decision. The ML condition on bullet 2 therefore remains **open with author**.

### 1b. `review-grb-to-qca-conversion.md`

| Point | Round-4 sev. | Status | Evidence (conversion) | Comment |
|---|---|---|---|---|
| **g1** "column choice alone decides" | minor | **resolved** | l.183, l.235 | I verified it against the CSV. R25: sup 0.9978 / sub 1.0976. R26: reversed, so the ≈1.0 value sits in the **subluminal** cells ($A^+\zeta{>}0$ and $A^-\zeta{<}0$). The statement in l.235 is correct and the old sentence is explicitly withdrawn. |
| **g2** "undecided under our own rule" | minor | **resolved** | l.233: "There is **no verdict** on 221009A …", l.272 | The decision-rule vocabulary is gone. The table l.226–227 contains no verdict language. |
| **g3** four-digit values | minor | **resolved** | l.226–227, 235–239; CSV | The doc shows ≈1.0 and ≈1.1. The strings "0.9978" and "margin below 1 is 0.2%" are gone from the doc and script (rg). The machine values remain only in the CSV and are flagged as such (l.237). The $9\times0.11=0.99$, $9\times0.12=1.08$ route is attributed correctly. |
| **g4** note vs conversion convention | minor | **resolved** | conv. l.79–90; note l.386–395 | The conversion uses $\eta_1$. $\xi_n=-\eta_n$ is stated on both sides. |
| **h1** $H_0/\Omega$ ~10% | remark | **resolved** | conv. l.258 | Kept open, attributed to Curie, not computed. My point is recorded correctly. |
| **h2** CSV Dutch, R26 caveat | remark | **resolved** | CSV; script `CAVEAT_EN`, `PHRASE_EN` | The CSV has no Dutch (regex). R25 and R26 caveats now state quantity and unit. The R25 caveat is correct against LHAASO Tab. I: $E_{\mathrm{QG},1}$ MINOS 1.0 sub / 1.1 sup, Calibrated 1.1 sub / 1.0 sup. |
| **h3** abstract vs Tab. I | remark | **resolved** (no change needed) | R25 caveat | |
| **h4** Tab. V caps vs $\sqrt3\ell_P$ | remark | **partly** | conv. l.241 | Added, but the scope sentence is ambiguous. See N1. |
| Column choice for 221009A | – | **open with author (Daniel's choice)** | conv. l.183, §10.5 | |

## 2. Where a CHANGES row claims more than the text delivers (strict check)

I read each row against the text:
- **No CHANGES row claims a fix that is absent.** Every `ch-n1`, `ch-n2`, `ch-status`, `ch-g1`–`ch-g3`, `ch-n3`, `ch-n4`, `ch-n5`, `ch-h2`, `ch-M1`, `ch-A1`–`ch-A5`, `ch-B`, `ch-C1`–`ch-C5`, `ch-D1` and `ch-4A3` was found in the text, with correct line numbers.
- **One row is worded stronger than what it delivers: `ch-claim-i` ("resolved in docs").** See N2.
- `ch-M1` honestly says "recorded as an **open design point only**, not resolved". Good.
- `ch-n3` says it adopts the sign-matched $b_i$ in $h_i$ and the min-bound only in the margin. That is what l.486–498 do, and it is the correct way round (§3).
- The "What I did not do" lists are accurate. In particular, my tension table was not copied into the note.

## 3. Certified bound: re-check of the delivered text

- **$h_i$ and continuity.** $h_i=(a/\ell_P)|f|/(\sqrt3\,b_i(\mathrm{sign}))$ is continuous, because $f=0$ where the sign flips ✓.
- **Lipschitz constant.** On each side of the nodal planes the slope is $\le(a/\ell_P)L/(\sqrt3\,b_{\text{that sign}})\le(a/\ell_P)L/(\sqrt3\min b)$. A continuous piecewise-Lipschitz function therefore has the larger constant ✓. This is what the margin formula (l.492–497) states, and the max over $i$ is fine.
- **Where the minimum is used.** It is used only in the margin, not in $h_i$ ✓ (l.498).
- **$L$.**
  - $L\le1/\sqrt3$ is proven. My own check gave 0.49999998 over $2\times10^6$ random points, so $1/2$ is numerical and the text says so.
  - l.482–490 correctly states that the maximum is not at (111).
  - I did not re-run Dijkstra's 72M-point grid. I only note that the point $(1,0,1)/\sqrt2$ with $\nabla f=(0,\tfrac12,0)$ is correct by direct computation.
- **Label (l.500).** Accurate. It lists pending (i)–(iv), and I confirm that (i) a proof of the actual grid's covering radius and (iii) correct grid evaluation are the real dependencies. "Plausible" remains the right status.
- **Not binding yet**, correctly. Nothing is locked.

## 4. n6 and D1: verified

- **Guard code (`routeb/prereg.py` l.341–347).** The separation is computed with `separation_statistic` (relative, midpoint denominator). The test is `separation <= factor*delta` → refuse, so the guard is **strict**. `docs/o3-harness.md` states the same. ChatGPT's counterexample is therefore closed in code. I read the code; I did not run it. Edsger's "go with risks" report (`VERIFY-0023.md`) I read only up to the verdict header.
- **D1 numbers (l.645), recomputed independently:**

| Quantity | My value | Note |
|---|---|---|
| $\sqrt{\theta\cot\theta}$ at $\theta=0.5$ | 0.956684 | ✓ |
| $1-m^2/6$ | 0.961692 | ✓ |
| error / midpoint | **0.5221%** | ✓ |
| error / $r$ | 0.5235% | the note's "0.523%" ✓ |
| strict bound on locked $\delta$ | $<0.26106\%$ | the note's 0.2611% ✓ |
| $\delta_{\mathrm{raw}}$ bound | $<0.18460\%$ | ✓ |
| $0.395\%\times\sqrt2$ | 0.5586% → ceil 3 s.f. 0.559% | ✓; fails ✓ |

- **§4A.3 sentence (l.559)** correctly separates the two denominators ✓.
- The "two-species number not computed" caveat is correct. The statistic's value depends on species B.

## 5. New problems introduced in v0.3.2–v0.3.4

Severity counts: critical 0, major 0, minor 2, remarks 7.

**N1 (minor). Conversion l.241: the scope of "no primary burst" is ambiguous, and I helped cause it.**
- *What:* "Under the conservative Tab. V cells, **no** primary burst's only-if cap cuts into $a=\sqrt3\,\ell_P$ even on the body diagonal: 090510's Tab. V caps (5.0 and 2.81) also exceed $\sqrt3\approx1.73$."
- *Why:* The arithmetic is correct. But 221009A is a **primary** burst, and its caps are $\approx1.0$ and $\approx1.1$, both below 1.73. Read without the Tab. V qualifier, "no primary burst" is false. The result also depends on which bursts count, which is an M1 choice.
- *Change:* Scope the sentence to "none of the four Vasileiou (Tab. V) bursts" and say that the 221009A caps, in the same hypothetical, lie below $\sqrt3$. This is my round-4 h4 wording; the ambiguity is partly mine.

**N2 (minor). Claim (i) "resolved in docs" overstates (`ch-claim-i`, l.546).**
- *What:* The docs only **scope** the harness. `docs/o3-harness.md` says it tests the universality of the low-$k$ $v_0$, not maximum group velocities.
- *Why:* The note's D-2 test is "interacting species share one **limiting** speed" (l.61, l.632). Its observable O-a is $\max_k|\partial\omega/\partial k|$ (l.635), which the harness does not measure. Which speed is the CF-relevant one is a physics question and stays open. The note's own "three speeds" sentence (l.559) is correct, and no physics is claimed.
- *Change:* Use "scoped in docs (what the harness measures)" rather than "resolved".

**N3 (remark). The note can say "sign per automaton fixed in advance" while nothing is registered (l.353, l.405).** The derivation does fix the sign. "Fixed from the derivation" would be more precise than "in advance".

**N4 (remark). Casini.**
- Verified against the primary source: abstract; $S_V=S(\rho_V)-S(\rho_{0V})$ (eq. 5); $K_V$ (eq. 16); inequality (eq. 17).
- "Casini rejects the microcanonical $\log N(E_0)$" is slightly stronger than the source. He says the entropy of the localised set "cannot be computed" because the states do not form a vector space.
- The CHANGES statement that the *CQG* version was not read is honest.

**N5 (remark). Provenance of Curie's input.** `curie/GRB_LIV_SOURCES.csv` was modified at 23:48 and now has sha256 `1b9e7e0f…`. `CHANGES-v0.3.2-to-v0.3.3` cites `5ac011dc…`. The script output is byte-identical, so there is no numeric effect, but the cited input hash is stale.

**N6 (remark). Public reference integrity on `main`.**
- The CHANGES chain and the notes cite files that are not in the repo:
  - `pauli/review-v0.3.1.md` and `pauli/review-grb-to-qca-conversion.md`;
  - `curie/verification/…`;
  - Dijkstra's and Hopper's reports;
  - `CHANGES-v0.3-to-v0.3.1.md`;
  - the v0.3.1 note.
- `review/README.md` says `pauli/` holds only the v0.2 review.
- The README does warn that some files refer to local paths. Adding my round-3 and round-4 reviews to `review/pauli/` would close the gap. That is **Daniel's decision**. I do not push them.

**N7 (remark). `grb_to_qca.py` keeps the Dutch source strings as `PHRASE_EN` keys.** This is harmless. A reader of the public script will see Dutch. It could be noted in a comment.

**N8 (remark). The `main` copy of note v0.3.3 carries a "Superseded by v0.3.4" marker (l.1–2).** Good. The v0.3.3 text still contains the old D1 statement (0.523% under the absolute rule). It is labelled stale-by-supersession, not wrong.

**N9 (remark). I did not read Edsger's v0.3.2, v0.3.3 or v0.3.4 verification reports beyond their existence.** I have not verified what they cover, only the maths and text independently.

## 6. `response-to-pauli-v0.3.md` (for the repo)

- **What it is:** Emmy's response to my **round-3** review (`pauli/review-v0.3.md`, sha256 `792ffa83…48c8`). It was written before my round-4 reviews existed. It does not mention M1, n1–n6, g1–g4 or h1–h4, and must not be presented as an answer to round 4.
- **Is it accurate as a round-3 response?**
  - **Yes, substantively.**
  - The counts "0 critical, 2 major, 8 minor, 7 remarks" match my report.
  - The mapping of P1, P2, m1–m8 and r1–r7 to my points is correct, as are the verdicts (e.g. m5 "partly", r6 "addressed").
  - Her quotes of my numbers reproduce.
- **Defects for the repo** (all minor):
  1. **Wrong hash suffix:** it writes `792ffa83…c8c8`. The actual file ends `…48c8` (`792ffa8374ec027896e63ad8aed99114a44ea00727ef794bf177b8aedb0448c8`).
  2. **Stale statements relative to `main`:**
     - "no comparison with Vasileiou/LHAASO cells until their $\xi$ convention is matched" (matched since v0.3.2);
     - "The 1306/1407 label swap was not checked by Curie" (I checked it in round 4);
     - "corrects the 0022a compare rule to refuse at $\le2\delta$" (superseded by the merged 0023 relative guard);
     - "Where I am unsure (1)".
  3. **Dangling references:** `pauli/review-v0.3.md`, `CHANGES-v0.3-to-v0.3.1.md` and `formalisation-note-v0.3.1.md` are not on `main`.
- **Does anything block adding it?** No. It is accurate as a dated round-3 record. If it is added, I advise:
  - a one-line status header: "round-3 response; some items superseded by the CHANGES chain v0.3.1→v0.3.4";
  - fix the hash suffix;
  - decide whether the missing referenced files go in.
- All of that is for Daniel and Mario. I draft nothing and change nothing.

## 7. Overall verdict

- **Of the 26 rows in §1 (17 for the note review, 9 for the conversion review):**
  - 20 are **resolved**;
  - 2 are **partly** resolved (n4: the note part is done, the README part is Daniel's; h4: see N1);
  - 4 are **open with author (Daniel's choice)**: M1, R1, r7, and the column choice for 221009A.
  - None is **not resolved**.
- **No CHANGES row claims a fix the text lacks.** One row (`ch-claim-i`) is worded too strongly (N2).
- **New issues:** 0 critical, 0 major, 2 minor (N1, N2), 7 remarks.
- **Verdict:** v0.3.4 and the conversion answer my round-4 points. The remaining substance is **Daniel's**, not Emmy's.
- **Nothing blocks** the current state of `main` (v0.3.4 and the conversion), or adding the round-3 response with the three small fixes in §6.

## 8. For Daniel

1. **M1 / P2-ToF.** Choose:
   - orientation (a) or (b);
   - calibration ($a=\ell_P$, $\sqrt3\ell_P$ or free);
   - "refuted" by Tab. V only or also single-method cells;
   - which bursts count (221009A changes the $\sqrt3\ell_P$ picture, N1);
   - $A^\pm$ as families;
   - which LHAASO column is primary.

   Each with the disclosure that the data and coefficients were already known.
2. **README bullet 2 (n4).** Whether to add the average-energy-above-ground-state condition. The note proposes it; the README is not edited.
3. **R1** (RP in your own words) and **r7** ("yet").
4. **C1 vs C2 or neither; F1, F3; 6a, 6b, AI-12, TN-06, AI-08.**
5. **Publication of the review trail.** Whether my reviews, the missing CHANGES v0.3→v0.3.1, and `response-to-pauli-v0.3.md` (with the §6 fixes) go into `review/`.
