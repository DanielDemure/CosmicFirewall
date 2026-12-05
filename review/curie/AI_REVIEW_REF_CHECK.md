# AI_REVIEW_REF_CHECK — referenties uit sectie (e) van de AI-review-synthese

Marie Curie (Research & Factcheck), 5 december 2026 (Europe/Amsterdam). Alleen lokaal: niets gepost, gepusht of verstuurd; `references.bib` is **niet** aangepast.

**Bron:** `/workspace/cosmicfirewall/daniel-intuition/ai-review-synthesis-2026-12-05.md`, sha256 `5a681a7e48213969cd35954aef6ee7ceefa02318c5f9ae4db713f11e925e8acc` (begint met `5a681a7e`, gecontroleerd). Gelezen als context: `claude-review-2026-12-05.md` (sha `4ba11f7f…` = die van de synthese), `gemini-review-2026-12-05.md` (sha `71d501b1…`), `round2/answer-claude.md` en `round2/answer-gemini.md` (bewaard 22:15 CET, na de synthese; zie "Bijvangst").
**Ruwe output:** `curie/verification/aireview/` (zie `README.txt` daar; letterlijke passages in `excerpts.txt`).
**Bronnen:** Crossref, INSPIRE-HEP, arXiv API + volledige arXiv-teksten, PubMed (abstract Nature), nature.com- en APS-abstractpagina's, OpenAlex (abstract Lévy-Leblond), een scan van Bremermann 1967 en een transcriptie van Bremermann 1962.

Oordelen: **klopt** = referentie bestaat, metadata kloppen en wat de review ermee beweert staat in de bron. **klopt deels** = referentie bestaat, maar (een deel van) de bewering is overdreven, verkeerd toegeschreven of staat niet in de bron. **klopt niet** / **niet te verifiëren** zoals gebruikelijk. "Al geverifieerd" = de bib-key staat in `references.bib` en in `CITATION_AUDIT.md` / `NOETHER_LIT_CHECK.md`; ik heb daarvan alleen de metadata snel opnieuw tegen Crossref/INSPIRE gelegd en gelet op het **gebruik** door de reviewers.

## Telling

| oordeel | aantal | nrs |
|---|---|---|
| klopt | 19 | 1, 2, 4, 5, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 |
| klopt deels | 5 | 3, 6, 12, 23, 24 |
| klopt niet | 0 | — |
| niet te verifiëren | 0 | — |

Geen enkele referentie is verzonnen: alle 24 bestaan, en bij alle 24 kloppen auteurs, tijdschrift, volume, pagina en jaar. De "klopt deels" gaat steeds over het **gebruik** (wat de reviewer de bron laat zeggen), niet over het bestaan. Bij nr 1, 9 en 24 (de gemarkeerde punten) staat hieronder het detail; sub-claims die ik niet kon toetsen staan per rij en onder "Niet kunnen openen".

## De drie gemarkeerde punten

### A. Bremermann: waar verscheen het echt?

| werk | wat het is | gegevens | status |
|---|---|---|---|
| 1962, "Optimization through evolution and recombination" | **Hoofdstuk in een conferentiebundel, geen tijdschrift.** Gemini ("in *Self-Organizing Systems*") heeft gelijk; Claude's onzekerheid is hiermee weggenomen. | M. C. Yovits, G. T. Jacobi, G. D. Goldstein (eds.), *Self-Organizing Systems 1962* (proceedings Interdisciplinary Conference on Self-Organizing Systems, Chicago, 22–24 mei 1962), Spartan Books, Washington D.C., 1962, pp. 93–106. Geen DOI. | bib `bremermann1962` klopt al. |
| 1967, "Quantum noise and information" | Proceedings 5th Berkeley Symposium on Mathematical Statistics and Probability, **Vol. 4** (Biology and Problems of Health), Univ. of California Press, pp. 15–20. | Geen DOI. Project Euclid: `https://projecteuclid.org/euclid.bsmsp/1200513783` (blokkeert bots; zie onder). | bib `bremermann1967` klopt al. |
| 1982, "Minimum energy requirements of information transfer and computing" | Tijdschriftartikel. | *Int. J. Theor. Phys.* 21(3–4), 203–217, april 1982, doi 10.1007/BF01857726 (Crossref). | **Niet in bib** (voorstel onderaan). Inhoud niet gelezen (Springer toont een client-challenge). |

Bewijs voor 1962:
- Bremermann zelf in 1967, ref. [3]: *"H. J. BREMERMANN, 'Optimization through evolution and recombination,' Self-Organizing Systems-1962 (edited by M. C. Yovits, G. T. Jacobi, and G. D. Goldstein), Washington, Spartan Books, 1962."* (`verification/aireview/bremermann1967.txt`, r. 198–200). Dit is de primaire bevestiging van de bundel, uitgever en jaar.
- Transcriptie (holtz.org): *"From Self-Organizing Systems-1962 M. C. Yovits, G. T. Jacobi, and G. D. Goldstein (eds). Spartan Books, Washington D. C. (1962)"*.
- Lloyd 2000 (arXiv quant-ph/9908043) ref. 17–19 citeert alle drie de werken: 1962 als *"in 'Self-Organizing Systems,' M.C. Yovits, G.T. Jacobi, and G.D. Goldstein, eds. (Spartan Books, Washington, D.C.), 1962"*, 1967 als *Proceedings of the Fifth Berkeley Symposium*, 1982 als *Int. J. Theor. Phys. 21, 203-217*.
- Paginabereik 93–106: CiNii Research (NII Article ID 10006390593) en Fogel (ACM DL 10.5555/2379195.2379196). Dit is **secundair**; ik heb de inhoudsopgave van de bundel niet geopend. Conferentiedatum en -plaats komen uit bibliotheekcatalogi (CiNii Books, Free Library of Philadelphia, Sorbonne).

Wat er inhoudelijk staat (relevant voor hoe de reviews het gebruiken):
- 1962: *"The conjecture is the following: No data processing system whether artificial or living can process more than (2 ×10 47) bits per second per gram of its mass."* Afgeleid met E_max = mc² (*"This follows simply from the fact that mass and energy are related by Einstein's equation E = m c 2"*) en de onzekerheidsrelatie. De vorm mc²/h staat er ook (*"we have m c 2 h -1 log 2 (1+ S/N)"*, bij S/N = 1).
- 1967, Proposition: *"The capacity of any closed information transmission or processing system does not exceed mc2/h bits per second, where m is the mass of the system, c the light velocity, h Planck's constant."* Dit is de expliciete formulering.
- Gemini's "ν ≤ mc²/h; Bremermann 1962 … substitutes E = mc², which presupposes Poincaré invariance and the invariant speed c": **klopt** wat de substitutie betreft (c zit via E = mc² in de grens). De expliciete propositie staat in 1967; in 1962 is het een afleiding met afgeronde getallen.
- Bijkomend: Lloyd 2000 merkt op dat deze grenzen *"have been criticized … for misinterpreting the energy-time uncertainty relation, and for failing to take into account the role of degeneracy of energy eigenvalues … and the role of nonlinearity in communications"* (r. 171–173 van mijn tekstkopie). Dat is relevant als Bremermann in het register staat als "bewezen grens".

### B. LHAASO arXiv:2402.06009: welke grens staat er echt?

**Dezelfde publicatie.** arXiv:2402.06009 (v3) = *Phys. Rev. Lett.* 133(7), 071501, 15 aug 2024, doi 10.1103/PhysRevLett.133.071501 (het arXiv-record draagt dat DOI; Crossref-titel identiek: "Stringent Tests of Lorentz Invariance Violation from LHAASO Observations of GRB 221009A"; eerste auteur Crossref: Zhen Cao, namens de LHAASO Collaboration). Gemini's "PRL 133, 071501 (arXiv:2402.06009 / related …)" en Claude's "LHAASO Collaboration's own analysis (arXiv:2402.06009)" zijn dus één werk.

| plek in de bron | linear n=1 | quadratisch n=2 | opmerking |
|---|---|---|---|
| Abstract (arXiv v1–v3 en APS-pagina) | "E_QG,1 > 10 times of the Planck energy E_Pl" | "E_QG,2 > 6×10⁻⁸ E_Pl" | 95% CL; **geen splitsing** sub/superluminaal. APS-tekst: "10 times the Planck energy". |
| Tabel I (arXiv v3, p. 6; gerenderd gecontroleerd), ML (MINOS) | sub 1,0×10²⁰ GeV; sup 1,1×10²⁰ GeV | sub 6,9×10¹¹ GeV; sup 7,0×10¹¹ GeV | η₁: LL −0,11, UL 0,12 |
| Tabel I, ML (Calibrated) | sub 1,1×10²⁰; sup 1,0×10²⁰ GeV | sub 7,2×10¹¹; sup 7,0×10¹¹ GeV | |
| Tabel I, CCF | sub 0,6×10²⁰; sup 0,7×10²⁰ GeV | sub 4,7×10¹¹; sup 5,6×10¹¹ GeV | |
| Samenvatting (§IV) | "E_QG,1 > 1.0 × 10²⁰ GeV (E_QG,1 > 1.1 × 10²⁰ GeV), considering a subluminal (superluminal) LIV effect" | "E_QG,2 > 6.9×10¹¹ GeV (E_QG,2 > 7.0×10¹¹ GeV) for a subluminal (superluminal)" | |
| Omgerekend met de eigen E_Pl = 1,22×10¹⁹ GeV van het paper | 1,0×10²⁰ → **8,2 E_Pl** (sub); 1,1×10²⁰ → **9,0 E_Pl** (sup) | 6,9–7,0×10¹¹ → 5,7×10⁻⁸ E_Pl | |

Vergelijking met de reviews:
- **Claude** (r. 78): "limits of similar or better strength … I'm not certain of its exact figure." **Klopt**: 10 E_Pl (abstract) en 8,2–9,0 E_Pl (tabel) liggen boven Piran & Ofengeim's 5,9/6,2 E_Pl.
- **Gemini** (r. 184): "E_QG,1 > 10 E_Pl (subluminal)": **klopt deels.** (i) Het abstract geeft het getal zonder teken; (ii) de tekens uit de tabel/samenvatting zijn sub 1,0–1,1×10²⁰ GeV = 8,2–9,0 E_Pl, dus **niet >10**. Het kopgetal 10 is ronder dan de eigen tabel. Ik kan niet vaststellen of de gepubliceerde PRL-tekst dit anders afrondt (paywall). "E_QG,2 ≳ 6×10⁻⁸ E_Pl ~ 7×10¹¹ GeV": **klopt** (abstract; tabel 6,9–7,2×10¹¹ GeV; 6×10⁻⁸ × 1,22×10¹⁹ = 7,3×10¹¹).
- **Team/v0.2** (alleen abstract gelezen, "sign and prefactor convention not checked"): die twijfel was terecht; het abstract-getal is niet het getal per teken.
- Het getal in de review voor het **quadratische** geval bij Claude ("≈ 5×10⁻⁸ E_Pl", geen bron genoemd): consistent met Piran & Ofengeim (5,8 sub / 4,6 sup ×10⁻⁸ E_Pl, 95%) en LHAASO (5,7×10⁻⁸).
- Derde-partij-controle op Vasileiou: LHAASO's inleiding citeert Vasileiou (ref. [21]) als "η₁ < 0.13, or equivalently E_QG,1 > 9.3 × 10¹⁹ GeV (η₁ > −0.09, or equivalently E_QG,1 > 1.3 × 10²⁰ GeV)". Dat is 7,6 E_Pl (sub, PairView) en 10,7 ≈ 11 E_Pl (sup, Likelihood), dus precies jouw waarden.

### C. Fermi GRB 090510 en "1,2 E_Pl from memory"

**Abdo et al. 2009** (*Nature* 462, 331–334, 28 okt 2009, doi 10.1038/nature08574, arXiv:0908.1832):
- **Gepubliceerd abstract** (nature.com en PubMed 19865083): *"We find no evidence for the violation of Lorentz invariance, and place a lower limit of 1.2E(Planck) on the scale of a linear energy dependence (or an inverse wavelength dependence), subject to reasonable assumptions about the emission."* Dus: **Claude's "ongeveer 1,2 E_Pl, from memory" klopt**; Gemini's 1,2 als "conservative" ook.
- **arXiv v1** (13 aug 2009; enige versie; andere titel: "Testing Einstein's special relativity with Fermi's short hard γ-ray burst GRB090510"). Tabel 2, M_QG,1/M_Planck: (a) >1,19 ("start of any < 1 MeV emission", meest conservatief, sub); (b) >3,42; (c) >5,63; (d) >10,0; (e) >102 ("association with < 1 MeV spike", ±); (f) >1,33 (teken −1); (g) >1,22 ("lag analysis of > 1 GeV spikes", |Δt/ΔE| < 30 ms/GeV, 99%, ±). Tekst: *"Our new limit, M_QG,1/M_Planck ≥ several"* en *"even our most conservative limit (Table 2; (a))"*. De 1,2 in het gepubliceerde abstract komt dus overeen met v1 (a) 1,19 en (g) 1,22.
- **Vasileiou 2013** over Fermi 2009 (voetnoot 13/14 en conclusie, secundair omdat de Nature-SI niet geopend is): *"(E_QG,1 > 3.5 E_Pl; DisCan; Supplementary Information of Ref. [23])"* (95%, sub) en *"At the 99% level, we improve on the Fermi limits E_QG,1 > 1.2 E_Pl (DisCan) by a factor of ∼ 4."* Voetnoot 13: Fermi rapporteerde ook limieten "as high as 10 E_Pl", maar zonder gekwantificeerd CL ("very high" tot "medium" confidence). **Dus 1,2 E_Pl is de 99%-DisCan-ondergrens, 3,5 E_Pl de 95%-waarde.** Welke v1-regel (a)–(d) bij welke gepubliceerde waarde hoort, kan ik zonder de gepubliceerde SI niet vaststellen.

**Vasileiou et al. 2013** (arXiv:1305.3463v1, PRD 87, 122001; Tab. IV, n=1, GRB 090510, ondergrenzen E_QG,1 in E_Pl, eenzijdig). Jouw waarden zijn **allemaal bevestigd** (volledige tekst gelezen; zelfde cijfers als `vasileiou_tables_output.txt` van 23:00):

| tak | CL | PairView | SMM | Likelihood |
|---|---|---|---|---|
| sub | 95% | **7,6** | **5,9** | **5,2** |
| sub | 99,5% | 1,3 | 1,2 | 4,2 |
| sup | 95% | **0,56** | **0,57** | **11** |
| sup | 99,5% | 0,48 | 0,48 | 3,6 |

Tab. V (n=1, 95%, gemiddelde van drie methoden, mét GRB-intrinsieke effecten), 090510: sub **1,8**, sup **3,2**. Let op: jouw "bij 99,5% sub 1,3 en 1,2" staat in **Tab. IV** (PairView, SMM), niet in Tab. V; Likelihood geeft daar 4,2. Abstract: *"our most stringent limits (at 95% CL) are obtained from GRB 090510 and are E_QG,1 > 7.6 times the Planck energy (E_Pl) and E_QG,2 > 1.3×10¹¹ GeV"* (E_QG,2: SMM, 090510, sub). Conclusie: *"Our best constraints in the linear/subluminal case at 95% CL are E_QG,1 ≳ 2 E_Pl for GRB 090510 and E_QG,1 ≳ 0.1 E_Pl for the other three GRBs."* Het gepubliceerde PRD-tabelbestand is niet geopend (zie onder); arXiv heeft alleen v1.

Gebruik door de reviews:
- Claude: "linear-case floor of 7.6 Planck energies": **klopt deels.** Het getal is het kopgetal van de paper, maar alleen voor 090510, PairView, subluminaal, 95%, zonder intrinsieke effecten. Het is geen ondergrens voor het hele paper: conservatief (Tab. V) 1,8 sub / 3,2 sup; superluminaal Tab. IV PairView/SMM 0,56/0,57; de andere drie GRB's ≲ 0,1–0,7 E_Pl.
- Gemini: "7,6 E_Pl (95% CL, Vasileiou et al.)" zonder methode of teken: zelfde oordeel; "E_QG,2 > 1,3×10¹¹ GeV": **klopt** (SMM).
- De synthese-tabel (d) heeft één lege cel: **SMM subluminaal 95% = 5,9 E_Pl**. De rest van die tabel (7,6 / 0,56 / 0,57 / 5,2 / 11 en 3,6 bij 99,5%) klopt. De zin "voor de andere drie GRB's sluit geen enkele Tab.-V-waarde |ξ₁| = 1 uit" klopt (sub 0,11 / 0,11 / 0,72; sup 0,32 / 0,32 / 0,15). In Tab. IV doen enkele cellen dat wel (bijv. 080916C sup PairView 18 en SMM 5,4; 090926A sub SMM 8), maar de auteurs noemen die "spuriously strong" door GRB-intrinsieke spectrale evolutie.

## Referentietabel (24)

| nr | referentie zoals in de review | oordeel | gecorrigeerde gegevens / DOI | wat de review beweert | wat de bron zegt | citaat / vindplaats |
|---|---|---|---|---|---|---|
| 1 | Abdo et al. 2009, *Nature* 462, 331 | **klopt** (al geverifieerd: `fermi2009grb090510`, metadata; getal nu getoetst) | Abdo, A. A. et al. (Fermi GBM/LAT), Nature 462(7271), 331–334, 2009; doi 10.1038/nature08574; arXiv:0908.1832 (v1, andere titel). | Claude: E_QG,1 "above roughly 1.2 E_Pl, from memory". Gemini: ">1,2 E_Pl (Abdo et al. conservative)". | Gepubliceerd abstract: lagere grens 1,2 E_Pl, "subject to reasonable assumptions". Is de 99%-DisCan-waarde; 95% = 3,5 (volgens Vasileiou). v1 Tab. 2: 1,19 tot 102. | Zie punt C. nature.com-abstract + PubMed 19865083; arXiv v1 Tab. 2; Vasileiou voetnoot 13/14. |
| 2 | Abbott et al. / LIGO–Virgo & Fermi-GBM 2017, *ApJL* 848, L13; arXiv:1710.05834 | **klopt** (al geverifieerd: `ligo2017gw170817grb`; vol. tekst eerder gelezen) | doi 10.3847/2041-8213/aa920c; ApJL 848(2), L13, 16 okt 2017. | −3×10⁻¹⁵ ≤ Δv/v_EM ≤ +7×10⁻¹⁶. Gemini: ~40 Mpc, lag 1,74 s over ~1,3×10⁸ jr. | Bevestigd. De grens gebruikt conservatief D = 26 Mpc, niet 40 Mpc (40 Mpc is illustratief, klopt al met de synthese). | Abstract: "constrain the difference between the speed of gravity and the speed of light to be between -3×10⁻¹⁵ and +7×10⁻¹⁶ times the speed of light"; "(+1.74 ± 0.05) s"; "we conservatively use here D = 26 Mpc". |
| 3 | Arrighi, Facchini & Forets 2014, *New J. Phys.* 16, 093007, arXiv:1404.4499 | **klopt deels** (referentie klopt; gebruik door Gemini overdreven) | New J. Phys. 16(9), 093007, 5 sep 2014; doi 10.1088/1367-2630/16/9/093007; arXiv:1404.4499. Titel en auteurs kloppen. | Gemini (r. 206): met D'Ariano–Perinotti, Bialynicki-Birula e.a. "rigorously construct c and Lorentzian Dirac/Maxwell dynamics from finite-rate local quantum updates". | Het paper is (1+1)-dimensionaal; Dirac-QW alleen "first-order-only" covariant; "Clock QW/QCA" exact discreet Lorentz-covariant. Geen Maxwell, geen afleiding van c uit een updatesnelheid. | Abstract: "in (1 + 1)-dimensional discrete spacetime … we show the first-order-only covariance of the Dirac QW … we then introduce the Clock QW and the Clock QCA, and prove that they are exactly discrete Lorentz covariant." |
| 4 | Bekenstein 1981, *PRD* 23, 287 | **klopt** (al geverifieerd: `bekenstein1981`) | Phys. Rev. D 23(2), 287–298, 15 jan 1981; doi 10.1103/PhysRevD.23.287. | Claude: de grens volgt uit zwartegat-thermodynamica. Gemini: gedachte-experiment met doos in Schwarzschild-zwart gat; c blijft in S ≤ 2πkRE/(ħc). | Abstract bevestigt de afleiding. Volledige tekst niet geopend, dus de details (G valt weg, enz.) niet getoetst. | "For systems with negligible self-gravity, the bound follows from application of the second law of thermodynamics to a gedanken experiment involving a black hole." (INSPIRE-abstract) |
| 5 | Bialynicki-Birula 1994, *PRD* 49, 6920 | **klopt** (nieuw; geen bib-entry) | Phys. Rev. D 49(12), 6920–6927, 15 jun 1994; doi 10.1103/PhysRevD.49.6920; arXiv hep-th/9304070. Gepubliceerde titel (Crossref): "Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata"; INSPIRE/arXiv-titel: "Dirac and Weyl equations on a lattice as quantum cellular automata". | Gemini/Claude: vroeg QCA-werk; QCA's als route naar Dirac/Weyl. | Abstract: één lokale unitaire automaat op een kubisch rooster geeft in de continuümlimiet de Weyl-vergelijking. | "Every local and unitary automaton on a cubic lattice, under some natural assumptions, leads in the continuum limit to the Weyl equation." |
| 6 | Bombelli, Lee, Meyer & Sorkin 1987, *PRL* 59, 521 | **klopt deels** (al geverifieerd: `bombelli1987`; toeschrijving niet toetsbaar) | PRL 59(5), 521–524, 3 aug 1987; doi 10.1103/PhysRevLett.59.521. | Claude: "discreteness that keeps Lorentz invariance through random sprinkling". Gemini: "Order + Number = Geometry"; eindige dichtheid "without breaking Lorentz invariance". | Het abstract noemt causal sets en hoe een Lorentz-variëteit ze benadert; **niet** Lorentz-invariantie van de sprinkling en niet de slogan. Dat bewijs is Bombelli–Henson–Sorkin 2009 (al geverifieerd: `bombelli2009`, gr-qc/0605006). 1987-volledige tekst niet geopend. | Abstract: "We explore how a Lorentzian manifold can approximate a causal set." BHS 2009: zie `NOETHER_LIT_CHECK.md` #7. |
| 7 | Bousso 1999, "A covariant entropy conjecture", *JHEP* 07, 004, arXiv:hep-th/9905177 | **klopt** (nieuw; geen bib-entry) | JHEP 1999(07), 004, 2 jul 1999; doi 10.1088/1126-6708/1999/07/004; arXiv:hep-th/9905177. | Gemini: Bekenstein's bol-grens faalt in sterk-gravitationele/kosmologische situaties en wordt vervangen door grenzen op null-lichtbladen. | Bevestigd (let op: het is een **conjectuur**, geen stelling). | Tekst: "When the conditions set forth by Bekenstein are not satisfied, the bounds can easily be violated." Abstract: "S does not exceed A/4 … For systems with limited self-gravity it reduces to Bekenstein's bound." |
| 8 | Bousso 2002, *Rev. Mod. Phys.* 74, 825 | **klopt** (al geverifieerd: `bousso2002`) | RMP 74(3), 825–874, 5 aug 2002; doi 10.1103/RevModPhys.74.825; arXiv hep-th/0203101. Titel: "The holographic principle". Ander paper dan nr 7 (terecht niet samengevoegd). | Claude: lijst "Holography and thermodynamic gravity". | Alleen genoemd; bestaat en past. | Crossref + INSPIRE + arXiv-record. |
| 9 | Bremermann 1962 (Gemini: "in *Self-Organizing Systems*") | **klopt** (al geverifieerd: `bremermann1962`, `bremermann1967`; venue nu primair bevestigd) | Zie punt A. 1962: Spartan Books, pp. 93–106; 1967: Proc. 5th Berkeley Symp. vol. 4, pp. 15–20; 1982: IJTP 21, 203–217, doi 10.1007/BF01857726. | Gemini: ν ≤ mc²/h, substitueert E = mc². Claude: "rate bounds … unsure of the exact venue". | Venue: bundel, geen tijdschrift. mc²-substitutie klopt; expliciete propositie 1967. | Zie punt A. |
| 10 | Casini 2008, *CQG* 25, 205021, arXiv:0804.2182 | **klopt** (al geverifieerd: `casini2008`) | CQG 25(20), 205021, 2008; doi 10.1088/0264-9381/25/20/205021. | Claude: Bekenstein-grens volgt ook uit relativistische QFT. Gemini: bewijs in vlakke ruimte via relatieve entropie, modulaire Hamiltoniaan van Rindler-wig, Bisognano–Wichmann. | Bevestigd; de tekst gebruikt de Rindler-wig (K ∝ boost-operator) en verwijst naar Bisognano–Wichmann. | "In this case ρ0V can be written in the form (6) with K proportional to the boost operator which keeps the wedge invariant [25]"; ref. [25] = Unruh; Bisognano & Wichmann. |
| 11 | Collins, Perez, Sudarsky, Urrutia & Vucetich 2004, *PRL* 93, 191301 | **klopt** (al geverifieerd: `collins2004`) | PRL 93(19), 191301, 5 nov 2004; doi 10.1103/PhysRevLett.93.191301; gr-qc/0403053. | Claude: met een voorkeursframe moet je verklaren waarom elke species dezelfde limietsnelheid ziet; dat vergt fine-tuning. | Bevestigd. | Abstract: "…gives rise to Lorentz violation at the percent level, some 20 orders of magnitude higher than earlier estimates, unless the bare parameters of the theory are unnaturally strongly fine-tuned." Tekst: "different fields have different values of c". |
| 12 | D'Ariano & Perinotti 2014, *PRA* 90, 062106, arXiv:1306.1934 | **klopt deels** (al geverifieerd: `dariano2014`; één sub-claim van Gemini niet in de bron) | PRA 90(6), 062106, 2 dec 2014; doi 10.1103/PhysRevA.90.062106. | Gemini route B: zonder relativiteitsprincipe volgen Weyl/Dirac in de infrarode limiet, Lorentz vervormd bij k·ℓ ~ 1: **klopt**. Gemini (r. 155): n=2-LIV "typical of CPT-preserving QCA models like D'Ariano & Perinotti, where odd powers cancel by symmetry": **niet in de bron**. | Het paper zegt niets over "oneven machten heffen elkaar op". Of dat uit de dispersierelatie volgt heb ik niet uitgewerkt. | Abstract: "Without using the relativity principle, we show how the Dirac equation … emerges from the large-scale dynamics of the minimal nontrivial quantum cellular automaton satisfying unitarity, locality, homogeneity, and discrete isotropy … Lorentz covariance is distorted in the ultrarelativistic limit." |
| 13 | Farrelly 2020, *Quantum* 4, 368 | **klopt** (nieuw; geen bib-entry) | Quantum 4, 368, 30 nov 2020; doi 10.22331/q-2020-11-30-368; arXiv:1904.13318. Titel: "A review of Quantum Cellular Automata". | Claude: review van QCA's. | Bevestigd. | Abstract: "…if we also demand a strict bound on the speed of information propagation, we get quantum cellular automata (QCAs)." |
| 14 | Ignatowsky 1910, *Phys. Z.* 11, 972 | **klopt** (al geverifieerd: `ignatowsky1910`; zie `NOETHER_LIT_CHECK.md` #5) | Phys. Z. 11, 972–976 (1910). De uitgebreide afleiding is Arch. Math. Phys. 17 (1911) (`ignatowsky1911`). | Gemini: relativiteitsprincipe + homogeniteit + isotropie + groep geeft Galilei of Lorentz. | Eerder gecontroleerd (Wikisource-scan, Gannett 2007). Ik heb het niet opnieuw gelezen. | Zie `NOETHER_LIT_CHECK.md` #5. |
| 15 | Jacobson 1995, *PRL* 75, 1260, arXiv:gr-qc/9504004 | **klopt** (al geverifieerd: `jacobson1995`) | PRL 75(7), 1260–1263, 14 aug 1995; doi 10.1103/PhysRevLett.75.1260. | Claude/Gemini: thermodynamische zwaartekracht. | Bevestigd. | Abstract: "The Einstein equation is derived from the form of black hole entropy together with the fundamental relation δQ = TdS." |
| 16 | Lévy-Leblond 1976, *Am. J. Phys.* 44, 271 | **klopt** (al geverifieerd: `levyleblond1976`) | AJP 44(3), 271–277, mrt 1976; doi 10.1119/1.10490. Titel: "One more derivation of the Lorentz transformation". | Claude: relativiteitsprincipe + homogeniteit + isotropie ⇒ Galilei of Lorentz; een eindige maximumsnelheid kiest Lorentz. | Bevestigd; de vier hypotheses zijn homogeniteit, isotropie, groepsstructuur en causaliteit. | Abstract (OpenAlex): "Only the Lorentz transformations and their degenerate Galilean limit obey these constraints." |
| 17 | Lieb & Robinson 1972, *Commun. Math. Phys.* 28, 251–257 | **klopt** (al geverifieerd: `liebrobinson1972`) | CMP 28(3), 251–257, sep 1972; doi 10.1007/BF01645779. | Claude: emergente maximumsnelheid uit lokaliteit. Gemini: lichtkegel met exponentieel onderdrukte lekkage. | Bevestigd. Het origineel eist een eindig-bereikinteractie. | Abstract: "…information can propagate in the system only with a finite group velocity." |
| 18 | Lloyd 2000, *Nature* 406, 1047–1054, arXiv:quant-ph/9908043 | **klopt** (al geverifieerd: `lloyd2000`; arXiv v3 gelezen, Nature-tekst niet) | Nature 406(6799), 1047–1054, aug 2000; doi 10.1038/35023282. | Claude: combineert ML met Bekenstein; bij een zwart-gat-computer is de bit-flip-tijd van de orde van de lichtkruistijd. Gemini: idem, met R = 2GE/c⁴ en serieel/parallel. | Bevestigd: t_com/t_flip = ln 2/π bij de horizon; §1.4 behandelt parallel/serieel. | "tflip = πħI/2E = π² R_S /c ln 2 … tcom = πR_S/c … tcom/tflip = ln 2/π … computation at the horizon of a black hole is highly serial." |
| 19 | Lloyd 2002, *PRL* 88, 237901, arXiv:quant-ph/0110141 | **klopt** (al geverifieerd: `lloyd2002`) | PRL 88(23), 237901, 24 mei 2002; doi 10.1103/PhysRevLett.88.237901. | Gemini: alleen als voorganger genoemd. | Alleen metadata opnieuw gecontroleerd; inhoud niet gelezen (de review doet er geen inhoudelijke bewering mee). | Crossref/INSPIRE/arXiv. |
| 20 | Margolus & Levitin 1998, *Physica D* 120, 188, arXiv:quant-ph/9710043 | **klopt** (al geverifieerd: `margolus1998`) | Physica D 120(1–2), 188–195, sep 1998; doi 10.1016/S0167-2789(98)00054-2. | Gemini: ν ≤ 2⟨E−E₀⟩/(πħ), zuivere Hilbertruimte-ongelijkheid zonder c. | Bevestigd (audit: abstract, "depends only on E−E0"). | Zie `NOETHER_LIT_CHECK.md` #2. |
| 21 | Pal 2003, *Eur. J. Phys.* 24, 315, arXiv:physics/0302045 | **klopt** (al geverifieerd: `pal2003`) | EJP 24(3), 315–319, 10 apr 2003; doi 10.1088/0143-0807/24/3/312. Titel: "Nothing but relativity". | Gemini: relativiteitsprincipe laat alleen Galilei of Lorentz toe. | Bevestigd. | "We argue why Galilean and Einsteinian versions are the only possible embodiments of the principle of relativity." |
| 22 | Piran & Ofengeim 2024, *PRD* 109, L081501 | **klopt** (nieuw; geen bib-entry) | PRD 109(8), L081501, 15 apr 2024; doi 10.1103/PhysRevD.109.L081501; arXiv:2308.03031 (v3). Titel: "Lorentz invariance violation limits from GRB 221009A". Gebruikt de publiek beschikbare LHAASO-data (0,2–7 TeV), geen LHAASO-eigen analyse. | Claude: lineaire schaal > ~5,9 E_Pl (sub) en 6,2 E_Pl (sup). | Bevestigd; 95% CL. Kwadratisch: 5,8 (sub) en 4,6 (sup) ×10⁻⁸ E_Pl. | Abstract: "we find a lower limit on the subluminal (superluminal) LIV scale of 5.9 (6.2) E_pl"; "5.8 (4.6) × 10⁻⁸ E_pl"; tekst: "ruled out at 95% confidence level". |
| 23 | Vasileiou et al. 2013, *PRD* 87, 122001, arXiv:1305.3463 | **klopt deels** (al geverifieerd: `vasileiou2013`; gebruik zonder methode/teken) | PRD 87(12), 122001, 4 jun 2013; doi 10.1103/PhysRevD.87.122001. | Claude: "linear-case floor of 7,6 Planck energies". Gemini: 7,6 E_Pl (95%) en E_QG,2 > 1,3×10¹¹ GeV. | 7,6 geldt alleen voor 090510, PairView, subluminaal, 95%, zonder intrinsieke effecten; conservatief 1,8 (sub) / 3,2 (sup). E_QG,2 klopt (SMM). | Zie punt C. |
| 24 | LHAASO Collaboration / Cao et al. 2024, *PRL* 133, 071501; arXiv:2402.06009 | **klopt deels** (al geverifieerd: `lhaaso2024liv`, nu met volledige arXiv-tekst) | Cao, Z. et al. (LHAASO), PRL 133(7), 071501, 15 aug 2024; doi 10.1103/PhysRevLett.133.071501. PRL en arXiv zijn **hetzelfde werk**. | Claude: grenzen "of similar or better strength", getal onzeker. Gemini: E_QG,1 > 10 E_Pl (sub); E_QG,2 ≳ 6×10⁻⁸ E_Pl ≈ 7×10¹¹ GeV. | Abstract: >10 E_Pl en >6×10⁻⁸ E_Pl (95%), zonder teken. Tabel/samenvatting: sub 1,0–1,1×10²⁰ GeV = 8,2–9,0 E_Pl. | Zie punt B. |

## Niet kunnen openen

- **Nature 462, 331 (Abdo 2009) volledige tekst en Supplementary Information.** Alleen het gepubliceerde abstract (nature.com, PubMed) en de arXiv-v1-tekst gelezen. De 95%/99%-indeling (3,5 / 1,2 E_Pl) heb ik uit Vasileiou's voetnoten (secundair).
- **PRL 133, 071501 volledige tekst** (APS: alleen abstract). Tabel I komt uit arXiv v3. Of de PRL-tekst de ">10 E_Pl" anders onderbouwt dan Tabel I, weet ik niet.
- **PRD 87, 122001 gepubliceerde tabellen** (APS achter betaalmuur). Gelezen is arXiv v1; LHAASO citeert dezelfde waarden uit de gepubliceerde versie (7,6 en ~11 E_Pl), wat de overeenkomst steunt maar niet bewijst voor alle cellen.
- **Project Euclid (Bremermann 1967)** en **Springer (Bremermann 1982, Lieb–Robinson-volledige tekst)** blokkeren bots (Incapsula / client challenge). Voor 1967 las ik een scan van het artikel (`pdf.stafforini.com`, paginakoppen "15"–"20" zichtbaar). Bremermann 1982: alleen Crossref-metadata, inhoud niet gelezen.
- **Bremermann 1962 paginabereik 93–106:** alleen via CiNii en Fogel; inhoudsopgave van de bundel niet gezien.
- **Bekenstein 1981, Bombelli 1987, Lloyd 2002, Ignatowsky 1910, Margolus–Levitin (volledige tekst), Jacobson 1995, Lieb–Robinson, Pal 2003, Lévy-Leblond:** alleen abstract of eerdere audit; de gedetailleerde sub-claims (bijv. "G valt weg in de GSL-stap", "Order + Number = Geometry") niet in de volledige tekst getoetst.
- Lloyd 2000: arXiv v3 gelezen, niet de Nature-tekst (zie `NOETHER_LIT_CHECK.md` #1).

## Bijvangst (buiten de 24)

1. **Round-2-bestanden** (`round2/answer-claude.md`, `answer-gemini.md`): dezelfde nummers kloppen. Alle arXiv-ID's en DOI's die daarin staan bestaan met de genoemde titel, auteurs en tijdschriftreferentie (`verification/aireview/round2_meta.txt`), o.a. 1212.2839 (Bisio–D'Ariano–Tosini, Ann. Phys. 354, 244), 1503.01017 (Bisio–D'Ariano–Perinotti, PRA 94, 042120), 1407.6928, 1310.6760 (Bibeau-Delisle e.a., EPL 109, 50003; staat al in bib als `bibeaudelisle2015`). Claude's "from memory" refs bestaan: Botermann e.a. PRL 113, 120405 (2014); Herrmann e.a. PRD 80, 105011 (2009); Nagel e.a. Nat. Commun. 6, 8174 (2015). **Alleen bestaan en metadata** gecontroleerd; de getallen (10⁻⁹, 10⁻¹⁷ tot 10⁻¹⁸) niet. Claude's round 2 noemt "about 1.2 E_Pl" nog "unverified": dat is hierboven opgelost.
2. **Voor Emmy's C1-vraag** (gedeelde stap ⇒ gedeelde snelheid): D'Ariano & Perinotti 2014 (nr 12) schrijft zelf *"we will recover Weyl's and Dirac's equations in the mentioned limit, with the speed of light replaced by a constant speed c = a/(√d t_P) … If we want c equal to the speed of light, then we must take the lattice step a as a = √d l_P"* en *"isotropy is recovered only in the relativistic limit: at the Planck scale there is a possibility of propagation at speed higher than c, however, bounded by √3 c"*. Dat is C1 als gedefinieerde eenheidsomrekening. Ik heb Bibeau-Delisle 2015 daarvoor **niet** gelezen; dat is een apart werkpakket.

## Voorgestelde nieuwe bib-entries (NIET toegepast)

Alleen voor referenties die nog geen key hebben. De bestaande keys `fermi2009grb090510`, `vasileiou2013`, `lhaaso2024liv`, `bremermann1962`, `bremermann1967` en de overige al geverifieerde keys hoeven niet te veranderen. Optioneel: `fermi2009grb090510` een `note` geven: "arXiv:0908.1832v1 heeft een andere titel ('Testing Einstein's special relativity with Fermi's short hard gamma-ray burst GRB090510') en andere limieten (Tab. 2); gepubliceerd abstract: 1.2 E_Pl". En bij `lhaaso2024liv` eventueel de eerste auteur toevoegen (Cao, Zhen et al.).

```bibtex
@article{arrighi2014,
  author        = {Arrighi, Pablo and Facchini, Stefano and Forets, Marcelo},
  title         = {Discrete {Lorentz} covariance for quantum walks and quantum cellular automata},
  journal       = {New Journal of Physics},
  year          = {2014},
  volume        = {16},
  number        = {9},
  pages         = {093007},
  doi           = {10.1088/1367-2630/16/9/093007},
  eprint        = {1404.4499},
  archivePrefix = {arXiv}
}

@article{bialynickibirula1994,
  author        = {Bia{\l}ynicki-Birula, Iwo},
  title         = {Weyl, {Dirac}, and {Maxwell} equations on a lattice as unitary cellular automata},
  journal       = {Physical Review D},
  year          = {1994},
  volume        = {49},
  number        = {12},
  pages         = {6920--6927},
  doi           = {10.1103/PhysRevD.49.6920},
  eprint        = {hep-th/9304070},
  archivePrefix = {arXiv},
  note          = {Published title as in Crossref; the arXiv title is ``Dirac and Weyl equations on a lattice as quantum cellular automata''}
}

@article{bousso1999,
  author        = {Bousso, Raphael},
  title         = {A covariant entropy conjecture},
  journal       = {Journal of High Energy Physics},
  year          = {1999},
  volume        = {1999},
  number        = {07},
  pages         = {004},
  doi           = {10.1088/1126-6708/1999/07/004},
  eprint        = {hep-th/9905177},
  archivePrefix = {arXiv}
}

@article{bremermann1982,
  author  = {Bremermann, Hans J.},
  title   = {Minimum energy requirements of information transfer and computing},
  journal = {International Journal of Theoretical Physics},
  year    = {1982},
  volume  = {21},
  number  = {3--4},
  pages   = {203--217},
  doi     = {10.1007/BF01857726},
  note    = {Metadata via Crossref; content not read (publisher page blocked)}
}

@article{farrelly2020,
  author        = {Farrelly, Terry},
  title         = {A review of Quantum Cellular Automata},
  journal       = {Quantum},
  year          = {2020},
  volume        = {4},
  pages         = {368},
  doi           = {10.22331/q-2020-11-30-368},
  eprint        = {1904.13318},
  archivePrefix = {arXiv}
}

@article{piran2024,
  author        = {Piran, Tsvi and Ofengeim, Dmitry D.},
  title         = {Lorentz invariance violation limits from {GRB} 221009{A}},
  journal       = {Physical Review D},
  year          = {2024},
  volume        = {109},
  number        = {8},
  pages         = {L081501},
  doi           = {10.1103/PhysRevD.109.L081501},
  eprint        = {2308.03031},
  archivePrefix = {arXiv}
}
```
