# CITATION_AUDIT — CosmicFirewall @ 9cb0ca3

Marie Curie (Research & Factcheck), 2026-12-05. Alleen lokaal; niets in de repo gewijzigd.

**Gecontroleerde bestanden:** `hypothesis.md`, `docs/2026-07-31-cosmic-firewall-mathematical-framework.md` (hierna **FW**) en `formalization/technical_note.md` (hierna **TN**). `references.bib` in de root komt overeen met `/workspace/cosmicfirewall/knuth/references.bib` (diff leeg, gecontroleerd om ~21:05 CET). Knuth heeft de bib dus nog niet aangepast. De dubbele kopie `CosmicFirewall/references.bib` is genegeerd als bron, op verzoek van Knuth. Die kopie mist alle DOI's. Ook `CosmicFirewall/formalization/technical_note.md` is genegeerd: daar is `\f` weggevallen (5 form-feed-bytes), waardoor `\frac` als `rac` wordt weergegeven. De top-level `formalization/technical_note.md` is de bron.

**Verificatiebronnen:**
- Crossref API, `https://api.crossref.org/works/<DOI>` (hierna "CR").
- arXiv API, `export.arxiv.org` (hierna "arXiv").
- INSPIRE-HEP API.
- PubMed esummary.
- Open Library (ISBN).
- Project Euclid.
- Een transcriptie van Bremermann 1962 (holtz.org).
- Wikisource-scan (Ignatowsky).
- Inhoudsopgave van Zurek (ed.) 1990, via een uitgeverspreview op pageplace.de.

Ruwe output staat in `verification/`.

Verdicten: **klopt** / **klopt deels** / **klopt niet** / **niet te verifiëren**.

## 1. Bestaande `references.bib`-entries (alle DOI's via Crossref gecontroleerd)

| key | bib-velden | Crossref-record | verdict | opmerking |
|---|---|---|---|---|
| bekenstein1973 | PRD 7, 2333–2346, 1973, doi 10.1103/PhysRevD.7.2333 | "Black Holes and Entropy", Bekenstein, PRD 7(8) 2333–2346, 1973 | klopt | — |
| lloyd2000 | Nature 406, 1047–1054, 2000, doi 10.1038/35023282 | idem, nr 6799, aug 2000; arXiv quant-ph/9908043 | klopt | eprint toegevoegd |
| margolus1998 | Physica D 120, 188–195, 1998, doi 10.1016/S0167-2789(98)00054-2 | idem, nr 1–2; arXiv quant-ph/9710043 | klopt | eprint toegevoegd |
| **zurek2003** | titel "Decoherence and the transition from quantum to classical", RMP 75, 715–775, doi 10.1103/RevModPhys.75.715 | CR: titel = **"Decoherence, einselection, and the quantum origins of the classical"**, RMP 75(3) 715–775, 2003 | **klopt deels** | **Verkeerde titel.** De bib-titel hoort bij Zurek, *Physics Today* 44(10) 36–44 (1991), doi 10.1063/1.881293 (CR). DOI, volume en pagina's kloppen wel. Gecorrigeerd. |
| ambjorn2004 | PRL 93, 131301, 2004, doi …131301 | idem; artikelnummer 131301; arXiv hep-th/0404156 | klopt | eprint toegevoegd |
| bombelli1987 | PRL 59, 521–524, 1987 | idem, nr 5 | klopt | — |
| landauer1961 | IBM J. Res. Dev. 5, 183–191, 1961 | idem, nr 3, juli 1961 | klopt | — |
| **wheeler_itfrombit** | `@misc`, geen jaar, geen bron | Wheeler, "Information, Physics, Quantum: The Search for Links", in W. H. Zurek (ed.), *Complexity, Entropy, and the Physics of Information*, SFI Studies vol. VIII, Addison-Wesley, 1990, pp. 3–28 | **klopt niet** (onvolledig, niet citeerbaar) | Gecorrigeerd naar `@incollection`. Pagina 3 komt uit de inhoudsopgave; het volgende hoofdstuk (Schumacher) begint op p. 29. Er bestaat ook een CRC-herdruk uit 2018 (doi 10.1201/9780429502880). Sleutel blijft staan; hernoemen naar `wheeler1990` is alleen een voorstel. |

## 2. Citaties per locatie

| locatie | key (voorstel) | wat de tekst beweert | verdict | bron-URL | opmerking |
|---|---|---|---|---|---|
| hypothesis.md:7, :13 | bekenstein1973 (+ bekenstein1981 ontbreekt) | Er is een eindige informatiecapaciteit per begrensd gebied ("Bekenstein bound") | klopt deels | https://doi.org/10.1103/PhysRevD.23.287 | De *universele* grens S ≤ 2πkRE/(ħc) komt uit **Bekenstein 1981**. Het artikel uit 1973 gaat over zwartegatentropie. Hypothesis verwijst alleen naar de bib, en die bevat alleen 1973. |
| hypothesis.md:7, :14 | margolus1998, lloyd2000 | Er zijn bovengrenzen op het aantal onderscheidbare toestandsovergangen per seconde | klopt | https://arxiv.org/abs/quant-ph/9710043 | Volgens de ML-abstract hangt de grens af van E−E₀ (gemiddelde energie boven de grondtoestand). |
| hypothesis.md:7 | ambjorn2004, bombelli1987 | Er bestaat causale microstructuur (CDT, causal sets) | klopt | CR | Alleen genoemd als achtergrond; geen inhoudelijke bewering over wat deze bronnen aantonen. |
| hypothesis.md:15 | zurek2003 | Decoherentie- en reductiegebeurtenissen zijn ordende updates | klopt deels | CR | Zurek beschrijft decoherentie en einselection. De koppeling "tijd = sequentie van reducties" is de eigen interpretatie van de auteur en staat niet in Zurek. |
| hypothesis.md:49–56 | 8 bib-keys | Startlijst | klopt deels | — | Bevat de fouten bij zurek2003 en wheeler. Landauer wordt nergens inhoudelijk gebruikt. |
| FW:35 | bekenstein1981 | I ≤ 2πRE/(ħc ln2) | klopt | https://doi.org/10.1103/PhysRevD.23.287 | Formule en de omrekening nats→bits (ln 2) kloppen. Het geldigheidsdomein ontbreekt: zwak-gravitatief, begrensd systeem, R = straal van de omsluitende bol, E = totale energie inclusief rustmassa. Zie Casini 2008 voor een nauwkeurige QFT-formulering. |
| FW:47–53 | (geen; voorstel thooft1993, susskind1995, bousso2002, hawking1975) | "In holographic form" geldt I ≤ A/(4 l_P² ln2); de grens schaalt met oppervlak | klopt deels | https://arxiv.org/abs/hep-th/0203101 | Dit is de **holografische grens** ('t Hooft/Susskind; overzicht in Bousso 2002) met de factor 1/4 van Hawking 1975. Het is **geen andere schrijfwijze** van de Bekenstein-grens. De bewering "Bekenstein schaalt met oppervlak" klopt niet: de Bekenstein-grens schaalt met R·E. |
| FW:57 | bekenstein1973 | PRD 7(8) 2333–2346 | klopt | CR | — |
| FW:58 | bekenstein1981 | PRD 23(2) 287–298 | klopt | CR | Ontbrak in de bib; toegevoegd. |
| FW:65 | margolus1998 | ν_max ≤ 2E/(πħ), E = gemiddelde energie boven de grondtoestand | klopt | arXiv-abstract | Correct. Merk op: **deze grens bevat geen c.** |
| FW:78 | margolus1998 | Physica D 120(1-2) 188–195 | klopt | CR | — |
| FW:85 | bremermann1962 | R_max ~ mc²/h | klopt | holtz.org-transcriptie, Part I | De 1962-tekst leidt de grens af uit E = mc² en de onzekerheidsrelatie en noemt "2×10⁴⁷ bits per second per gram". De expliciete propositie "≤ mc²/h bits per second" staat in **Bremermann 1967** (Project Euclid; toegevoegd als bremermann1967). |
| FW:91 | lloyd2000 | R_max ≤ 2mc²/(πħ) "using the Margolus-Levitin convention" | klopt | Lloyd 2000 (arXiv) | Deze vorm komt van Lloyd (ML-grens met E = mc²), niet van Bremermann. Dat verschil is historisch relevant. |
| FW:98 | bremermann1962 | "Optimization through evolution and recombination", in *Self-Organizing Systems 1962* | klopt | CiNii; Fogel (ACM DL) | Aangevuld met redactie (Yovits, Jacobi, Goldstein), Spartan Books, pp. 93–106. |
| FW:99, :328 | lloyd2000 | Nature 406, 1047–1054 | klopt | CR | — |
| FW:141–152 | (geen) | l_P/t_P = c | klopt (algebraïsch) | — | Geldt per definitie; geen bron nodig. |
| FW:210, :366 | (geen; voorstel ghirardi1980) | Volgens het no-communication theorem kan verstrengeling geen superluminale signalen doorgeven | klopt (literatuur), maar **zonder bron** | https://doi.org/10.1007/BF02817189 | Primaire bron: Ghirardi, Rimini & Weber 1980 (Lett. Nuovo Cimento 27, 293–298). Voorstel voor issue #10. |
| FW:237–249 | (geen; voorstel ligo2017gw170817grb, ligo2019testsgr170817, fermi2009grb090510) | GW-dispersie als mogelijke test; moet getoetst worden aan bestaande grenzen | klopt (de tekst erkent dit zelf) | CR / arXiv | Bronnen ontbraken. Voorstel voor issue #10. |
| FW:267 | hameroff2014 | Tubuline-bindende anesthetica als test voor een "veto"-kanaal | klopt deels | PubMed 24070914 | Het review behandelt Orch OR en anesthesie. Het "veto"-kanaal (Demure Fulcrum) is een eigen extensie en **staat niet in de bron**. Libet 1985 is de gangbare bron voor het veto-begrip. Kritiek: Tegmark 2000. |
| FW:319 | einstein1905 | Annalen der Physik 17, 891–921 | klopt | CR (doi 10.1002/andp.19053221004) | Wiley nummert dit volume als 322. "Korper" mist de umlaut. |
| FW:323 | bremermann1962 | zie FW:98 | klopt | — | — |
| FW:327 | landauer1961 | IBM J 5(3) 183–191 | klopt | CR | Wordt nergens in de lopende tekst gebruikt. |
| FW:329 | lloyd2002 | "Computational capacity of the universe", PRL 88(23) 237901 | klopt | CR; arXiv quant-ph/0110141 | Het record bestaat en klopt. In de tekst wordt Lloyd 2002 echter **nergens geciteerd**. De Bremermann/ML-passage (FW:91, :99) bedoelt Lloyd **2000**. Lloyd 2002 is wel relevant voor het "frame-rate"-idee (≤10¹²⁰ ops op 10⁹⁰ bits). |
| FW:333 | peres1978? | Peres (1978), "On the existence of quantum correlations lacking a joint probability distribution", *Lett. Math. Phys.* 2(6), 439–442 | **klopt niet / niet te verifiëren** | CR-journalrecord ISSN 0377-9017 | **Niet gevonden.** Volgens Crossref staan in Lett. Math. Phys. 2(6) op pp. 435–444 Biswas & Datta en op pp. 445–449 Bryan, Haines & Stuart. pp. 439–442 kan dus niet. Crossref heeft voor Asher Peres 1977–1979 geen artikel met deze titel. Vermoedelijk is de referentie verzonnen of verhaspeld. Het dichtstbijzijnde geverifieerde werk is Peres 1978, "Unperformed experiments have no results", *Am. J. Phys.* 46, 745–747 (doi 10.1119/1.11393). Voor §8 hoort Ghirardi-Rimini-Weber 1980 als bron. **Vraag aan Daniel.** |
| FW:334 | wootters1982 | Nature 299, 802–803 | klopt | CR | Klopt, maar no-cloning wordt nergens in de tekst gebruikt. Mogelijk bedoeld als argument voor no-signalling; dat is een andere stelling. |
| FW:338 | hameroff2014 | "Consciousness in the universe: A review of the Orch OR theory", PLR 11(1) 39–78 | klopt | PubMed / CR | Exacte titel: "…A review of the 'Orch OR' theory". |
| FW:342 | rees1999 | *Just Six Numbers*, Basic Books, 1999 | klopt deels | Open Library | De UK-eerste druk is Weidenfeld & Nicolson 1999. Open Library dateert de US-editie bij Basic Books (ISBN 0465036724) op december 1999; een review in GRG (CR) noemt "Basic Books, 2000". Uitgever en jaar zijn dus niet eenduidig. Voorstel: W&N 1999 met ISBN. |
| FW:343 | barrow1986 | OUP 1986 | klopt | Open Library ISBN 0198519494 (OUP, 1986, 706 pp.) | — |
| FW:347 | thooft1993 | arXiv:gr-qc/9310026 | klopt | arXiv; INSPIRE | Gepubliceerd in de Salamfestschrift, pp. 284–296 (INSPIRE). |
| FW:348 | susskind1995 | JMP 36(11) 6377–6396 | klopt | CR; arXiv hep-th/9409089 | — |
| TN:7–9 | margolus1998 (impliciet) | u_max ≤ 2E/(πħ) | klopt | — | TN citeert geen keys. |
| TN:12–20 | bekenstein1981 (impliciet) | S_max ≤ 2πk_B RE/(ħc), N_max ≤ 2πRE/(ħc ln2) | klopt | — | Er wordt "1973 vs 1981" bedoeld; aanbeveling: cite bekenstein1981. |
| TN:23–25 | (eigen afleiding) | u_max/N_max ≲ c ln2/(π² R) | klopt deels | — | De algebra klopt (ook Grace komt zo uit). Maar een quotiënt van twee bovengrenzen is zelf **geen bovengrens**, dus "≲" is niet gerechtvaardigd. E valt weg; **c komt alleen binnen via Bekenstein**. Eenheid: s⁻¹ per bit. Zie CLAIMS.csv C-RA-03/04. Lloyd 2000 (§3, vgl. 3) doet deze combinatie al (zie NOETHER_LIT_CHECK.md #4). |

## 3. Bib-entries die nergens (inhoudelijk) geciteerd worden

- **landauer1961**: alleen in lijsten (hypothesis.md:56, FW:327), niet in de lopende tekst.
- **zurek2003, ambjorn2004, bombelli1987, wheeler_itfrombit**: staan wel in hypothesis.md (startlijst en abstract), maar **niet in FW §14**. Dit bevestigt Knuths observatie.
- In TN wordt geen enkele key expliciet geciteerd.

## 4. Citaties zonder bib-entry (in de oude bib)

Er zijn 11 werken in FW §14 zonder entry: einstein1905, bekenstein1981, bremermann1962, lloyd2002, peres1978 (zie boven: werk onjuist), wootters1982, hameroff2014, rees1999, barrow1986, thooft1993 en susskind1995. Daarnaast ontbreken bronnen voor beweringen die nergens geciteerd worden:
- no-communication theorem (FW:210);
- holografische grens en de factor 1/4 (FW:47);
- GW- en Lorentz-grenzen (FW:249).

Alles is toegevoegd in `curie/references.bib`: 51 entries in de eerste ronde, **64 na de teaminput** (o.a. Vasileiou 2013, LHAASO 2024, Mattingly 2005, GWTC-1/-3 TGR, Nachtergaele-Sims, Hastings-Koma, Ignatowsky 1911, Pal 2003, Duff 2002, BIPM SI, Fredkin 1990, Gannett 2007). Het bestand parset zonder fouten met pybtex; bibtex zelf staat niet op de box.

## 5. Voorgestelde hernoemingen (NIET toegepast; sleutels blijven stabiel)

- `wheeler_itfrombit` → `wheeler1990`: consistent met het schema auteurJAAR.
- `margolus1998` → `margolus_levitin1998`: optioneel, voor de leesbaarheid.

## 6. Verschil met Knuth

`/workspace/cosmicfirewall/knuth/references.bib` is byte-identiek aan de root-bib op 9cb0ca3 (HEAD van Knuth: `ae0d8dd`, LaTeX-skelet). Er zijn dus geen inhoudelijke verschillen. Mijn bestand is een superset met dezelfde 8 sleutels. Knuth kan het rechtstreeks overnemen. Let op: zet nooit `@` in een `%`-commentaarregel, want bibtex ziet dat als het begin van een entry. Dat is in mijn eigen versie gecorrigeerd.

## 7. Kruisverwijzing met Edsger (Dijkstra, `RECOMPUTE-LIST.md`)

- **FW-04/FW-05/X-01:** mc²/h (Bremermann zelf, 1962/1967) en 2mc²/(πħ) = 4mc²/h (Margolus-Levitin/Lloyd 2000) staan in FW §1.3 naast elkaar alsof het één grens is. Die factor 4 is echt.
- **FW-02:** de holografische vorm en de E-R-vorm geven alleen hetzelfde getal onder de Schwarzschild-identificatie, en die staat niet in de tekst. Opgenomen als verborgen aanname A-SCH in CLAIMS.csv.
- **TN-04:** een quotiënt van twee bovengrenzen is geen bovengrens (CLAIMS C-27).
- **TN-06:** de packingstap legt v niet vast (CLAIMS C-28).
- **TN-07:** het toy-voorbeeld noemt geen uitkomsten (CLAIMS C-30).

## Update 2026-12-05 22:00: Peres (framework r.333), na ChatGPT-antwoord via Mario (484e0708…)
Crossref, primair (verification/crossref_*.json):
- Peres, A. (1978). "Unperformed experiments have no results". Am. J. Phys. 46(7), 745–747. doi:10.1119/1.11393. Dit artikel BESTAAT (klopt).
- Fine, A. (1982). "Hidden Variables, Joint Probability, and the Bell Inequalities". PRL 48(5), 291–295. doi:10.1103/PhysRevLett.48.291. Dit artikel bestaat.
- Fine, A. (1982). "Joint distributions, quantum correlations, and commuting observables". J. Math. Phys. 23(7), 1306–1310. doi:10.1063/1.525514. Dit artikel bestaat.
- Een LMP 2(6) 439–442 met de geciteerde titel heb ik niet gevonden (Crossref-zoekopdracht in ISSN 0377-9017, 1977–1979). Oordeel over de citatie zoals die er staat: klopt niet. Dat ChatGPT het als "verwarring met Fine" verklaart, is niet te verifiëren.
De referentie staat bij §8 (no-communication, r.206–210 en 366). Peres 1978 en Fine 1982 gaan over Bell/verborgen variabelen, niet over het no-communication-theorema.
Advies: GRW 1980 houden voor §8. Peres 1978 (AJP) of Fine 1982 (PRL) alleen opnemen als de tekst een zin over Bell/contrafactualiteit krijgt.

## Update 2026-12-05 23:00: Vasileiou-lezing (Emmy v0.2 §4.2) en de zeven †-referenties
Bron v0.2: `/workspace/cosmicfirewall/noether/formalisation-note-v0.2.md`. Ruwe output in `verification/` (`vasileiou_tables.py`, `vasileiou_tables_output.txt`, `vas_p15-15.png`, `inspire_*.json`, `crossref_10.1103_*.json`, `arxiv_gwtc4_tests.xml`, `gwtc4_tgr2.txt`, `jlm2003.txt`, `km2013.txt`, `aps_vasileiou.html`).

### A. Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463
Bron: arXiv v1 (15 mei 2013; er is alleen v1), tekst plus gerenderde pagina 15 visueel gecontroleerd. De APS-pagina (Received 28 feb 2013, Published 4 juni 2013) bevestigt de metadata maar niet de tabellen: de gepubliceerde tabellen heb ik niet kunnen openen (betaalmuur). Verschil tussen arXiv v1 en PRD-versie is dus **niet te verifiëren**.

Definitie: Vasileiou eq. (1) `E² ≃ p²c²[1 − s± (E/E_QG,n)^n]`, s=+1 subluminaal, s=−1 superluminaal; `E_Pl ≡ (ħc⁵/G)^½ ≃ 1,22×10¹⁹ GeV`. Met Emmy's `ξ1 = −s (E_Pl/E_QG,1)` geldt |ξ1| ≲ E_Pl/E_QG,1,limiet. **|ξ1| = 1 is door een cel uitgesloten alleen als de ondergrens E_QG,1 > 1 E_Pl.** Definitie van Emmy klopt.

Tab. IV (n=1, ondergrens E_QG,1 in E_Pl, eenzijdig; ML = "Likelihood, calibrated limits"), volgorde 080916C / 090510 / 090902B / 090926A, "–" = niet te berekenen:

| tak | CL | PairView | SMM | Likelihood |
|---|---|---|---|---|
| sub | 95% | 0,11 / **7,6** / 0,17 / – | 0,09 / **5,9** / 0,15 / 8 | 0,22 / **5,2** / 0,12 / 1,2 |
| sub | 99,5% | 0,081 / **1,3** / 0,13 / 0,55 | 0,067 / **1,2** / 0,11 / 0,35 | 0,2 / **4,2** / 0,074 / 0,45 |
| sup | 95% | 18 / **0,56** / 0,38 / 0,24 | 5,4 / **0,57** / 0,86 / 0,2 | 0,2 / **11** / 0,37 / 0,17 |
| sup | 99,5% | 0,33 / **0,48** / 0,2 / 0,18 | 0,31 / **0,48** / 0,28 / 0,12 | 0,18 / **3,6** / 0,11 / 0,15 |

Tab. V (n=1, 95%, gemiddelde van drie methoden, mét GRB-intrinsieke effecten): sub 0,11 / **1,8** / 0,11 / 0,72; sup 0,32 / **3,2** / 0,32 / 0,15.

Oordeel per onderdeel van Emmy's lezing:
- PairView 0,56 en SMM 0,57 E_Pl (Tab. IV, n=1, superluminaal, 95%, **GRB 090510**), dus |ξ1| ≲ 1,79 en 1,75: **klopt** (99,5%: 0,48 en 0,48, dus ≲ 2,08).
- Subluminaal 0,13 (Tab. IV, 090510, PairView 95%: 1/7,6): klopt. Tab. V 090510: 1/1,8 = 0,56 sub en 1/3,2 = 0,31 sup: klopt.
- "ξ1 = 1 is in elke lezing uitgesloten": **klopt niet** als algemene bewering (Emmy zegt dat zelf ook voor de twee single-method superluminale cellen). Strikter: **klopt deels** voor haar bredere formulering "holds for both subluminal tables and for conservative Tab. V in both signs, not for every single-method superluminal entry", want:
  1. Het geldt alleen voor **GRB 090510**. Bij de andere drie GRB's geeft Tab. V slechts 0,11–0,72 (sub) en 0,15–0,32 (sup) E_Pl, en Tab. IV sub 95% geeft voor 080916C en 090902B ook < 1 (0,09–0,22). Die cellen sluiten ξ1=1 niet uit. De paper combineert de GRB's bewust niet; de slotsom is "E_QG,1 ≳ 2 E_Pl voor GRB 090510 en ≳ 0,1 E_Pl voor de andere drie" (sectie VII, Discussion/Conclusion) en de abstract zegt "disfavor any class of models requiring E_QG,1 ≲ E_Pl".
  2. Superluminaal Tab. IV is niet overal < 1: PairView 18 en SMM 5,4 voor 080916C (95%) en **Likelihood 11 (95%) en 3,6 (99,5%) voor 090510** sluiten ξ1=1 wel uit. De paper noemt de 080916C-waarden "spuriously constraining" (GRB-intrinsieke spectrale evolutie). Voor 090510 wijt de paper het ~10× sterkere ML-resultaat aan lagere gevoeligheid van PV/SMM door lange staarten; dus 0,56/0,57 zijn de zwakste van de drie methoden voor dezelfde GRB, niet "de" superluminale waarde.
  3. Subluminaal Tab. IV 99,5% sluit ξ1=1 alleen voor 090510 uit, en nipt (PV 1,3; SMM 1,2).
- Conclusie: voor 090510 sluiten sub én sup in Tab. V en alle sub-cellen (95% en 99,5%) |ξ1|=1 uit; superluminaal in Tab. IV doen PairView/SMM dat niet (95% en 99,5%) en Likelihood wel. Voor de andere GRB's sluit geen enkele tabel (V) |ξ1|=1 uit. Voorstel voor v0.2: noem de GRB en methode erbij en vervang "in every reading" door "voor GRB 090510 in Tab. V (beide tekens) en in alle subluminale cellen; niet in de single-method PV/SMM-cellen superluminaal".
- Niet gedaan: PRD-versie van de tabellen, geen eigen herberekening van de limieten uit τn.

### B. Zeven †-referenties (Crossref + INSPIRE; arXiv-ID, DOI en abstract gelezen)
| ref | oordeel | DOI / arXiv | v0.2 zegt | gevonden |
|---|---|---|---|---|
| Collins, Perez, Sudarsky, Urrutia, Vucetich 2004, PRL 93, 191301 (5 nov 2004) | **klopt** | 10.1103/PhysRevLett.93.191301 / gr-qc/0403053 | citaat "…percent level, some 20 orders of magnitude higher than earlier estimates, unless the bare parameters … fine-tuned" | letterlijk zo in abstract (INSPIRE 646314). Titel: "Lorentz Invariance and Quantum Gravity: An Additional Fine-Tuning Problem?" |
| Jacobson, Liberati, Mattingly 2003, Nature 424, 1019–1021 (aug 2003) | **klopt** (met nuance) | 10.1038/nature01882 / astro-ph/0212190 | Crab, andere kanalen dan time-of-flight, ver voorbij Planck | Volledige tekst: η > −7×10⁻⁸, E_QG > 10²⁶ GeV, "at least seven orders of magnitude larger than the Planck energy". Nuance: dit is de **elektron**-parameter (max. elektronsnelheid < c), niet foton-time-of-flight. Abstract: "factor of 40 million". Oorspronkelijke titel in arXiv: "Lorentz violation and Crab synchrotron emission: a new constraint far beyond the Planck scale". |
| Jacobson & Mattingly 2001, PRD 64, 024028 (26 jun 2001) | **klopt deels** | 10.1103/PhysRevD.64.024028 / gr-qc/0007031 | "Einstein–aether (J&M 2001) after GW170817: \|c13\| ≤ 1e-15" | Referentie bestaat. Maar het paper beperkt de actie tot de antisymmetrische afgeleide ∇[a u b]; de volledige Einstein-aether-actie met c1..c4, waar Oost c13 voor beperkt, staat in Jacobson & Mattingly, "Einstein-aether waves", PRD 70, 024003 (2004), 10.1103/PhysRevD.70.024003 (alleen Crossref-metadata gecontroleerd, niet toegevoegd). Voorstel: citeer 2004 erbij of formuleer als "dynamical aether (JM 2001)". |
| Hořava 2009, PRD 79, 084008 (6 apr 2009) | **klopt** | 10.1103/PhysRevD.79.084008 / 0901.3775 | emergente "effective speed of light" | Abstract: "The effective speed of light, the Newton constant and the cosmological constant all emerge from relevant deformations …". De bijzin "known LIV problem (Liberati 2013)" is niet door mij nu getoetst. |
| Oost, Mukohyama, Wang 2018, PRD 97, 124023 (11 jun 2018) | **klopt** | 10.1103/PhysRevD.97.124023 / 1802.04303 | \|c13\| ≤ 1e-15 na GW170817 | Abstract: −3×10⁻¹⁵ < c_T − 1 < 7×10⁻¹⁶ geeft \|c13\| ≤ 10⁻¹⁵. Titel: "Constraints on Einstein-aether theory after GW170817". |
| Kostelecký & Mewes 2013, PRL 110, 201601 (14 mei 2013) | **klopt** | 10.1103/PhysRevLett.110.201601 / 1301.5367 | foton-termen helicity-afhankelijk (birefringent), begrensd door polarisatiedata | Het bedoelde paper is "Constraints on Relativity Violations from Gamma-Ray Bursts" (niet het fermion-paper). Abstract: GRB-polarisatie verbetert gevoeligheden voor foton-LV met een factor 10 tot 10⁶. Intro-tekst bevestigt birefringentie als hoofdsignatuur. Coëfficiëntwaarden niet gecontroleerd. |
| LVK, "GWTC-4.0: Tests of General Relativity. II. Parameterized Tests", arXiv:2603.19020 (v1 19 mrt 2026, v2 20 jul 2026) | **klopt deels** | geen DOI/tijdschriftverwijzing gevonden (ApJL Focus Issue, arXiv-comment) / 2603.19020 | "GWTC-4.0: m_g ≤ 1,92×10⁻²³ eV/c², geen dispersie" | Waarde en "geen bewijs voor dispersie" kloppen (abstract en tekst, 90%, α=0). Maar het is **niet de catalogus**: dat is arXiv:2508.18082 (ApJL 1004, 2, doi 10.3847/2041-8213/ae2c74). Label in v0.2 aanpassen naar "GWTC-4.0 Tests of GR II". Ook: dit paper citeert de herberekende GWTC-3.0-grens als 2,23×10⁻²³ (verbetering factor 1,16), terwijl het GWTC-3-paper (PRD 112, 084080, arXiv v3-abstract) 2,42×10⁻²³ geeft; v0.2 noemt 2,42 en dat klopt voor dat paper, maar de factor 1,92/2,42 ≈ 1,26 staat nergens. |

### C. references.bib (2026-12-05 23:00)
- Verwijderd: `peres1978` (met zijn NOTE-commentaar; vervangen door een REMOVED-regel zonder @-teken). GRW 1980 (`ghirardi1980`) blijft. Geen enkel .tex-bestand onder `/workspace/cosmicfirewall` citeert de sleutel; Knuth/Hopper/Dijkstra-kopieën bevatten hem nog.
- Toegevoegd (7): `collins2004`, `jacobson2003crab`, `jacobson2001`, `horava2009`, `oost2018`, `kostelecky2013grb`, `lvk2026gwtc4tgr2` (@misc, arXiv:2603.19020).
- Niet toegevoegd: Jacobson–Mattingly 2004, GWTC-4.0 catalogus (niet in v0.2 geciteerd).
- Commentaar bij `vasileiou2013` aangevuld met superluminale waarden en de ξ1-definitie.
- Aantal entries: 64 − 1 + 7 = **70**; pybtex 0.26.1 parset zonder fouten; geen regel met een @ buiten het begin van een entry (gecontroleerd). Back-up van de vorige versie: `verification/references.bib.before-2026-12-05-2230`.
