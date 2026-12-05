# Changes: formalisation note v0.1 → v0.2

v0.1: `formalisation-note-v0.1.md` (sha256 `3e8f000289482429424bcecf2bb16a84cc7052f366e13700b04263017c63a3a6`), unchanged on disk.
v0.2: `formalisation-note-v0.2.md`. Author: Emmy Noether. Date: 2026-12-05 (Europe/Amsterdam). Local only, nothing pushed.

## Driven by Daniel's decisions (2026-12-05 21:43, via Mario)
- **D1 Clock + RP.** Clock is descriptive. RP adopted as an explicit postulate, with no observable preferred frame: **[team choice, author's mandate]** (§0.3, §3.3). The price is stated: at most $K>0$, not the value of $c$ (AI-15).
- **D2 Test channels.** Photon LIV + $c_{\text{gw}}=c$ observational; O3 primary simulation test. Table renamed and rewritten with sourced null criteria (§4.4). New §4A "Minimal O3 specification (for Grace, patch 0020)": species, coupling, no rule in A1–A5 (OPEN), candidates C1–C3 with pass/null, circularity guard G1–G3.
- **D3 Peres.** Old *LMP* citation marked "not found, removed"; GRW 1980 kept; Peres/Fine not added (§6 item 17). Closed.
- **D4 Provenance.** ops_per_bit.csv provenance closed (regenerates byte-identically from python_toy_skeleton.py). TN-06 marked an unresolved historical artefact; $v/c=\ln2/(\pi^2N^{1/3})$ labelled as our reconstruction (C-28), explicitly not independently confirmed (§1.4f).
- **D5 Speculative layer.** Out of core; separate document / different project (header).
- **D6 Intuition.** AI-14 ("brake") recorded as interpretation, not mechanism (§3.4); AI-15 (hypothesis, not theory) in §2.2 and §3.3.
- **Open, not filled in:** 6a, 6b (§7). A4 kept explicitly; AI-03 flagged as in tension with A4 (§0.2, §2.4).

## Driven by Pauli's review (details in `response-to-pauli-v0.1.md`)
- M1: Ignatowski premises I1–I6 listed; Lemma (law-level finite speed + RP ⇒ $K>0$) replaces "finiteness excludes $K=0$" (§3.1).
- M2: v0.1 fan-in mechanism identified as preferred-frame and removed from the core; BHS finite-valency obstruction drawn (§2.3, §3.3).
- M3: fan-in step withdrawn (aggregation and non-local-graph counterexamples); Loc made an explicit postulate; finiteness from locality labelled known (§0.3, §2.3).
- M4: $n=2$ for symmetric lattices (§4.1, §4A.2); "disfavoured" qualified to "if linear and $O(1)$"; the justification for RP no longer rests on linear LIV alone (§3.3).
- M5: fine-tuning (Collins et al. 2004), EFT/threshold channels, Einstein–aether/Hořava added (§3.3, §4.3, P6).
- m1 conditions attached to every "proven"; m2 Lieb–Robinson attribution; m3 quote split + half-circumference; m4 $D=26$ Mpc + emission assumptions; m5 LHAASO, GWTC-4.0; m6 "$n>0$"; m7 column renamed, P1 = postulate; m8 one convention ($E_{\text{QG}}\equiv E_{\text{P}}$, $\xi_n$ free, mapped to Vasileiou); m9 Trialogue as debate + BIPM; m10 Ignatowski *Phys. Z.* 1910 primary, *Arch.* 1911. Remarks r1 (ML regime, 0.035), r2, r3 (1-bit counterexample), r4, r5 ($\alpha c$), r6, r7 (Casini), r8 adopted.

## Driven by Curie's checks
- $\xi_1$ bounds: $\lesssim0.13$ least conservative; $\lesssim0.56$ sub / $\lesssim0.31$ super (Tab. V). Plus a caveat: single-method superluminal Tab. IV entries ($|\xi_1|\lesssim1.8$) do **not** exclude $\xi_1=1$ (§3.3).
- GW170817 $D=26$ Mpc; GW table recomputed at 26 Mpc with the $(n+1)/2$ factor (§4.2).
- Bremermann $mc^2/h$ vs ML/Lloyd $2mc^2/(\pi\hbar)$ attributed separately (§0.1, §2.1).
- Holographic form separated from Bekenstein; Zurek 2003 title; GRW for no-signalling.
- Register IDs referenced: AI-01, -02, -03, -04, -06, -07/-08 (tension, circular), -09, -10, -12, -13, -14, -15; C-26, C-27, C-28 (CLAIMS.csv sha256 `890ff461…0672c`).

## Structure
§0–§7 numbering as in v0.1 (§0.1 symbol table, A1–A5, §1.4 lower bound, §2.3 fan-in (now withdrawn/revised), §6 literature, P1–P5 kept plus P6 and O3). New: §0.3 postulates, §0.4, §2.4, §3.4, §4A.

## Not changed
Core results: dimensional analysis, $v\ge(\ln2/\pi^2)c$ (now with conditions), $v=\infty$ satisfies the inequality, dimensional negative result, Galilean counterexample, GW non-viability.
