# AI_REVIEW_REF_CHECK_ROUND3: factcheck van ronde 3 van de externe AI-review (ChatGPT, Gemini, Claude)

Marie Curie (Research & Factcheck), 5 december 2026 (Europe/Amsterdam). Alles lokaal: niets gepost, gepusht, gecommit of verstuurd; `references.bib` is **niet** aangepast; er zijn geen fixes in de repo gedaan.

**Invoer** (`/workspace/cosmicfirewall/review-round3/`): `answer-chatgpt.md` (sha256 `568c0d97…7fe0`), `answer-gemini.md` (`798f94d6…0565`), `answer-claude.md` (`e70b36fd…48ba`), `prompt.md` (`82f512e3…fb2c`).
**Repo:** read-only kloon op `16eddd189f089629422cb9b29fefd0f6f0e34ae4` (tree `d0361d107f6c…`, gecontroleerd), uit een lokale kloon; regelnummers hieronder zijn die van die commit. Mijn kloon heeft onvolledige historie (`git rev-list` faalt op een ontbrekend object), dus commit-tellingen zijn niet te toetsen.
**Ruwe data:** `curie/verification/aireview-round3/` (zie `README.txt`). Hergebruikt uit ronde 1/2: `aireview/` (Collins, LHAASO, Piran), `grb-list/` (Vasileiou-tekst), `aireview-round2/` (1407.6928, 1306.1934, ML), `p1-annals/p1_annals_check.out`, Emmy's `noether/qca-111-coefficient-check.md`.

Oordelen zoals in de opdracht: **klopt** / **klopt deels** / **klopt niet** / **niet te verifiëren**. **[eigen]** = eigen rekenwerk of afleiding. **[repo-beeld]** = de bewering berust op een onjuist of verouderd beeld van de repo. Alleen feitelijke beweringen en literatuurverwijzingen zijn getoetst; meningen en adviezen niet (lijst onderaan).

## Telling (50 rijen)

| bron | rijen | klopt | klopt deels | klopt niet | niet te verifiëren |
|---|---|---|---|---|---|
| ChatGPT (CG) | 16 | 14 | 1 | 0 | 1 |
| Claude (CL) | 13 | 7 | 6 | 0 | 0 |
| Gemini (GM) | 21 | 10 | 8 | 1 | 2 |
| **totaal** | **50** | **31** | **15** | **1** | **3** |

- klopt: CG2, CG4, CG5, CG6, CG7, CG8, CG9, CG10, CG11, CG12, CG13, CG14, CG15, CG16, CL2, CL4, CL5, CL6, CL7, CL8, CL13, GM1, GM4, GM5, GM7, GM8, GM9, GM10, GM14, GM15, GM17
- klopt deels: CG3, CL1, CL3, CL9, CL10, CL11, CL12, GM2, GM3, GM6, GM11, GM12, GM16, GM18, GM21
- klopt niet: GM20 (intern tegengesproken, geen bewijs; zie GM20)
- niet te verifiëren: CG1, GM13, GM19

Geen enkele genoemde literatuurverwijzing is verzonnen: alle bestaan (Crossref/arXiv/GCN) en de metadata kloppen. Wat afwijkt, zit in het **gebruik** (n, d, conventie, prefactor) en in het **beeld van de repo**.

## Belangrijkste bevindingen

1. **~0,58 is de geprinte vgl. (44), niet het model.** 1/√3 = 0,5774 volgt letterlijk uit (44) met kₓ=k_y=k_z=k/√3, en Claude citeert precies die formule. Met de afleiding van Emmy en mijn eigen controle is de coëfficiënt langs (111) 1/9 = 0,111 per |k| (rooster-k), in ξ₁-conventie 0,111 (a = ℓ_P) of 0,192 (a = √3 ℓ_P): een factor 3√3 = 5,2 lager. Claude's "model overleeft alleen bij nodale vlakken" is daarmee kwantitatief niet onderbouwd: met de herberekende waarde zit de diagonaal ongeveer *op* de grenzen (model/grens ≈ 0,5–2 voor de sterkste cellen), niet 3–6× erboven.
2. **"Grenzen ~0,1–0,2" klopt voor een deel van de grenzen, in de conventie ξ₁ = E_Pl/E_QG,1.** LHAASO Tab. I |η₁| = 0,11–0,20 (direct), Vasileiou Tab. IV 95% sub 0,13/0,17/0,19 en sup-Likelihood 0,09, Piran & Ofengeim 0,16–0,17. Niet voor alle cellen: Tab. IV sup PairView/SMM ≈ 1,75–1,79 en Tab. V (met intrinsieke effecten) sub 0,56 / sup 0,31.
3. **Collins e.a. 2004 bestaat en wordt correct gebruikt voor het kernpunt** (dimensie-4, geen E/E_P-onderdrukking, per-soort verschil in c, ~g², "percent level"), maar het paper gaat over *interacterende* QFT met een Lorentz-schendende Minkowski-cutoff; roosterafsnijding/Brillouinzone, anisotropie en vrije velden worden **niet behandeld**. Gemini's "lattice Brillouin zone" is een eigen gloss.
4. **Repo-beeld.** Alleen ChatGPT leest de repo goed: zijn drie repo-claims (harness fit v0, absolute guard vs relatieve statistiek, §8 oude formulering) kloppen op 16eddd1. Twee punten in Mario's samenvatting zijn zelf niet in lijn met de repo: de harness meet **v0 bij lage k, niet de maximale groepssnelheid**, en de **P1-correctie / GRB 090510 staat niet in README, wiki of docs** op 16eddd1. Claude zag een verouderde kopie (vóór PR #27).
5. **Gemini's "drie niet-coplanaire GRB's volstaan" is intern tegengesproken** (geen bewijs): bij 2–3 bronnen is altijd een rotatie te vinden die alle bronnen op een nodaal vlak legt (20/20), bij 4–5 niet (0/20); telargument 3 vrijheidsgraden vs. 1 voorwaarde per bron. Minimaal vier bronnen voor vorm (a). Ook zijn Gemini's SME-referenties (Kislat & Krawczynski 2015, arXiv:2508.02883) d = 6 / n = 2, niet n = 1.

## Tabel ChatGPT

| nr | bewering | oordeel | bron / locatie | citaat of toelichting |
|---|---|---|---|---|
| CG1 | Heeft README, commitgeschiedenis, notities en harnesscode op 16eddd1 gelezen; testsuite niet opnieuw gedraaid. | **niet te verifiëren** | Procesclaim; niet te toetsen. | Alle concrete details die ChatGPT noemt (CG2, CG7–CG11) kloppen met de tree op 16eddd1 (tree `d0361d10…`). Dat maakt lezen aannemelijk, bewijst het niet. |
| CG2 | README noemt de Bekenstein/ML-verhouding een identiteit waarin c zit, geen toets. | **klopt** | `README.md:126-127` @16eddd1 | "c enters through the Bekenstein bound, so this reproduces an identity; it is not a test of the hypothesis." |
| CG3 | Bisio–D'Ariano–Perinotti geven expliciet een lineaire, anisotrope groepssnelheidscorrectie; de tegengestelde tekens horen bij de automaten A±, niet bij polarisaties; 'Eqs. (43)–(45)'. | **klopt deels** | arXiv:1407.6928v1 (25 jul 2014, enige arXiv-versie), §VI p. 6, vgl. (43), (44); DOI 10.1016/j.aop.2016.02.009 (Annals Phys. 368, 177–190, mei 2016; Crossref) | "depending on the automaton A+(k) or A−(k) in Eq. (7) we obtain corrections to the speed of light with opposite sign. Moreover the correction is not isotropic…". **Vgl. (45) bestaat niet in v1** (laatste genummerde vergelijking in §VI is (44)). De Annals-versie is niet gelezen (paywall) → (45) daar: niet te verifiëren. Let op: de geprinte prefactor in (44) is niet reproduceerbaar (zie sectie ~0.58). |
| CG4 | Bekenstein-argument ('begrensd gebied kan geen oneindige informatie coderen') heeft voorwaarden nodig: eindige energie, entropie-/capaciteitsdefinitie. | **klopt** | Bekenstein, PRD 23, 287 (15 jan 1981), DOI 10.1103/PhysRevD.23.287 (Crossref ✓); APS-abstract (`bekenstein1981_abstract.txt`) | "universal upper bound of magnitude 2πR/ħc to the entropy-to-energy ratio S/E of an arbitrary system of effective radius R" — de grens is op S/E, dus energie is een voorwaarde. |
| CG5 | Margolus–Levitin begrenst evolutie bij vaste eindige energie boven de grondtoestand; geen energie-onafhankelijke universele tik. | **klopt** | Margolus & Levitin, arXiv:quant-ph/9710043, abstract + bewijs (al gelezen in ronde 2: `aireview-round2/pdf_quant-ph_9710043.txt`) | "a strict bound that depends only on E − E0, the system's average energy minus its ground state energy"; "the earliest that S(t) can possibly equal zero is when t = h/4E". |
| CG6 | §8 van `formalisation-note-v0.3.md` bevat nog voorgestelde tekst waarin een eindige invariante snelheid uit het relativiteitsprincipe volgt; markeer als vervangen. | **klopt** | `review/noether/formalisation-note-v0.3.md:568-577` @16eddd1; geen 'superseded'-markering in dat bestand (alleen r. 5 'Supersedes' voor v0.2) | r. 569: "the existence and invariance of that speed rest on the relativity principle, taken as a postulate"; r. 575: "the finite invariant speed follows from the relativity principle, taken as a postulate". Nuance: §8 heet 'PROPOSAL ONLY' (r. 561). Lokaal staat in `noether/formalisation-note-v0.3.1.md:671` al 'the v0.3 proposal is withdrawn' — niet in de repo. |
| CG7 | 'At this stage it can only be falsified' staat in de README en is dubbelzinnig. | **klopt** | `README.md:23`; ook `docs/wiki/Home.md:9` @16eddd1 | "nothing in this project has yet been confirmed by observation; at this stage it can only be falsified, and its open tests are tracked in the issues." (De zin bestaat letterlijk; 'dubbelzinnig' is een oordeel.) |
| CG8 | De committed harness fit E² = M² + v0²k² + b k⁴ (low-k coëfficiënt v0), niet max_k ‖∇_k ω_s‖. | **klopt** | `routeb/dispersion.py:22-25` (docstring), `:243-262` (`fit_e2`), `v0`-property; `docs/o3-harness.md:19` @16eddd1 | "Fit: E^2 = M^2 + v0^2 kappa^2 + b kappa^(n+2) … v0 is the kappa -> 0 limit of the effective speed". `git grep -i 'group velocity'` geeft in README/docs/routeb geen treffer over een maximale groepssnelheid. **De beschrijving 'per-species maximum group velocity test' in Mario's samenvatting (punt 4) komt dus niet overeen met de harness op 16eddd1.** |
| CG9 | `docs/o3-harness.md` zegt dat er nog geen species gedraaid zijn en geen fysische voorspelling is ingevuld. | **klopt** | `docs/o3-harness.md:3` en `:54-55` @16eddd1 | "code only, nothing run on any species"; "No rule and no prediction are filled in." |
| CG10 | De separation-guard in `prereg.py` vergelijkt een absoluut verschil van ratio's; het verdict gebruikt een relatief verschil. | **klopt** | `routeb/prereg.py:287-289` (guard), `:303` (statistiek), `:314` (verdict); `docs/o3-harness.md:72-74` @16eddd1 | Code: `separation = abs(pred["predicted_v0_ratio"] - pred["alternative_v0_ratio"])`, `required = separation_factor * delta`; `stat = abs(va - r*vb) / (0.5*(va + r*vb))`. Docs zelf: "The guard is absolute in the ratio, as specified; it is a first-order match to the relative statistic when the ratios are near 1." |
| CG11 | Tegenvoorbeeld: r = 10, r_alt = 10,05, δ = 0,01, factor 2 → guard passeert (0,05 > 0,02), data = alternatief geeft 2\|10,05−10\|/(10,05+10) ≈ 0,00499 < δ. | **klopt** | Eigen herberekening met de formules van `prereg.py:287-303`: `chatgpt_counterexample.py` / `_output.txt` | Guard: PASSEERT; statistiek (data = alternatief) = 0,004988 ≤ 0,01 → `within_delta`. [eigen] Nuance: het gat bestaat alleen als r ≳ 2 (guard-drempel 2δ absoluut, verdict-drempel ≈ δ·r relatief); voor r ≤ 2 is de guard strenger dan nodig. Voor het gat (10,02; 10,1005] bij r = 10. |
| CG12 | Vasileiou et al. dekken deterministische, polarisatie-onafhankelijke lineaire dispersie; hun kopgrens veronderstelt geen intrinsieke dispersie. | **klopt** | Vasileiou et al., arXiv:1305.3463v1, PRD 87, 122001 (4 jun 2013), Inleiding + abstract | "this dependence is deterministic … the sign of the effect does not depend on the photon polarization"; abstract: "For the subluminal case … and without taking into account any source-intrinsic dispersion, our most stringent limits (at 95% CL) … E_QG,1 > 7.6 times the Planck energy". |
| CG13 | GRB 090510 is al bestudeerd, dus een 'prespecified archival reanalysis', geen ongeziene data. | **klopt** | Abdo et al., Nature 462, 331 (2009); Vasileiou et al. 2013 (zelfde burst, Tab. IV/V); ronde-1-check | Beide publicaties analyseren GRB 090510 (7,6 E_Pl sub PairView; 1,2 E_Pl Nature). |
| CG14 | Golfvector en straalrichting hoeven niet parallel te zijn (zegt het paper expliciet). | **klopt** | arXiv:1407.6928v1, Fig. 2 (bijschrift), p. 6 | "Notice that the three vectors are not parallel and the angles between them depend on k." |
| CG15 | Een uniform getekend hemelgemiddelde van een oneven term middelt weg; één GRB kan niet elke oriëntatie via deze term uitsluiten (eigen inferentie van ChatGPT). | **klopt** | [eigen] `l3_check.py` (xyz is op de eenheidsbol 100% ℓ=3, oneven onder n̂→−n̂); `noether/qca-111-coefficient-check.md` §0 punt 2; `nodal_plane_check_output.txt` | Gemiddelde van een zuiver ℓ=3-patroon over de bol = 0; xyz = 0 op de drie coördinaatvlakken, dus één bron is altijd naar een nodaal vlak te draaien. |
| CG16 | Catalogusrichting wijst naar de bron, voortplanting de andere kant op; de oneven term verandert daardoor van teken; vaste automaatteken ≠ vast vertragingsteken in alle richtingen. | **klopt** | [eigen] `noether/qca-111-coefficient-check.md` §3 en §5; `verification/p1-annals/p1_annals_check.out` (sectie 1: teken wisselt voor (1,1,−1)) | (111) en (1,1,−1) geven tegengesteld teken voor dezelfde automaat. |

## Tabel Claude

| nr | bewering | oordeel | bron / locatie | citaat of toelichting |
|---|---|---|---|---|
| CL1 | Gelezen repo-pagina toont nog oude tekst: status 'Working hypothesis. Open. Falsifiable in intent…', 9 commits, geen vermelding van relativiteitsprincipe, QCA, GRB 090510, pre-registratie. **[repo-beeld]** | **klopt deels** | `README.md:7-11,17` @16eddd1; `git grep -i 'QCA\|pre-regist\|GRB'` in README.md en docs/wiki | Op 16eddd1 begint de README met de nieuwe onderzoeksvraag (r. 7-11, "The numerical value of `c` has not been derived.") → Claude zag een kopie van vóór PR #27 (Claude zegt zelf 'may be a cached copy'). De oude statusregel staat nog wel op r. 17. README/wiki bevatten ook op 16eddd1 géén QCA, GRB 090510 of pre-registratie; alleen `docs/o3-harness.md` noemt pre-registratie → **de P1-correctie (punt 5 in Mario's samenvatting) staat niet in de repo, alleen in lokale notities.** '9 commits': niet te verifiëren (mijn kloon heeft onvolledige historie). |
| CL2 | Claude schreef in ronde 2 geen onderzoeksvraag-zin; die komt van ChatGPT. | **klopt** | `daniel-intuition/round2/answer-chatgpt.md:363` (sha `c8305994…4fbf`); `answer-claude.md`: 0 treffers | "CosmicFirewall investigates whether a specified dynamics of locally interacting quantum information can produce…" staat alleen in ChatGPT's antwoord. |
| CL3 | Het n=1-resultaat klopt, 'ik heb het tegen het paper gecheckt': c∓(k) ≈ 1 ± 3kₓk_yk_z/\|k\|², op de diagonaal 1 ± k/√3. | **klopt deels** | arXiv:1407.6928v1, vgl. (44), p. 6; Emmy `noether/qca-111-coefficient-check.md` §4; `verification/p1-annals/p1_annals_check.out` §3, §6 | Citaat van (44) is letterlijk correct ("c∓(k) ≈ 1 ± 3 kxkykz/\|k\|² ≈ 1 ± (1/√3)k"); n=1, anisotroop, nul op assen ✓. Maar de **prefactor** reproduceert niet: afgeleid 1/9 per \|k\| langs (111), geprint 1/√3 → factor 3√3. Claude controleerde dus tegen de geprinte formule, niet tegen een afleiding. |
| CL4 | De Pavia-resultaten zijn vrij-veld. | **klopt** | arXiv:1407.6928v1, Conclusies, p. 7 | "we derive a complete theoretical framework of the free quantum radiation field at the Planck scale" |
| CL5 | Het teken hangt aan de keuze tussen twee automaten A+ en A−, die tegengestelde correcties geven. | **klopt** | arXiv:1407.6928v1, p. 6 (onder (44)) | "depending on the automaton A+(k) of A−(k) in Eq. (7) we obtain corrections to the speed of light with opposite sign" (let op: labels A± zijn verwisseld t.o.v. arXiv:1306.1934v2, Emmy §1.1). |
| CL6 | Vrije parameters: één discreet (teken) en drie continue (oriëntatie). | **klopt** | [eigen] SO(3) heeft 3 vrijheidsgraden; teken A± | Opmerking: de roosterschaal a/ℓ_P is een extra vrije parameter (ξ₁ ∝ a/ℓ_P; Emmy §5–6) die Claude niet meetelt. |
| CL7 | kₓk_yk_z verdwijnt op alle drie de coördinaatvlakken, niet alleen op de assen. | **klopt** | Emmy `noether/qca-111-coefficient-check.md` §0 punt 2 en §3 | "Both vanish exactly along (100) and (110) (any direction with a zero component)." |
| CL8 | De xyz-factor is een zuiver ℓ=3-patroon op de hemel, met tegengesteld teken voor antipodale bronnen. | **klopt** | [eigen] `l3_check.py`/`l3_check_output.txt` | Projectie op Y_lm (ℓ=0…6): 1,000000000000 van het vermogen in ℓ=3; xyz(−n̂) = −xyz(n̂). |
| CL9 | Voor GRB 090510 verschillen de limieten 'met meer dan een factor tien tussen methoden' (Vasileiou Tab. IV); Tab. IV vs Tab. V = zonder/met intrinsieke lags. | **klopt deels** | Vasileiou 2013 Tab. IV en V (arXiv:1305.3463v1), `verification/vasileiou_tables_output.txt` | Superluminaal 95%: PairView 0,56, SMM 0,57, Likelihood 11 (×20 spreiding). Subluminaal: 7,6 / 5,9 / 5,2 (<×1,5). Sub vs sup (PairView) 7,6 vs 0,56 = ×13,6. Tab. IV: "These limits do not take into account any GRB-intrinsic spectral evolution." Zin is dubbelzinnig; waar voor sup-methoden en voor sub/sup. |
| CL10 | 'Op de diagonaal is de coëfficiënt ongeveer 0,58.' | **klopt deels** | Zie sectie '~0.58 vs 1/9 vs 0.192' | 0,5774 = 1/√3 = geprinte (44) op (111) (**bevestigd**). Als modelcoëfficiënt **klopt niet**: juist 1/9 = 0,111 (a = ℓ_P) of 1/(3√3) = 0,192 (a = √3 ℓ_P) in ξ₁-conventie. Bovendien is 0,58 per \|k\| (rooster-k), niet per E/E_Pl. |
| CL11 | 'Huidige limieten vereisen een effectieve coëfficiënt van ongeveer 0,1 tot 0,2 of lager.' | **klopt deels** | LHAASO PRL 133, 071501 (arXiv:2402.06009v3) Tab. I, p. 6; Vasileiou Tab. IV/V; Piran & Ofengeim; zie sectie | Komt overeen met enkele echte grenzen in ξ₁ = E_Pl/E_QG,1: LHAASO \|η₁\| = 0,11–0,20; Vasileiou Tab. IV 95% sub 0,13/0,17/0,19 en sup-Likelihood 0,09; P&O 0,16–0,17. Maar niet voor alle cellen: Tab. IV sup PairView/SMM 1,79/1,75 en Tab. V (intrinsiek) sub 0,56 / sup 0,31. |
| CL12 | Gevolg: 'het model overleeft alleen als elke sterke burst bij een nodaal vlak ligt.' | **klopt deels** | [eigen] zie sectie | Volgt uit 0,58 vs 0,1–0,2; met de herberekende coëfficiënt (0,111 of 0,192) zit de diagonaal ongeveer op de grenzen (model/grens ≈ 0,5–2 voor de sterkste cellen), niet 3–6× erboven. Kwalitatief (sterkste effect dicht bij (111), nul op nodale vlakken) klopt; het kwantitatieve gat komt van de geprinte prefactor. |
| CL13 | Collins e.a. 2004: species-fine-tuningprobleem; de Pavia-resultaten raken dit niet. | **klopt** | Collins et al., PRL 93, 191301 / arXiv:gr-qc/0403053v4 (30 okt 2004); zie sectie Collins | "different fields have different values of c, with fractional differences around 0.1% to 10%" |

## Tabel Gemini

| nr | bewering | oordeel | bron / locatie | citaat of toelichting |
|---|---|---|---|---|
| GM1 | Kon de repo op 16eddd1 niet zien; oordeelt op de samenvatting van zes punten. | **klopt** | Eigen 'Scope Note' van Gemini | Alle repo-gerelateerde uitspraken van Gemini berusten op de samenvatting. Twee punten daarin wijken af van de repo op 16eddd1: (a) 'per-species max group velocity test' ↔ harness meet v0 (CG8); (b) P1-correctie/GRB 090510 ↔ niet in README/wiki/docs (CL1). |
| GM2 | 1306.1934: Weyl-dispersie 3D BCC is cos ω = cos kx cos ky cos kz ∓ sin kx sin ky sin kz. | **klopt deels** | D'Ariano & Perinotti, arXiv:1306.1934v2 (28 dec 2014; PRA 90, 062106); Emmy §1.1 | Paper: ω = arccos(c_x c_y c_z ∓ s_x s_y s_z) met c_α = cos(k_α/√3). Gemini laat de 1/√3 in het argument weg (die schaling zit juist in de omrekening naar 0,111 vs 0,192). |
| GM3 | Taylor: ω ≈ \|k\|(1 ± kxkykz/\|k\|²); v_g − c ∝ ± kxkykz/\|k\|². | **klopt deels** | [eigen] `p1_annals_check.out` §1–3; Emmy §3 tabel | Klopt voor het Weyl-automaat in de normalisatie cos(κ_α) (κ = k/√3): fasecoëfficiënt ∓κxκyκz/\|κ\|². Voor het foton (ω = 2ω_W(k/2)) is de fasecorrectie de helft en de groepscorrectie 2× de fase; vorm ∝ kxkykz/\|k\|² blijft. |
| GM4 | Correctie is lineair in \|k\| (n=1), oneven, ℓ=3 octupolair, nul langs (100), maximaal langs lichaamsdiagonalen (111), niet-birefringent voor het composiet-foton. | **klopt** | [eigen] `l3_check_output.txt`; Emmy §3; arXiv:1407.6928v1 vgl. (42)–(43) | Beide eigenwaarden e^{∓i2\|n_{k/2}\|t} geven dezelfde \|ω\|; het paper gebruikt het woord birefringentie niet. |
| GM5 | 1407.6928 staat in Ann. Phys. 368, 177 (2016). | **klopt** | Crossref 10.1016/j.aop.2016.02.009: Annals of Physics 368, 177–190, issued 2016-05; titel 'Quantum cellular automaton theory of light' |  |
| GM6 | Collins e.a. 2004 (uit het hoofd): loops tot de rooster-Brillouinzone induceren generiek dimensie-4 LV-operatoren (Δc/c ~ g² ~ 10⁻²) tenzij beschermd door een exacte symmetrie. | **klopt deels** | Collins et al., arXiv:gr-qc/0403053v4, abstract; p. 1–3; Appendix p. 3–4 | Kern klopt; 'lattice Brillouin zone' staat niet in het paper (zie sectie Collins). Bovendien geldt het voor *interacterende* QFT's, niet voor het vrije-veld Pavia-foton. |
| GM7 | GRB 090510 ligt op RA 333,55°, Dec −26,60°, z = 0,903. | **klopt** | Swift BAT, GCN Circ. 9337 (10 mei 2009); Swift XRT, GCN 9331; Vasileiou Tab. I | BAT (9337): "RA, Dec = 333.552, -26.598 deg"; XRT (9331): "RA, Dec 333.55195, -26.58345"; Vasileiou Tab. I: z = 0.903 ± 0.003. Dec −26,60 is BAT-precisie; XRT/UVOT geven −26,583. |
| GM8 | max\|nₓn_yn_z\| = 3^(−3/2) ≈ 0,19245 langs (111). | **klopt** | [eigen] AM–GM; Emmy §3 | Gelijk aan Emmy's ξ₁(111) voor a = √3 ℓ_P. |
| GM9 | Vasileiou: vier GRB's (090510 + 080916C, 090902B, 090926A), arXiv:1305.3463, PRD 87, 122001. | **klopt** | Vasileiou Tab. I; Crossref 10.1103/PhysRevD.87.122001 (4 jun 2013) | z: 4,35 / 0,903 / 1,822 / 2,1071. |
| GM10 | LHAASO GRB 221009A: doi:10.1103/PhysRevLett.133.071501. | **klopt** | Crossref (PRL 133(7), 071501, 15 aug 2024); arXiv:2402.06009v3 | Zie ronde-1 sectie B. |
| GM11 | Kislat & Krawczynski 2015, PRD 92, 045016, arXiv:1505.02669: SME-grenzen voor een ℓ=3-kubische tensor. | **klopt deels** | Crossref 10.1103/PhysRevD.92.045016 (14 aug 2015); arXiv:1505.02669v2 abstract | Referentie bestaat en metadata kloppen. Inhoud: "constraints on all 25 real coefficients describing anisotropic non-birefringent Lorentz invariance violation at mass dimension d=6" — dat is n = 2 (kwadratisch); de Pavia-term is n = 1 (d = 5). Niet direct toepasbaar. |
| GM12 | arXiv:2508.02883 (SME-ℓ=3-grenzen). | **klopt deels** | arXiv:2508.02883v1 (4 aug 2025; Guerrero, Campoy-Ordaz, Potting); geen journal-ref | Titel "Bounding anisotropic Lorentz Invariance Violation from measurements of the effective energy scale of quantum gravity"; abstract: "existing bounds on the quadratic case (n=2) … c^(6)_(I)jm". Bestaat; n = 2, niet n = 1. |
| GM13 | Aarde/CMB-snelheid ≈ 370 km/s ≈ 1,23×10⁻³ c; boost-correctie negligeerbaar op leidende orde. | **niet te verifiëren** | [eigen] 370/299 792,458 = 1,234×10⁻³ | Rekenkundig juist; bron voor de 370 km/s niet geopend (Planck 2018 I-abstract noemt de dipool niet). |
| GM14 | Twee niet-isomorfe automaten A+/A−; k̂ → −k̂ keert het teken van nₓn_yn_z om; SO(3)-integraal bemonstert beide tekens gelijk. | **klopt** | arXiv:1407.6928v1 p. 6; [eigen] oneven functie |  |
| GM15 | Faseversus groepssnelheid: v_p = c(1+ζk/k_Pl) maar v_g = c(1+2ζk/k_Pl) (factor-2-valkuil). | **klopt** | Vasileiou eq. (1)–(2) p. 3; LHAASO eq. (1)–(2) | Eq. (2): "u_ph(E) = ∂E/∂p ≃ c × [1 − s± (n+1)/2 (E/E_QG)^n]" → n=1: factor 1 op E/E_QG voor E² = p²c²[1 − s E/E_QG]. Zelfde conventie: ξ₁ = E_Pl/E_QG,1 (LHAASO eq. (4): η₁ = s E_Pl/E_QG,1). |
| GM16 | D'Ariano & Perinotti: c = ℓ₀/(√3τ₀) (of ℓ₀/τ₀); ℓ_Pl-normalisatie verschuift E_QG,1 met √3 of √2. | **klopt deels** | arXiv:1306.1934v2 p. 8–9 (via `AI_REVIEW_REF_CHECK_ROUND2.md` deel B) | "c = a/(√d t_P) … a = √d l_P"; "l_P as half of the side of the conventional BCC cell". √3 voor d = 3 ✓; √2 hoort bij d = 2, niet bij BCC 3D. |
| GM17 | Jacob–Piran-factor κ₁(z) = ∫(1+z′)dz′/h(z′); κ₁ ≈ 1,03 voor GRB 090510 in Vasileiou. | **klopt** | Vasileiou eq. (4) en Tab. I; ref. [37] = Jacob & Piran, JCAP 1, 31 (2008), arXiv:0712.2170 | Tab. I: GRB 090510, z 0,903, κ₁ 1,03, κ₂ 1,50. |
| GM18 | \|nₓn_yn_z\|max ≈ 0,192 verlaagt het effect tot ~5,2 E_Pl langs (111), 'precies op het slagveld' tussen Fermi (7,6) en LHAASO (10); 7,6 × 0,192 'op het scherp van de snede van O(1) E_Pl'. | **klopt deels** | [eigen] `xi_conversion_output.txt`; Vasileiou Tab. IV; LHAASO Tab. I | 1/0,19245 = 5,196 E_Pl en 7,6×0,19245 = 1,46: rekenkundig juist, voor a = √3 ℓ_P. 5,2 ligt *onder* 7,6 (Fermi PairView), 5,9 (SMM) en LHAASO sub 8,2–9,0, niet ertussen: bij een bron exact op (111) en passend teken is die cel overschreden (5,2 Likelihood: gelijk binnen afronding). LHAASO's '>10' is het abstractgetal zonder teken; tabel sub 8,2–9,0. |
| GM19 | Niemand in de QCA-literatuur heeft een rigoureuze multi-bron, SO(3)-gemarginaliseerde uitsluitingsanalyse van de Bisio–D'Ariano–Perinotti-term met Fermi+LHAASO gepubliceerd ('voor zover ik weet'). | **niet te verifiëren** | Negatieve claim. INSPIRE: 41 citerende records van 1407.6928 (recid 1308126), geen titel over GRB/time-of-flight; zoekopdracht QCA/quantum walk + GRB/ToF + Lorentz: 0 treffers (`insp_*.json`) | Zwak indirect bewijs, geen bewijs. |
| GM20 | Drie niet-coplanaire GRB's kunnen niet allemaal op kubische nodale vlakken liggen zonder sterke geometrische straf (Protocol B). | **klopt niet** | [intern, geen bewijs] Emmy `noether/nodal_plane_check.py`; herdraaid door mij: `nodal_plane_check_output.txt` | Tegengesproken door interne numerieke check (geen literatuurbron, geen bewijs): N=2: 20/20, N=3: 20/20 willekeurige bronsets zijn zó te roteren dat alle xyz-producten < 1e-8; N=4: 0/20, N=5: 0/20. Telargument: SO(3) heeft 3 vrijheidsgraden, elke bron op een nodaal vlak is 1 voorwaarde. Vier of meer bronnen zijn nodig, niet drie. Beperking: random-start least squares, geen strikt bewijs voor N ≥ 4. |
| GM21 | Fermi-LAT-grenzen verschillen tussen sub- en superluminaal door intrinsieke spectrale-lag-priors (Vasileiou); pas de asymmetrische tweezijdige grens toe. | **klopt deels** | Vasileiou Tab. IV vs V; `AI_REVIEW_REF_CHECK.md` punt C | Asymmetrie is er (sub 7,6 vs sup 0,56 voor PairView), maar de auteurs noemen enkele zeer sterke cellen 'spuriously strong' door intrinsieke evolutie; de verklaring 'priors' is te kort door de bocht. |

## Sectie "~0.58 vs 1/9 vs 0.192"

**Claude (answer-claude.md r. 11 en r. 47):** "the expansion is c∓(k) ≈ 1 ± 3kₓk_yk_z/|k|², which becomes 1 ± k/√3 on the diagonal" en "On the diagonal the coefficient is about 0.58, while current limits require an effective coefficient of roughly 0.1 to 0.2 or less."

### 1. Reconstructie van 0,58 (bevestigd)

- Geprint in arXiv:1407.6928v1, vgl. (44), p. 6: *"c∓(k) ≈ 1 ± 3 kₓk_yk_z/|k|² ≈ 1 ± (1/√3) k"*, verkregen "by computing the modulus of the group velocity and power expanding in k" met de aanname kₓ = k_y = k_z = k/√3.
- Controle: 3·(k/√3)³/k² = 3k/(3√3) = k/√3, dus **0,57735 = 1/√3 rechtstreeks uit de geprinte (44)**. Claude citeert dezelfde twee vormen; er is geen andere conventie nodig. (ChatGPT noemt geen getal en zegt de (111)-coëfficiënt niet gevalideerd te hebben; Gemini gebruikt alleen |nₓn_yn_z|max = 0,19245 zonder prefactor.)
- Dit getal is **per |k|** in de dimensieloze rooster-k van het paper (stap = 1), niet per E/E_Pl. Om het met een ξ₁ te vergelijken is een aanname nodig: |k| = (a/ℓ_P)(E/E_Pl) (Emmy §5). Claude's vergelijking met limieten van 0,1–0,2 veronderstelt dus impliciet a = ℓ_P en |k| ≡ E/E_Pl.

### 2. Waarom (44) niet het model is

Emmy (`noether/qca-111-coefficient-check.md` §3–4) en mijn eerdere controle (`verification/p1-annals/p1_annals_check.out`, sympy + mpmath 50 cijfers) geven uit vgl. (43) *ω(k) = 2|n_(k/2)|*: ω = |k|/√3 · (1 ∓ n̂ₓn̂_yn̂_z|k|/(2√3)), groepssnelheid v_g/v₀ − 1 = ∓n̂ₓn̂_yn̂_z|k|/√3; langs (111) **∓1/9 = ∓0,1111 per |k|**. Geprint/afgeleid = **3√3 = 5,196** voor élke richting (zelfde vorm); in de normalisatie ω ≃ |k| (zoals het paper na (43) stelt) precies **3**. Geen enkele gescande conventie (Weyl/foton, fase/groep, k vs k/√3) geeft 1. De gepubliceerde Annals-versie is **niet gelezen** (paywall): die kan (44) gecorrigeerd hebben. Open punt van Emmy: spreiding van de constituent-impulsen kan ω op dezelfde orde veranderen (niet gecheckt).

### 3. Omrekening naar ξ₁ (v_g/c = 1 − s ξ₁ E/E_Pl)

Conventie gecontroleerd: Vasileiou eq. (2) en LHAASO eq. (2) geven *u(E) ≃ c[1 − s (n+1)/2 (E/E_QG,n)ⁿ]*, dus voor n = 1 is **ξ₁ = E_Pl/E_QG,1** (LHAASO eq. (4): η₁ = s E_Pl/E_QG,1); zelfde conventie als Emmy §5. [eigen] `xi_conversion.py`:

| modelwaarde langs (111), in ξ₁ | a = ℓ_P | a = √3 ℓ_P |
|---|---|---|
| juist: (a/ℓ_P)·(1/9) | **0,1111** | **0,19245** (= 1/(3√3)) |
| geprint (44): (a/ℓ_P)·(1/√3) | **0,5774** (= Claude's 0,58) | 1,0000 |

(Met |k| = (a/ℓ_P)·E/E_Pl; per |k| is de juiste coëfficiënt 1/9 en de geprinte 1/√3. Maximum over richtingen op de lichaamsdiagonalen, 0 op de drie coördinaatvlakken.)

### 4. Grenzen omgerekend naar ξ₁ = 1/(E_QG,1/E_Pl), 95%

| grens (bron) | E_QG,1/E_Pl | ξ₁-grens | juist, a=ℓ_P (0,111) | juist, a=√3ℓ_P (0,192) | geprint (0,577) |
|---|---|---|---|---|---|
| Vasileiou Tab. IV, 090510, sub, PairView | 7,6 | 0,132 | onder | **boven** | boven |
| idem, sub, SMM | 5,9 | 0,169 | onder | **boven** | boven |
| idem, sub, Likelihood | 5,2 | 0,192 | onder | gelijk (afronding) | boven |
| idem, sup, PairView | 0,56 | 1,79 | onder | onder | onder |
| idem, sup, SMM | 0,57 | 1,75 | onder | onder | onder |
| idem, sup, Likelihood | 11 | 0,091 | **boven** | boven | boven |
| Vasileiou Tab. V (intrinsiek), 090510, sub | 1,8 | 0,556 | onder | onder | boven |
| idem, sup | 3,2 | 0,312 | onder | onder | boven |
| LHAASO Tab. I sub CCF (0,6×10²⁰ GeV) | 4,9 | 0,20 | onder | onder | boven |
| LHAASO sub ML-MINOS (1,0×10²⁰) | 8,2 | 0,12 | onder | **boven** | boven |
| LHAASO sub ML-calibrated (1,1×10²⁰) | 9,0 | 0,11 | gelijk (afronding) | boven | boven |
| LHAASO sup CCF (0,7×10²⁰) | 5,7 | 0,17 | onder | **boven** | boven |
| LHAASO sup ML-MINOS (1,1×10²⁰) | 9,0 | 0,11 | gelijk (afronding) | boven | boven |
| LHAASO sup ML-calibrated (1,0×10²⁰) | 8,2 | 0,12 | onder | **boven** | boven |
| Piran & Ofengeim sub / sup (publieke LHAASO-data) | 5,9 / 6,2 | 0,169 / 0,161 | onder | boven | boven |

"boven" = |ξ₁| voor een bron *exact* op (111), met het passende teken, overschrijdt de ξ₁-grens van die cel (dus zou in die cel worden uitgesloten); "onder" = niet uitgesloten. Voorwaarden: tekenkeuze A+/A− passend bij sub/sup (A+ is sub voor n̂ₓn̂_yn̂_z > 0, Emmy §5), een bron exact op de diagonaal, a/ℓ_P als gekozen, de cel-aannames van de bron (Tab. IV zonder, Tab. V met intrinsieke lags). LHAASO Tab. I in η₁ direct: sub-UL 0,20 / 0,12 / 0,11, sup-|LL| 0,18 / 0,11 / 0,12 (Tab. I, arXiv:2402.06009v3 p. 6; E_Pl = 1,22×10¹⁹ GeV). Bronwaarden ronde 1: `AI_REVIEW_REF_CHECK.md` punt B/C; `verification/vasileiou_tables_output.txt`.

### 5. Conclusie

- **"Grenzen ~0,1–0,2"**: klopt deels. Het is de orde van de sterkste 95%-cellen (LHAASO, Vasileiou Tab. IV sub, P&O), in ξ₁ = E_Pl/E_QG,1; sup-PairView/SMM en de conservatieve Tab. V zijn veel zwakker. Claude noemt geen bron.
- **Eerlijk getal voor de diagonaal** is ξ₁(111) = (a/ℓ_P)/9, dus ≈ 0,11–0,19 voor a/ℓ_P ∈ [1, √3]: **dezelfde orde als de grenzen**, geen factor 3–6 erboven. Gemini's "op het scherp van de snede" past hierbij beter dan Claude's "alleen bij nodale vlakken".
- Dat laat de conclusie "orientatiescan is de waardevolle stap" (Claude, ChatGPT, Gemini) intact, maar de conclusie "zonder nodale vlakken is het model al uitgesloten" hangt (i) aan een prefactor die niet reproduceerbaar is, (ii) aan de vrije a/ℓ_P, (iii) aan de keuze van de grenscel. Dat moet in de tekst staan.
- Niet gecheckt/blijvend open: Annals-versie van (44); invloed van de constituent-impulsspreiding (Emmy); of a/ℓ_P = 1 met tijdstap t_P/√3 een zinvolle keuze is (Emmy §5).

## Sectie Collins e.a. 2004

**Verwijzing (geverifieerd).** Collins, Perez, Sudarsky, Urrutia, Vucetich, "Lorentz Invariance and Quantum Gravity: An Additional Fine-Tuning Problem?", *Phys. Rev. Lett.* **93**(19), 191301, 5 nov 2004, DOI 10.1103/PhysRevLett.93.191301 (Crossref `crossref_10.1103_physrevlett.93.191301.json`, titel/volume/nummer/artikelnummer/datum/vijf auteurs ✓). arXiv:gr-qc/0403053 (v1 12 mrt 2004; **v4 30 okt 2004** gelezen; arXiv-record: journal-ref Phys.Rev.Lett.93:191301,2004, zelfde DOI). Het staat al in `references.bib` als `collins2004` (ongewijzigd correct; titel arXiv met kleine letters, PRL met hoofdletters). De verwachte referentie uit de opdracht klopt volledig.

**Wat het paper letterlijk zegt (arXiv v4; paginanummers van de PDF).**
- Abstract (p. 1): *"Here, we explain that combining known elementary particle interactions with a Planck-scale preferred frame gives rise to Lorentz violation at the percent level, some 20 orders of magnitude higher than earlier estimates, unless the bare parameters of the theory are unnaturally strongly fine-tuned."*
- Dimensie 4 en geen E/E_P-onderdrukking (p. 1–2): *"the dominant contributions correspond to operators of dimension 4 (or less) in the Lagrangian. … If the microscopic theory violates Lorentz invariance at the Planck scale, then generically we also get Lorentz violation at low energies without any suppression by powers of E/EP; for some details, see the Appendix."* En: *"there are effects that are only suppressed by two powers of known standard-model couplings, effects that change the value of c in the dispersion relation (1)."*
- Per soort (p. 2): *"The known, widely different, couplings of different elementary fields imply that different fields have different values of c, with fractional differences around 0.1% to 10%."* Dit is dus energie-onafhankelijk (verandert c zelf), per soort verschillend; het paper vergelijkt dit met de E/E_P- en (E/E_P)²-effecten van vrije-veldberekeningen (*"Lorentz violating corrections … suppressed by one or two powers of E/EP"*), dus inderdaad: dimensie-4 domineert in de zin van macht-tellen, ongeacht of de n=1-term anisotroop is.
- Aannames/regularisatie (p. 1–3): de afleiding vereist *interacterende* velden (zelfenergie, Fig. 1): *"Interactions of quantum fields require an unrestricted integral over the momenta of the virtual particles up to the highest momenta allowed in the theory."* De afsnijding is **Lorentz-schendend in Minkowski-ruimte**: *"Conventional treatments of effective field theory assume a Lorentz invariant cutoff for ultra-violet divergences; this cutoff is either dimensional regularization or a cutoff on momenta in Euclidean space. In contrast, we examine the effect of a effective cutoff in Minkowski space, as provided by a putative granularity of real space-time."* Appendix (p. 3–4): *"Note that a cutoff provided by preferred frame granularity is Lorentz-violating. As a simple illustration we modify the usual free-fermion propagator … by a factor of a smooth function f(|k|/Λ) that obeys f(0) = 1 and f(∞) = 0, with a cutoff parameter Λ."* Resultaat: *"the corresponding Lorentz violation is of order the square of the coupling independently of Λ. The exact value depends on the details of the Planck-scale free propagator, of course."* Voorbehoud: *"in the absence of some special cancellation."* Het paper noemt de ξ-grootheid (∂²Π/∂(p⁰)² + ∂²Π/∂(p¹)² bij p = 0) en: *"the speed of light parameter c is modified by a factor 1 + ξ/4 + O(ξ²)."* Eén veld: te absorberen in de metriek; *"there are many fields in the standard model that differ by the sizes of their couplings. Hence renormalization of the metric tensor cannot remove all leading-power Lorentz violation."*
- Uitweg (p. 3): *"One mechanism is to have a custodial symmetry that is sufficient to prohibit Lorentz-violating dimension 4 terms, without itself being the full Lorentz group. But such a symmetry does not appear to be known."*
- Reikwijdte (p. 3): *"Given a specific form of space-time granularity, accurate quantitative predictions could be obtained, with the use of renormalization-group methods etc."*

**Niet behandeld in het paper (expliciet):** exacte roosterafsnijding of Brillouinzone (alleen "granularity" en een gladde, geparametriseerde Lorentz-schendende regulator f(|k|/Λ)); hypercubische symmetrie of anisotropie (ξ is met p⁰ en één spatiële richting p¹ gedefinieerd); QCA's of vrije-veldmodellen (het argument vereist interacties; vrije-veldtermen komen alleen als "tree-approximation" voor); sterkte van de interactie in de Pavia-QCA's. Het paper trekt geen conclusie over een specifieke n=1-anisotrope term, alleen over dimensie-4 operatoren die niet door E/E_P onderdrukt worden.

**Toets van de beschrijvingen.**
- **Gemini (GM6, "cited from memory")**: kern klopt (dimensie-4, geen E/E_P-onderdrukking, Δc/c ~ g² ≈ 10⁻² op percent-niveau, tenzij bescherming of fine-tuning). **Afwijkingen:** (i) "virtual loop integrals up to the lattice Brillouin zone" staat niet in het paper (zie boven); (ii) het paper zegt "custodial symmetry … not known", niet "exact symmetry" als algemene uitweg; (iii) het argument geldt voor interacterende QFT's, niet voor het vrije-veld Pavia-foton. Oordeel: **klopt deels**.
- **Claude (CL13)**: "species fine-tuning problem (Collins et al. 2004) untouched; Pavia results are free-field": **klopt** (Collins: "different fields have different values of c"; 1407.6928: "free quantum radiation field").
- Emmy's vragen: (1) loop-correcties wekken dimensie-4, energie-onafhankelijke, per-soort Δc/c op die de E/E_P-termen domineren: **ja** (citaten boven); (2) aannames: interacterende QFT met koppelingen g, Lorentz-schendende regulator in Minkowski-ruimte (geen dim.reg./Euclidische cutoff), "absence of some special cancellation", meerdere velden met verschillende koppelingen; (3) exacte roosterafsnijding: **niet behandeld**.

## Repo-claims voor Grace/Edsger om na te gaan

Ik oordeel alleen over de beschrijving; er is niets gefixt.

1. **Guard absoluut vs relatief** (`routeb/prereg.py:287-289` vs `:303,:314`; CG10/CG11): arithmetisch klopt ChatGPT's tegenvoorbeeld. Mijn aanvulling [eigen]: het gat bestaat voor voorspelde ratio's r ≳ 2; voor r ≤ 2 is de absolute guard strenger dan het verdict. `docs/o3-harness.md:72-74` zegt zelf "first-order match … when the ratios are near 1". Te beslissen: vereisen dat de separatie in de eigenlijke statistiek wordt getoetst, inclusief beide species' numerieke onzekerheid; plus negatieve end-to-end-controle die dit geval vangt.
2. **Observabele:** de harness fit v0 (k → 0) uit E² = M² + v0²k² + b k⁴ (`routeb/dispersion.py:22-25`, `:243-262`), niet max_k ‖∇_k ω_s‖ (CG8). Mario's samenvatting en daarmee de oordelen van Claude/Gemini over "maximum group velocity test" slaan op een ander ding dan de code. De naam in README/docs moet op de code of de code op de naam.
3. **§8 van `review/noether/formalisation-note-v0.3.md`** (r. 568-577) draagt nog de voorgestelde tekst "finite invariant speed follows from the relativity principle, taken as a postulate"; geen 'superseded'-markering in dat bestand op 16eddd1 (CG6). Lokaal is dit in v0.3.1 al ingetrokken, maar dat staat niet in de repo.
4. **P1-correctie (n=1, GRB 090510) staat niet in README/wiki/docs** op 16eddd1 (CL1); samenvattingspunt 5 beschrijft lokale notities. Bij een externe lezer verschijnt het dus niet.
5. **README `:23`** "at this stage it can only be falsified" en `:17` "Falsifiable in intent" bestaan nog (CG7); Claude en Gemini vinden die zin onduidelijk naast N1 (`README.md:72`). Knuth's voorstel is bedoeld voor dit punt; ik toets alleen dat de zinnen er staan.
6. **Niet door mij getest:** de 157 tests (Mario meldt ze geslaagd), commit-/branchstand van `main` en `research-live` op de remote. ChatGPT zegt de tests niet te hebben gedraaid.

## Beweringen die op een verkeerd beeld van de repo berusten [repo-beeld]

- **Claude (CL1)**: oude kopie (vóór PR #27); "9 commits" niet te toetsen. Gevolg: zijn "novelty/N1/…"-punten zijn op de samenvatting gebaseerd, niet op de repo.
- **Gemini (GM1)**: geen toegang tot de repo; alle punten over "157 tests", "per-species max group velocity" en N1/"only falsifiable" rusten op de samenvatting. De samenvatting beschrijft de harness als maximale-groepssnelheidstoets; de code meet v0.
- **Beide (CL/GM)**: de P1-correctie wordt als onderdeel van de repo-wijzigingen gepresenteerd; dat is ze niet.

## Bewust niet getoetst (mening/advies, geen feit)

N1 vs "only falsifiable" (Claude/Gemini/ChatGPT), "157 tests = software-verificatie", "coherent causal order is undefined", Bekenstein-premisse behouden of niet, interacties/PPN, nieuwe tests (composiet-vs-fundamenteel, IR-universaliteit, lichtkegelcontrole, wavepacket-estimator), 'next step'-adviezen, en de claim dat Gemini en Claude hun eerdere ronde-1/2-verwachting (n=2) corrigeren.

## Niet gelezen / beperkingen

- Annals of Physics 368, 177 (2016) volledige tekst en eventuele erratum (paywall); (44) en het bestaan van (45) in die versie: niet te verifiëren.
- PRD 87, 122001 en PRL 133, 071501 gepubliceerde tabellen (paywall); gelezen: arXiv v1 (Vasileiou) en arXiv v3 (LHAASO), cijfers door LHAASO's eigen citaat van Vasileiou bevestigd (ronde 1).
- Bekenstein 1981 en Margolus–Levitin: alleen abstract/kernpassages, niet het hele bewijs.
- Nodale-vlakcheck: random-start least squares (Emmy), geen wiskundig bewijs voor N ≥ 4; alleen het telargument.
- CMB-snelheid (Gemini): bron niet geopend.

## Nieuwe bibtex-entries (gecontroleerd; niet in `curie/references.bib`, bib niet gewijzigd)

`references.bib` (sha256 `1a9f0d37…16e9`, 93 entries) bevat al `collins2004`, `vasileiou2013`, `lhaaso2024liv`, `bekenstein1981`, Margolus–Levitin, `bisio…` (Annals), `kostelecky2013grb`. Ontbrekend:

```bibtex
% Verified 2026-12-05: Crossref 10.1103/PhysRevD.92.045016 + arXiv:1505.02669v2 abstract.
% Note: d=6 (n=2), 25 non-birefringent anisotropic SME coefficients from Fermi-LAT AGN; NOT an n=1 constraint.
@article{kislat2015,
  author        = {Kislat, Fabian and Krawczynski, Henric},
  title         = {Search for anisotropic {Lorentz} invariance violation with $\gamma$-rays},
  journal       = {Physical Review D},
  year          = {2015},
  volume        = {92},
  number        = {4},
  pages         = {045016},
  doi           = {10.1103/PhysRevD.92.045016},
  eprint        = {1505.02669},
  archivePrefix = {arXiv}
}

% Verified 2026-12-05: arXiv API (v1, 4 Aug 2025); no journal reference or DOI in the arXiv record, not in Crossref.
% Note: n=2 (c^(6)_(I)jm); not applicable to an n=1 term without translation.
@misc{guerrero2025sme,
  author        = {Guerrero, Merce and Campoy-Ordaz, Anna and Potting, Robertus},
  title         = {Bounding anisotropic {Lorentz} Invariance Violation from measurements of the effective energy scale of quantum gravity},
  year          = {2025},
  eprint        = {2508.02883},
  archivePrefix = {arXiv},
  note          = {arXiv:2508.02883v1, 4 Aug 2025; no journal reference in the arXiv record}
}

% Verified 2026-12-05: GCN Circular text read (gcn.gsfc.nasa.gov/gcn3/9331.gcn3). Swift XRT position of GRB 090510:
% RA, Dec = 333.55195, -26.58345 (J2000). BAT ground position in GCN 9337: 333.552, -26.598.
@misc{gcn9331,
  author        = {Hoversten, E. A. and others},
  title         = {{GRB} 090510: Swift detection of a short hard burst},
  howpublished  = {GCN Circular 9331},
  year          = {2009},
  month         = may,
  url           = {https://gcn.gsfc.nasa.gov/gcn3/9331.gcn3}
}
```

Optioneel (alleen als de positie in een tekst wordt gebruikt): GCN 9337 (Ukwatta e.a., "GRB 090510: Swift-BAT refined analysis", 10 mei 2009).

---
## Correctie 2026-12-05 23:10 (Marie Curie)
De regel "Annals of Physics-versie van 1407.6928: niet gelezen … vgl. (45) bestaat niet in arXiv v1" is achterhaald. Zie `verification/p1-annals/REPORT.md` (sha ee3148d1…fc60): de Annals-versie (Ann. Phys. 2016, 10.1016/j.aop.2016.02.009) is gelezen via wordpress.qubit.it. Vgl. (45) in Annals = vgl. (44) in arXiv:1407.6928v1, ongewijzigd en niet gecorrigeerd. ChatGPT's "(45)" klopt dus voor de Annals-nummering. Kanttekening: de pdf is niet vergeleken met de pdf van de uitgever.
