# GRB_LIV_SOURCES — gepubliceerde n=1 (lineaire) LIV time-of-flight-grenzen per GRB

*Marie Curie – Research & Factcheck · opgesteld 2026-12-05 (Europe/Amsterdam) · alles LOKAAL: niets gepost, gepusht of gecommit.*

**Regel:** elke waarde komt uit een bron die ik zelf heb geopend (PDF/GCN-pagina in `verification/grb-list/`), met pagina of tabel en letterlijk citaat. Tabelwaarden zijn overgenomen uit de gerenderde tabelpagina (transcriptie, naast de pdftotext-uitvoer gecontroleerd) en zo gemarkeerd. Wat ik niet kon lezen staat onderaan bij "Niet gelezen / ontbrekend". `E_Pl`-waarden die ik zelf uit GeV heb omgerekend (÷ 1,22×10^19 GeV) zijn als zodanig gemarkeerd.

## 1. Kort resultaat

- **6 GRB's** met positie (J2000) + z + n=1-grens voor beide tekens in minstens één analyse: 080916C, 090510, 090902B, 090926A (Vasileiou 2013), 190114C (MAGIC 2020), 221009A (LHAASO 2024). Daarnaast 29 analyse-rijen in totaal (zie §3), CSV heeft dezelfde velden.
- **6 onderling verschillende hemelrichtingen.** Kleinste hoek 22,6° (090902B–221009A), alle andere paren > 40°, grootste 153,0°. Positiefouten zijn arcseconden, dus de hoeken zijn ver boven de onzekerheid (§5).
- **Maar sterk is het alleen in twee richtingen.** Beide tekens > 1 E_Pl in een conservatieve analyse: alleen 090510 (Vasileiou Tab. V: 1,8 sub / 3,2 sup; Tab. IV is methode-afhankelijk, zie §6) en 221009A (LHAASO 8,2–9,0 E_Pl). De andere vier richtingen geven grenzen < 1 E_Pl (Tab. V: 0,11 tot 0,72 sub; 0,15 tot 0,32 sup; MAGIC 0,45–0,48). Die vier sluiten |ξ1|=1 dus niet uit.
- **Conventies zijn voor n=1 praktisch identiek** (zelfde E_Pl, zelfde teken-afspraak, zelfde groepssnelheid); de verschillen staan in §4.

## 2. GRB-posities en roodverschuivingen (één rij per GRB)

| GRB | RA, Dec (J2000, graden) | Bron positie | Onzekerheid | z | Bron z |
|---|---|---|---|---|---|
| 080916C | 119.8459, -56.63891 | GCN Circ. 8253 (Swift-XRT, Kennea; "possible afterglow"); https://gcn.nasa.gov/circulars/8253 | 8 arcsec (90%) | 4.35 ± 0.15 (photometrisch (GROND)) | Greiner et al. 2009, A&A 498, 89, arXiv:0902.0761 (arxiv_0902.0761.pdf p.1) |
| 090510 | 333.55271, -26.58266 | GCN Circ. 9339 (Swift-XRT enhanced, Goad/Evans); https://gcn.nasa.gov/circulars/9339 | 1.4 arcsec (90%) | 0.903 ± 0.003 (spectroscopisch) | GCN Circ. 9353; https://gcn.nasa.gov/circulars/9353 |
| 090902B | 264.93859, 27.32448 | GCN Circ. 9871 (Swift-XRT enhanced, Evans); https://gcn.nasa.gov/circulars/9871 | 2.1 arcsec (90%) | 1.822 (spectroscopisch (absorptielijnen)) | GCN Circ. 9873; https://gcn.nasa.gov/circulars/9873 |
| 090926A | 353.4007, -66.3239 | GCN Circ. 9936 (Swift-XRT (UVOT-enhanced), Vetere); https://gcn.nasa.gov/circulars/9936 | 1.5 arcsec (90%) | 2.1071 ± 0.0001 (spectroscopisch (X-shooter)) | D'Elia et al. 2010, A&A 523, A36, arXiv:1007.5357 (arxiv_1007.5357.pdf p.3); eerste GCN-waarde 2.1062 in GCN 9942 (https://gcn.nasa.gov/circulars/9942) |
| 190114C | 54.50499, -26.94657 | GCN Circ. 23704 (Swift-XRT enhanced, Osborne/Evans); https://gcn.nasa.gov/circulars/23704 | 1.4 arcsec (90%) | 0.4245 ± 0.0005 (spectroscopisch) | GCN Circ. 23708; https://gcn.nasa.gov/circulars/23708 |
| 221009A | 288.26452, 19.7735 | GCN Circ. 32632 (Swift-UVOT counterpart candidate, Dichiara et al.); https://gcn.nasa.gov/circulars/32632 | 0.61 arcsec (90%) | 0.151 (spectroscopisch) | GCN Circ. 32648; https://gcn.nasa.gov/circulars/32648 |

**Citaten posities** (letterlijk, uit de circulaire):

- **080916C** — "RA, Dec = 119.8459, -56.63891 which is equivalent to: RA (J2000): 07h 59m 23.0s Dec (J2000): -56d 38' 20.1" with an estimated uncertainty of 8 arcsec (radius, 90% confidence)."  
  Alternatief: LAT: GCN 8246 RA,Dec=119.88,-56.59 (90% r=0.13 deg) — "(RA,Dec=119.88, -56.59) with a 90% containment radius of 0.13 deg"
- **090510** — "RA, Dec = 333.55271, -26.58266 which is equivalent to: RA (J2000): 22h 14m 12.65s Dec (J2000): -26d 34' 57.6" with an uncertainty of 1.4 arcsec (radius, 90% confidence)."  
  Alternatief: LAT: GCN 9334 RA,Dec=333.400,-26.767 (7 arcmin stat.) — "(RA,Dec=333.400, -26.767) with an error radius of 7 arcmin (statistical only)."
- **090902B** — "RA, Dec = 264.93859, 27.32448 which is equivalent to: RA (J2000): 17h 39m 45.26s Dec (J2000): +27d 19' 28.1" with an uncertainty of 2.1 arcsec (radius, 90% confidence)."  
  Alternatief: LAT: GCN 9867 RA,Dec=265.00,27.33 (90% r=0.06 deg) — "(RA,Dec=265.00, 27.33) with a 90% containment radius of 0.06 deg"
- **090926A** — "RA, Dec =353.40070, -66.32390 which is equivalent to: RA (J2000): 23 33 36.18 Dec (J2000): -66 19 25.9 with an uncertainty of 1.5 arcsec (radius, 90% confidence)."  
  Alternatief: LAT: GCN 9934 RA,Dec=353.56,-66.34 (90% r=0.07 deg) — "(RA, Dec = 353.56, -66.34) with a 90% containment radius of 0.07 deg"
- **190114C** — "RA, Dec = 54.50499, -26.94657 which is equivalent to: RA (J2000): 03h 38m 1.20s Dec (J2000): -26d 56' 47.6" with an uncertainty of 1.4 arcsec (radius, 90% confidence)."
- **221009A** — "RA(J2000) = 19:13:03.48 = 288.26452 DEC(J2000) = +19:46:24.6 = 19.77350 with a 90%-confidence error radius of about 0.61 arc sec."  
  Alternatief: XRT (same GCN): 288.2643, 19.7712 (5.6 arcsec); LAT: GCN 32637 RA,Dec=288.21,19.73 (J2000, 90% r=0.09 deg) — "RA, Dec = 288.21, 19.73 (J2000) with an error radius of 0.09 deg"

**Citaten roodverschuiving:**

- **080916C** — "The afterglow photometric redshift of z = 4.35 ± 0.15" (Greiner et al. 2009, A&A 498, 89, arXiv:0902.0761 (arxiv_0902.0761.pdf p.1))
- **090510** — "which we identify as [OII] and Hbeta at a common redshift of z=0.903 +/- 0.003." (GCN Circ. 9353; https://gcn.nasa.gov/circulars/9353)
- **090902B** — "All these features are consistent with a redshift of z = 1.822," (GCN Circ. 9873; https://gcn.nasa.gov/circulars/9873)
- **090926A** — "value of z = 2.1071 ± 0.0001" (D'Elia et al. 2010, A&A 523, A36, arXiv:1007.5357 (arxiv_1007.5357.pdf p.3); eerste GCN-waarde 2.1062 in GCN 9942 (https://gcn.nasa.gov/circulars/9942))
- **190114C** — "we refine to z = 0.4245 +/- 0.0005" (GCN Circ. 23708; https://gcn.nasa.gov/circulars/23708)
- **221009A** — "at a redshift of z = 0.151." (GCN Circ. 32648; https://gcn.nasa.gov/circulars/32648)

Opmerking positie-epoche: de LAT-circulaires (8246, 9334, 9867, 9934) noemen de epoche niet; alleen de Swift-circulaires (8253, 9339, 9871, 9936, 23704, 32632) en 32637 (LAT, "(J2000)") noemen J2000 expliciet. Daarom is de Swift-positie de hoofdwaarde. Het verschil tussen LAT- en Swift-positie is 0,05° tot 0,23° (berekend), verwaarloosbaar voor richtingen op graden-schaal.

## 3. n=1-grenzen (één rij per GRB × analyse)

Eenheden exact zoals in de bron (kolom "afgedrukt"); `E_Pl`-kolommen zijn de afgedrukte waarde of (gemarkeerd) mijn omrekening. "sub" = subluminaal (s=+1, fotonsnelheid daalt met E), "sup" = superluminaal (s=−1). Alle grenzen zijn onderste grenzen op E_QG,1.

| ID | GRB | Analyse | Methode | sub 95% (afgedrukt) | sup 95% (afgedrukt) | sub in E_Pl | sup in E_Pl | zijdigheid |
|---|---|---|---|---|---|---|---|---|
| R01 | 080916C | Vasileiou 2013 Tab. IV, PairView | PairView | 0.11 [E_Pl (afgedrukt)] | 18 [E_Pl (afgedrukt)] | 0.11 | 18 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R02 | 080916C | Vasileiou 2013 Tab. IV, SMM | SMM | 0.09 [E_Pl (afgedrukt)] | 5.4 [E_Pl (afgedrukt)] | 0.09 | 5.4 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R03 | 080916C | Vasileiou 2013 Tab. IV, ML (calibrated) | ML (calibrated) (limieten uit gekalibreerde ML-CI's) | 0.22 [E_Pl (afgedrukt)] | 0.2 [E_Pl (afgedrukt)] | 0.22 | 0.2 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R13 | 080916C | Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte) | gemiddelde PV/SMM/ML op CI's van τ_LIV (conservatief, intrinsiek meegenomen) | 0.11 [E_Pl (afgedrukt)] | 0.32 [E_Pl (afgedrukt)] | 0.11 | 0.32 | eenzijdig per teken (s=+1 / s=-1) |
| R04 | 090510 | Vasileiou 2013 Tab. IV, PairView | PairView | 7.6 [E_Pl (afgedrukt)] | 0.56 [E_Pl (afgedrukt)] | 7.6 | 0.56 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R05 | 090510 | Vasileiou 2013 Tab. IV, SMM | SMM | 5.9 [E_Pl (afgedrukt)] | 0.57 [E_Pl (afgedrukt)] | 5.9 | 0.57 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R06 | 090510 | Vasileiou 2013 Tab. IV, ML (calibrated) | ML (calibrated) (limieten uit gekalibreerde ML-CI's) | 5.2 [E_Pl (afgedrukt)] | 11 [E_Pl (afgedrukt)] | 5.2 | 11 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R14 | 090510 | Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte) | gemiddelde PV/SMM/ML op CI's van τ_LIV (conservatief, intrinsiek meegenomen) | 1.8 [E_Pl (afgedrukt)] | 3.2 [E_Pl (afgedrukt)] | 1.8 | 3.2 | eenzijdig per teken (s=+1 / s=-1) |
| R17 | 090510 | Abdo 2009 Nature Tab. 2, limit (a) | enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens) | >1.19 [M_QG,1/M_Planck (afgedrukt)] | —  | 1.19 | — | alleen subluminaal (s_n=+1, positieve vertraging) |
| R18 | 090510 | Abdo 2009 Nature Tab. 2, limit (b) | enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens) | >3.42 [M_QG,1/M_Planck (afgedrukt)] | —  | 3.42 | — | alleen subluminaal (s_n=+1, positieve vertraging) |
| R19 | 090510 | Abdo 2009 Nature Tab. 2, limit (c) | enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens) | >5.63 [M_QG,1/M_Planck (afgedrukt)] | —  | 5.63 | — | alleen subluminaal (s_n=+1, positieve vertraging) |
| R20 | 090510 | Abdo 2009 Nature Tab. 2, limit (d) | enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens) | >10.0 [M_QG,1/M_Planck (afgedrukt)] | —  | 10.0 | — | alleen subluminaal (s_n=+1, positieve vertraging) |
| R21 | 090510 | Abdo 2009 Nature Tab. 2, limit (e) | enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens) | >102 [M_QG,1/M_Planck (afgedrukt)] | >102 [M_QG,1/M_Planck (afgedrukt)] | 102 | 102 | beide tekens (s_n=±1) met dezelfde waarde |
| R22 | 090510 | Abdo 2009 Nature Tab. 2, limit (f) | enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens) | —  | >1.33 [M_QG,1/M_Planck (afgedrukt)] | — | 1.33 | alleen superluminaal (s_n=−1) |
| R23 | 090510 | Abdo 2009 Nature Tab. 2, limit (g) | spectrale-lag / dispersie van >1 GeV pieken (99%) | >1.22 [M_QG,1/M_Planck (afgedrukt)] | >1.22 [M_QG,1/M_Planck (afgedrukt)] | 1.22 | 1.22 | beide tekens (s_n=±1) met dezelfde waarde |
| R07 | 090902B | Vasileiou 2013 Tab. IV, PairView | PairView | 0.17 [E_Pl (afgedrukt)] | 0.38 [E_Pl (afgedrukt)] | 0.17 | 0.38 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R08 | 090902B | Vasileiou 2013 Tab. IV, SMM | SMM | 0.15 [E_Pl (afgedrukt)] | 0.86 [E_Pl (afgedrukt)] | 0.15 | 0.86 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R09 | 090902B | Vasileiou 2013 Tab. IV, ML (calibrated) | ML (calibrated) (limieten uit gekalibreerde ML-CI's) | 0.12 [E_Pl (afgedrukt)] | 0.37 [E_Pl (afgedrukt)] | 0.12 | 0.37 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R15 | 090902B | Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte) | gemiddelde PV/SMM/ML op CI's van τ_LIV (conservatief, intrinsiek meegenomen) | 0.11 [E_Pl (afgedrukt)] | 0.32 [E_Pl (afgedrukt)] | 0.11 | 0.32 | eenzijdig per teken (s=+1 / s=-1) |
| R10 | 090926A | Vasileiou 2013 Tab. IV, PairView | PairView | —  | 0.24 [E_Pl (afgedrukt)] | — | 0.24 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R11 | 090926A | Vasileiou 2013 Tab. IV, SMM | SMM | 8 [E_Pl (afgedrukt)] | 0.2 [E_Pl (afgedrukt)] | 8 | 0.2 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R12 | 090926A | Vasileiou 2013 Tab. IV, ML (calibrated) | ML (calibrated) (limieten uit gekalibreerde ML-CI's) | 1.2 [E_Pl (afgedrukt)] | 0.17 [E_Pl (afgedrukt)] | 1.2 | 0.17 | eenzijdig per teken: onderste grens op E_QG,1 voor s=+1 (sub) en apart voor s=-1 (sup); "CL values are one-sided" |
| R16 | 090926A | Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte) | gemiddelde PV/SMM/ML op CI's van τ_LIV (conservatief, intrinsiek meegenomen) | 0.72 [E_Pl (afgedrukt)] | 0.15 [E_Pl (afgedrukt)] | 0.72 | 0.15 | eenzijdig per teken (s=+1 / s=-1) |
| R28 | 190114C | MAGIC PRL 125, 021301 Tab. I, Theoretical LC model (bias-gecorrigeerd, CI gekalibreerd) | maximum likelihood (theoretische intrinsieke lichtkromme, ref. [19]) | 0.58 [10^19 GeV (afgedrukt)] | 0.55 [10^19 GeV (afgedrukt)] | 0.48 * | 0.45 * | eenzijdig per teken |
| R29 | 190114C | MAGIC PRL 125, 021301 Tab. I, Minimal (step-function) LC model | maximum likelihood (minimale stapfunctie-lichtkromme) | 0.28 [10^19 GeV (afgedrukt)] | —  | 0.23 * | — | ALLEEN subluminaal; "Only upper limits can be set with the minimal approach" |
| R24 | 221009A | LHAASO PRL 133, 071501 Tab. I, CCF (cross-correlation) | CCF (cross-correlation) | 0.6 [10^20 GeV (afgedrukt)] | 0.7 [10^20 GeV (afgedrukt)] | 4.92 * | 5.74 * | eenzijdig per teken (η^LL=-0.18 ↔ superluminaal, η^UL=0.20 ↔ subluminaal) |
| R25 | 221009A | LHAASO PRL 133, 071501 Tab. I, ML (MINOS) | ML (MINOS) | 1.0 [10^20 GeV (afgedrukt)] | 1.1 [10^20 GeV (afgedrukt)] | 8.20 * | 9.02 * | eenzijdig per teken (η^LL=-0.11 ↔ superluminaal, η^UL=0.12 ↔ subluminaal) |
| R26 | 221009A | LHAASO PRL 133, 071501 Tab. I, ML (Calibrated) | ML (Calibrated) | 1.1 [10^20 GeV (afgedrukt)] | 1.0 [10^20 GeV (afgedrukt)] | 9.02 * | 8.20 * | eenzijdig per teken (η^LL=-0.12 ↔ superluminaal, η^UL=0.11 ↔ subluminaal) |
| R27 | 221009A | Piran & Ofengeim 2024 (onafhankelijke herberekening op publieke LHAASO-data; zelfde richting als LHAASO-rij) | ToF-fit op publieke LHAASO 0.2–7 TeV data | 5.9 [E_Pl (afgedrukt)] | 6.2 [E_Pl (afgedrukt)] | 5.9 | 6.2 | eenzijdig per teken |

`*` = door mij omgerekend (GeV ÷ 1,22×10^19), niet als E_Pl in de bron afgedrukt. Vasileiou-rijen: de 99,5%-waarden staan in de CSV (kolommen `n1_sub_99.5pct…`).

### Energiebereik, tijdvenster en citaat per rij

**R01 · 080916C · Vasileiou 2013 Tab. IV, PairView**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); PairView: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=59 (n=1)  
- Tijdvenster: 3.53–7.89 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 080916C / PairView: sub 95%=0.11, 99.5%=0.081; sup 95%=18, 99.5%=0.33 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R02 · 080916C · Vasileiou 2013 Tab. IV, SMM**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); SMM: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=59 (n=1)  
- Tijdvenster: 3.53–7.89 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 080916C / SMM: sub 95%=0.09, 99.5%=0.067; sup 95%=5.4, 99.5%=0.31 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R03 · 080916C · Vasileiou 2013 Tab. IV, ML (calibrated)**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); ML: events in [Ecut, Emax], Ecut=100 MeV, Nfit=59 (n=1) (Tab. II p.13; Sec. V)  
- Tijdvenster: 3.53–7.89 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 080916C / ML (calibrated): sub 95%=0.22, 99.5%=0.2; sup 95%=0.2, 99.5%=0.18 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R13 · 080916C · Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte)**  
- Energiebereik: zie Tab. IV-rij (dataset E ≥ 30 MeV, geen max-cut)  
- Tijdvenster: 3.53–7.89 s (n=1, alle methoden)  
- CL: 95%  
- Bron: Vasileiou et al. 2013 (arxiv_1305.3463.pdf p.18, TABLE V)  
- Citaat: "TABLE V. Our 95% CL lower limits on EQG , averaged over the three methods and calculated using the CIs on τLIV (i.e., taking into account GRB-intrinsic effects). Rij 080916C: n=1 s=+1: 0.11; s=-1: 0.32 (transcriptie)."  

**R04 · 090510 · Vasileiou 2013 Tab. IV, PairView**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); PairView: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=157 (n=1)  
- Tijdvenster: -0.01–3.11 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090510 / PairView: sub 95%=7.6, 99.5%=1.3; sup 95%=0.56, 99.5%=0.48 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R05 · 090510 · Vasileiou 2013 Tab. IV, SMM**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); SMM: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=157 (n=1)  
- Tijdvenster: -0.01–3.11 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090510 / SMM: sub 95%=5.9, 99.5%=1.2; sup 95%=0.57, 99.5%=0.48 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R06 · 090510 · Vasileiou 2013 Tab. IV, ML (calibrated)**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); ML: events in [Ecut, Emax], Ecut=150 MeV, Nfit=118 (n=1) (Tab. II p.13; Sec. V)  
- Tijdvenster: -0.01–3.11 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090510 / ML (calibrated): sub 95%=5.2, 99.5%=4.2; sup 95%=11, 99.5%=3.6 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R14 · 090510 · Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte)**  
- Energiebereik: zie Tab. IV-rij (dataset E ≥ 30 MeV, geen max-cut)  
- Tijdvenster: -0.01–3.11 s (n=1, alle methoden)  
- CL: 95%  
- Bron: Vasileiou et al. 2013 (arxiv_1305.3463.pdf p.18, TABLE V)  
- Citaat: "TABLE V. Our 95% CL lower limits on EQG , averaged over the three methods and calculated using the CIs on τLIV (i.e., taking into account GRB-intrinsic effects). Rij 090510: n=1 s=+1: 1.8; s=-1: 3.2 (transcriptie)."  
- Let op: Gemiddelde over drie methoden; dit is de meest conservatieve set (MCRF: aan te raden voor een toets die kan falen).  

**R17 · 090510 · Abdo 2009 Nature Tab. 2, limit (a)**  
- Energiebereik: 31 GeV foton (1σ-ondergrens 28.0 GeV) vs. E_l-referentie; zie Tab. 2  
- Tijdvenster: tstart−T0 = -30 ms; Limit op |Δt| <859; reden: start of any <1 MeV emission  
- CL: niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (a): tstart−T0=-30; |Δt| <859; "start of any <1 MeV emission"; Valid for s_n = 1; Lower limit on M_QG,1/M_Planck >1.19 (transcriptie uit gerenderde tabel p.16)."  

**R18 · 090510 · Abdo 2009 Nature Tab. 2, limit (b)**  
- Energiebereik: 31 GeV foton (1σ-ondergrens 28.0 GeV) vs. E_l-referentie; zie Tab. 2  
- Tijdvenster: tstart−T0 = 530 ms; Limit op |Δt| <299; reden: start of main <1 MeV emission  
- CL: niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (b): tstart−T0=530; |Δt| <299; "start of main <1 MeV emission"; Valid for s_n = 1; Lower limit on M_QG,1/M_Planck >3.42 (transcriptie uit gerenderde tabel p.16)."  

**R19 · 090510 · Abdo 2009 Nature Tab. 2, limit (c)**  
- Energiebereik: 31 GeV foton (1σ-ondergrens 28.0 GeV) vs. E_l-referentie; zie Tab. 2  
- Tijdvenster: tstart−T0 = 648 ms; Limit op |Δt| <181; reden: start of main >0.1 GeV emission  
- CL: niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (c): tstart−T0=648; |Δt| <181; "start of main >0.1 GeV emission"; Valid for s_n = 1; Lower limit on M_QG,1/M_Planck >5.63 (transcriptie uit gerenderde tabel p.16)."  

**R20 · 090510 · Abdo 2009 Nature Tab. 2, limit (d)**  
- Energiebereik: 31 GeV foton (1σ-ondergrens 28.0 GeV) vs. E_l-referentie; zie Tab. 2  
- Tijdvenster: tstart−T0 = 730 ms; Limit op |Δt| <99; reden: start of >1 GeV emission  
- CL: niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (d): tstart−T0=730; |Δt| <99; "start of >1 GeV emission"; Valid for s_n = 1; Lower limit on M_QG,1/M_Planck >10.0 (transcriptie uit gerenderde tabel p.16)."  

**R21 · 090510 · Abdo 2009 Nature Tab. 2, limit (e)**  
- Energiebereik: 31 GeV foton (1σ-ondergrens 28.0 GeV) vs. E_l-referentie; zie Tab. 2  
- Tijdvenster: tstart−T0 = — ms; Limit op |Δt| <10; reden: association with <1 MeV spike  
- CL: niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (e): tstart−T0=—; |Δt| <10; "association with <1 MeV spike"; Valid for s_n = ±1; Lower limit on M_QG,1/M_Planck >102 (transcriptie uit gerenderde tabel p.16)."  

**R22 · 090510 · Abdo 2009 Nature Tab. 2, limit (f)**  
- Energiebereik: 31 GeV foton (1σ-ondergrens 28.0 GeV) vs. E_l-referentie; zie Tab. 2  
- Tijdvenster: tstart−T0 = — ms; Limit op |Δt| <19; reden: If 0.75 GeV γ-ray from 1st spike  
- CL: niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (f): tstart−T0=—; |Δt| <19; "If 0.75 GeV γ-ray from 1st spike"; Valid for s_n = -1; Lower limit on M_QG,1/M_Planck >1.33 (transcriptie uit gerenderde tabel p.16)."  

**R23 · 090510 · Abdo 2009 Nature Tab. 2, limit (g)**  
- Energiebereik: fotonen >100 MeV (>1 GeV spikes)  
- Tijdvenster: tstart−T0 = |Δt/ΔE|<30 ms/GeV ms; Limit op |Δt| ; reden: lag analysis of >1 GeV spikes  
- CL: 99%  
- Bron: Abdo et al. 2009, Nature 462, 331, DOI 10.1038/nature08574, arXiv:0908.1832 (arxiv_0908.1832.pdf p.16, Table 2)  
- Citaat: "Table 2 | Limits on Lorentz Invariance Violation. Rij (g): tstart−T0=|Δt/ΔE|<30 ms/GeV; |Δt| ; "lag analysis of >1 GeV spikes"; Valid for s_n = ±1; Lower limit on M_QG,1/M_Planck >1.22 (transcriptie uit gerenderde tabel p.16)."  
- Let op: CL 99% (|Δt/ΔE|<30 ms/GeV at 99%), spectrale-lag, geen enkel-foton  

**R07 · 090902B · Vasileiou 2013 Tab. IV, PairView**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); PairView: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=111 (n=1)  
- Tijdvenster: 5.79–14.22 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090902B / PairView: sub 95%=0.17, 99.5%=0.13; sup 95%=0.38, 99.5%=0.2 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R08 · 090902B · Vasileiou 2013 Tab. IV, SMM**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); SMM: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=111 (n=1)  
- Tijdvenster: 5.79–14.22 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090902B / SMM: sub 95%=0.15, 99.5%=0.11; sup 95%=0.86, 99.5%=0.28 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R09 · 090902B · Vasileiou 2013 Tab. IV, ML (calibrated)**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); ML: events in [Ecut, Emax], Ecut=150 MeV, Nfit=87 (n=1) (Tab. II p.13; Sec. V)  
- Tijdvenster: 5.79–14.22 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090902B / ML (calibrated): sub 95%=0.12, 99.5%=0.074; sup 95%=0.37, 99.5%=0.11 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  

**R15 · 090902B · Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte)**  
- Energiebereik: zie Tab. IV-rij (dataset E ≥ 30 MeV, geen max-cut)  
- Tijdvenster: 5.79–14.22 s (n=1, alle methoden)  
- CL: 95%  
- Bron: Vasileiou et al. 2013 (arxiv_1305.3463.pdf p.18, TABLE V)  
- Citaat: "TABLE V. Our 95% CL lower limits on EQG , averaged over the three methods and calculated using the CIs on τLIV (i.e., taking into account GRB-intrinsic effects). Rij 090902B: n=1 s=+1: 0.11; s=-1: 0.32 (transcriptie)."  

**R10 · 090926A · Vasileiou 2013 Tab. IV, PairView**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); PairView: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=60 (n=1)  
- Tijdvenster: 8.92–10.77 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090926A / PairView: sub 95%=-, 99.5%=0.55; sup 95%=0.24, 99.5%=0.18 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  
- Let op: Auteurs: n=1-CI's "offset to a degree that their edges ... very close to zero (e.g., GRB 090926A)"; sub-limieten "suspiciously strong (SMM) or ... could not be calculated at all (PV)". Beschouw 090926A-sub-waarden als verdacht (p.15). Bij 090926A PairView sub 95%: tabel geeft "–" (niet berekenbaar).  

**R11 · 090926A · Vasileiou 2013 Tab. IV, SMM**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); SMM: events E>100 MeV (voetnoot 9-10 p.12 + Tab. II), N100=60 (n=1)  
- Tijdvenster: 8.92–10.77 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090926A / SMM: sub 95%=8, 99.5%=0.35; sup 95%=0.2, 99.5%=0.12 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  
- Let op: Auteurs: n=1-CI's "offset to a degree that their edges ... very close to zero (e.g., GRB 090926A)"; sub-limieten "suspiciously strong (SMM) or ... could not be calculated at all (PV)". Beschouw 090926A-sub-waarden als verdacht (p.15).  

**R12 · 090926A · Vasileiou 2013 Tab. IV, ML (calibrated)**  
- Energiebereik: dataset E ≥ 30 MeV (rec.), geen max-cut (Sec. III, p.4); ML: events in [Ecut, Emax], Ecut=120 MeV, Nfit=48 (n=1) (Tab. II p.13; Sec. V)  
- Tijdvenster: 8.92–10.77 s (n=1, alle methoden)  
- CL: 95% (ook 99.5% in aparte kolom)  
- Bron: Vasileiou et al. 2013, PRD 87, 122001, arXiv:1305.3463v1 (arxiv_1305.3463.pdf p.15, TABLE IV)  
- Citaat: "TABLE IV. Lower Limits on EQG for linear (n=1) and quadratic (n=2) LIV for the subluminal (s± =+1) and superluminal (s± =-1) cases. The CL values are one-sided. Rij 090926A / ML (calibrated): sub 95%=1.2, 99.5%=0.45; sup 95%=0.17, 99.5%=0.15 (transcriptie uit gerenderde tabel p.15; "–" = niet gegeven)."  
- Let op: Auteurs: n=1-CI's "offset to a degree that their edges ... very close to zero (e.g., GRB 090926A)"; sub-limieten "suspiciously strong (SMM) or ... could not be calculated at all (PV)". Beschouw 090926A-sub-waarden als verdacht (p.15).  

**R16 · 090926A · Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte)**  
- Energiebereik: zie Tab. IV-rij (dataset E ≥ 30 MeV, geen max-cut)  
- Tijdvenster: 8.92–10.77 s (n=1, alle methoden)  
- CL: 95%  
- Bron: Vasileiou et al. 2013 (arxiv_1305.3463.pdf p.18, TABLE V)  
- Citaat: "TABLE V. Our 95% CL lower limits on EQG , averaged over the three methods and calculated using the CIs on τLIV (i.e., taking into account GRB-intrinsic effects). Rij 090926A: n=1 s=+1: 0.72; s=-1: 0.15 (transcriptie)."  

**R28 · 190114C · MAGIC PRL 125, 021301 Tab. I, Theoretical LC model (bias-gecorrigeerd, CI gekalibreerd)**  
- Energiebereik: E_est 300–1955 GeV (N_ON=726, N_OFF=119)  
- Tijdvenster: t = 62–1212 s na T0  
- CL: 95%  
- Bron: MAGIC Collab. 2020, PRL 125, 021301, DOI 10.1103/PhysRevLett.125.021301, arXiv:2001.09728v4 (arxiv_2001.09728.pdf p.6, Table I)  
- Citaat: "Our results for the linear modification of the photon dispersion relation EQG,1 > 0.58 × 10^19 GeV (EQG,1 > 0.55 × 10^19 GeV) for the subluminal (superluminal) case are approximately a factor 4 (7) below the most constraining lower limits on EQG,1 obtained from TOF method on GRB 090510 [10]."  
- Let op: Beide grenzen < 1 E_Pl: dit is dus geen uitsluiting van |ξ1|=1, wel een richtingspunt.  

**R29 · 190114C · MAGIC PRL 125, 021301 Tab. I, Minimal (step-function) LC model**  
- Energiebereik: E_est 300–1955 GeV  
- Tijdvenster: t = 62–1212 s na T0  
- CL: 95%  
- Bron: MAGIC 2020 (arxiv_2001.09728.pdf p.6, Table I)  
- Citaat: "Table I caption: "... Only upper limits can be set with the minimal approach (see text)." Rij E_QG,1 [10^19 GeV] Minimal: subl. 0.28 (transcriptie uit gerenderde tabel)."  
- Let op: Eenzijdig (alleen sub).  

**R24 · 221009A · LHAASO PRL 133, 071501 Tab. I, CCF (cross-correlation)**  
- Energiebereik: LHAASO-WCDA, 0.2–7 TeV dataset; 10 Nhit-segmenten met mediaan 0.354–1.601 TeV; lags t.o.v. Seg0  
- Tijdvenster: 232–400 s na T0 (GBM)  
- CL: 95%  
- Bron: Cao et al. (LHAASO) 2024, PRL 133, 071501, DOI 10.1103/PhysRevLett.133.071501, arXiv:2402.06009v3 (arxiv_2402.06009v3.pdf p.6, TABLE I)  
- Citaat: "TABLE I: Values for the best fits (BF) and the 95% lower (LL) and upper (UL) limits, provided for the dimensionless LIV parameter ηn using both the CCF and ML methods. Additionally, the 95% confidence level (CL) lower limits on the quantum gravity (QG) energy scale EQG for the linear (n = 1) and quadratic (n = 2) cases are listed. Rij E_QG,1 [10^20 GeV]: superluminal 0.7, subluminal 0.6 (CCF (cross-correlation)) (transcriptie uit gerenderde tabel)."  

**R25 · 221009A · LHAASO PRL 133, 071501 Tab. I, ML (MINOS)**  
- Energiebereik: LHAASO-WCDA, 0.2–7 TeV dataset; 10 Nhit-segmenten met mediaan 0.354–1.601 TeV; lags t.o.v. Seg0  
- Tijdvenster: 232–400 s na T0 (GBM)  
- CL: 95%  
- Bron: Cao et al. (LHAASO) 2024, PRL 133, 071501, DOI 10.1103/PhysRevLett.133.071501, arXiv:2402.06009v3 (arxiv_2402.06009v3.pdf p.6, TABLE I)  
- Citaat: "TABLE I: Values for the best fits (BF) and the 95% lower (LL) and upper (UL) limits, provided for the dimensionless LIV parameter ηn using both the CCF and ML methods. Additionally, the 95% confidence level (CL) lower limits on the quantum gravity (QG) energy scale EQG for the linear (n = 1) and quadratic (n = 2) cases are listed. Rij E_QG,1 [10^20 GeV]: superluminal 1.1, subluminal 1.0 (ML (MINOS)) (transcriptie uit gerenderde tabel)."  
- Let op: Sub/sup-toewijzing verschilt per kolom (MINOS: sup 1.1/sub 1.0; Calibrated: sup 1.0/sub 1.1). Samenvattingstekst noemt "E_QG,1 > 1.0×10^20 GeV (1.1×10^20) subluminal (superluminal)" = MINOS. Abstract zegt "E_QG,1 > 10 times of E_Pl", wat niet past bij 8.2–9.0 E_Pl (met E_Pl=1.22×10^19 GeV) in Tab. I.  

**R26 · 221009A · LHAASO PRL 133, 071501 Tab. I, ML (Calibrated)**  
- Energiebereik: LHAASO-WCDA, 0.2–7 TeV dataset; 10 Nhit-segmenten met mediaan 0.354–1.601 TeV; lags t.o.v. Seg0  
- Tijdvenster: 232–400 s na T0 (GBM)  
- CL: 95%  
- Bron: Cao et al. (LHAASO) 2024, PRL 133, 071501, DOI 10.1103/PhysRevLett.133.071501, arXiv:2402.06009v3 (arxiv_2402.06009v3.pdf p.6, TABLE I)  
- Citaat: "TABLE I: Values for the best fits (BF) and the 95% lower (LL) and upper (UL) limits, provided for the dimensionless LIV parameter ηn using both the CCF and ML methods. Additionally, the 95% confidence level (CL) lower limits on the quantum gravity (QG) energy scale EQG for the linear (n = 1) and quadratic (n = 2) cases are listed. Rij E_QG,1 [10^20 GeV]: superluminal 1.0, subluminal 1.1 (ML (Calibrated)) (transcriptie uit gerenderde tabel)."  

**R27 · 221009A · Piran & Ofengeim 2024 (onafhankelijke herberekening op publieke LHAASO-data; zelfde richting als LHAASO-rij)**  
- Energiebereik: 0.2–7 TeV (publieke LHAASO-data)  
- Tijdvenster: zie paper  
- CL: 95% (aangenomen; in abstract niet expliciet gelezen — niet gecontroleerd)  
- Bron: Piran & Ofengeim, PRD 109, L081501 (2024) (volgens LHAASO ref. [51]), arXiv:2308.03031v3 (arxiv_2308.03031v3.pdf p.1, abstract)  
- Citaat: "For a linear (n = 1) dependence of the photon velocity on energy, we find a lower limit on the subluminal (superluminal) LIV scale of 5.9(6.2) Epl ."  
- Let op: Alleen abstract gelezen; geen tabel/CL/eq-conventie vastgesteld. Zelfde bron-richting als LHAASO: telt niet als extra hemelrichting.  

## 4. Conventies per paper (dispersieformule letterlijk)

Formules in wiskundige notatie zijn getranscribeerd van de gerenderde pagina; de omringende zinnen zijn letterlijk uit de tekst.

**C-V — Vasileiou et al. 2013 (arXiv:1305.3463v1, p.3):** *E² ≃ p²c² × [1 − Σ_{n=1}^∞ s± (E/E_QG)^n]* (Eq. 1); groepssnelheid *u_ph(E) = ∂E/∂p ≃ c × [1 − s± (n+1)/2 (E/E_QG)^n]* (Eq. 2); *τ_n ≡ Δt/(E_h^n − E_l^n) ≃ s± (1+n)/(2H0) · κ_n / E_QG^n* (Eq. 3), *κ_n ≡ ∫₀^z (1+z')^n / √(Ω_Λ + Ω_M(1+z')³) dz'* (Eq. 4). Letterlijk: "s± is the “sign of LIV”, a theory-dependent factor equal to +1 (−1) for a decrease (increase) in photon speed with an increasing photon energy (also referred to as the “subluminal” and “superluminal” cases)". E_Pl ≡ √(ħc⁵/G) ≃ 1,22×10^19 GeV (p.1). Kosmologie: Ω_M=0,272, Ω_Λ=0,728 (WMAP7), H0 = 73,8 ± 2,4 km/s/Mpc (p.4). Grenzen in Tab. IV/V zijn in eenheden E_Pl voor n=1 en 10^10 GeV voor n=2, en gelden voor een **richtingsonafhankelijke** dispersie (één E_QG per GRB). Een richtingsafhankelijke SME-parametrisatie (Eq. 5, spin-gewogen harmonischen) wordt alleen voor **d=6 (n=2)** beperkt (Tab. VI, niet overgenomen). Letterlijk, p.3: "in this paper and when working within the given assumptions of the SME framework, we proceed assuming that the d = 5 terms are either zero or dominated by the higher-order terms" (reden die zij geven: Myers & Pospelov, d=5 met ijk- en rotatie-invariantie ⇒ vacuüm-dubbelbreking).

**C-L — LHAASO 2024 (arXiv:2402.06009v3, p.2):** *E² ≃ p²c² [1 − Σ s (E/E_QG,n)^n]* (Eq. 1); *v(E) ≈ c [1 − s (n+1)/2 (E/E_QG,n)^n]* (Eq. 2); *Δt_LIV = s (n+1)/2 · (E_h^n − E_l^n)/E_QG,n^n · ∫₀^z (1+z')^n/H(z') dz'* (Eq. 3); letterlijk: "η1 = sE_Pl/E_QG,1" (Eq. 4), "η2 = 10^−15 × sE_Pl²/E_QG,2²" (Eq. 5, zo afgedrukt). E_Pl = √(ħc⁵/G) ≃ 1,22×10^19 GeV. Kosmologie: H0 = 67,36 km/s/Mpc, Ω_m = 0,315, Ω_Λ = 1 − Ω_m.

**C-M — MAGIC 2020 (arXiv:2001.09728v4, p.2):** zelfde vorm als C-L (E² ≃ p²c²[1 − Σ s(E/E_QG,n)^n]; v_γ ≃ 1 − s (n+1)/2 (E/E_QG,n)^n in c=1), "which can be subluminal or superluminal, for s = +1 or s = −1, respectively"; "η1 = s E_Pl/E_QG,1"; η2 met factor 10^−16 (andere prefactor dan LHAASO, alleen n=2). E_Pl ≈ 1,22×10^19 GeV. Kosmologie: H0 = 70 km/s/Mpc, Ω_Λ = 0,7, Ω_m = 0,3.

**C-A — Abdo et al. 2009 Nature (arXiv:0908.1832, p.11):** massa-notatie *M_QG,n c²* i.p.v. E_QG; letterlijk: "For linear LIV (n = 1), this induces a difference Δt = (ΔE/M_QG,1c²)D/c in the arrival time of photons emitted simultaneously at a distance D from us" en "(at cosmological distances this simple expression is somewhat modified; see Supplementary Information 6-A)" — die bijlage staat niet in de gelezen PDF. M_Planck ≈ 1,22×10^19 GeV. Kosmologie: [Ω_Λ, Ω_M, h] = [0,73, 0,27, 0,71] (p.8). s_n=+1 betekent positieve tijdvertraging (v_ph < c), s_n=−1 negatief (v_ph > c).

**C-P — Piran & Ofengeim 2024 (arXiv:2308.03031v3):** alleen abstract gelezen; conventie niet vastgesteld. E_Pl ≈ 1,22×10^19 GeV (uit de tekst).

**Wat verschilt (en wat niet):**

1. **Voor n=1 zijn C-V, C-L en C-M gelijk** in wat Emmy nodig heeft: v/c = 1 − s·E/E_QG,1 (de factor (n+1)/2 is 1 bij n=1), zelfde E_Pl = 1,22×10^19 GeV, s=+1 ⇔ subluminaal. Rechtstreeks aansluitbaar: ξ1 ≡ η1 = s·E_Pl/E_QG,1 (C-L, C-M); in C-V is |η1| = 1/(grens in E_Pl).
2. **Kosmologie (H0, Ω)** verschilt per paper: 73,8 / 67,36 / 70 / 71 km/s/Mpc. Dit schaalt de afstandsfactor κ1/H0 (orde 10%); ik heb het effect niet doorgerekend.
3. **η2-prefactor:** 10^−15 (LHAASO) tegen 10^−16 (MAGIC). Geldt alleen voor n=2.
4. **Abdo 2009 is een ander soort grens:** enkel-foton-grenzen met conservatieve 1σ-ondergrenzen op E (28,0 GeV) en z (0,900), geen statistische 95%-CL (alleen (g) is 99%). De gebruikte kosmologische correctie (SI 6-A) is niet gelezen. Niet één-op-één vergelijkbaar met een 95%-CL-grens.
5. **Eenzijdigheid:** Vasileiou, LHAASO en MAGIC geven per teken een eenzijdige onderste grens. Abdo (e) en (g) geven één waarde voor beide tekens; (a)–(d) alleen sub, (f) alleen sup. MAGIC-"Minimal" geeft alleen sub.
6. **Vasileiou Tab. IV vs Tab. V:** Tab. IV is "total degree of dispersion" (GRB-intrinsiek niet afgetrokken); Tab. V houdt expliciet ruimte voor GRB-intrinsieke dispersie en is de conservatieve set.

## 5. Hoekverschillen tussen de bronrichtingen

Berekend met de hoofdposities uit §2 (grote-cirkelafstand).

| | 080916C | 090510 | 090902B | 090926A | 190114C | 221009A |
|---|---|---|---|---|---|---|
| **080916C** | — | 92.0° | 141.6° | 50.7° | 54.3° | 142.1° |
| **090510** | 92.0° | — | 85.2° | 41.6° | 70.8° | 63.9° |
| **090902B** | 141.6° | 85.2° | — | 114.3° | 153.0° | 22.6° |
| **090926A** | 50.7° | 41.6° | 114.3° | — | 54.0° | 98.7° |
| **190114C** | 54.3° | 70.8° | 153.0° | 54.0° | — | 130.5° |
| **221009A** | 142.1° | 63.9° | 22.6° | 98.7° | 130.5° | — |

15 paren: kleinste 22.6° (090902B–221009A), volgende 41.6° (090510–090926A), grootste 153.0° (090902B–190114C). Bij drempel 20° zijn alle 6 richtingen onderling verschillend; bij 30° smelten 090902B en 221009A samen (22,6°), dus 5.

Richtingen met een sterke grens (> 1 E_Pl voor beide tekens, conservatief): 090510 en 221009A, onderling 63,9° uit elkaar.

## 6. Bevindingen bij het nalezen (factcheck)

1. **LHAASO, abstract vs Tab. I — klopt deels.** Abstract: "E_QG,1 > 10 times of the Planck energy". Tab. I en de samenvatting geven 1,0×10^20 GeV (sub) en 1,1×10^20 GeV (sup) bij ML (MINOS); met het eigen E_Pl = 1,22×10^19 GeV is dat 8,2 en 9,0 E_Pl. "10" is dus een grove afronding. Mijn eerdere noteringen "sub 8,2 / sup 9,0" kloppen met de MINOS-kolom; de ML-gekalibreerde kolom geeft de omgekeerde toewijzing (sup 1,0 / sub 1,1 ×10^20 GeV = 8,2 / 9,0).
2. **Vasileiou ref. [42] voor z(090510) — klopt niet helemaal.** Tab. I citeert GCN 9352 (Olivares et al.) voor z = 0,903 ± 0,003. GCN 9352 bevat geen roodverschuiving (woord ontbreekt in de circulaire); de waarde staat in GCN 9353 (Rau et al.). De waarde zelf klopt.
3. **090510 in Vasileiou Tab. IV is sterk methode-afhankelijk bij sup:** 0,56 (PairView), 0,57 (SMM), 11 (ML gekalibreerd). LHAASO's inleiding citeert "η1 > −0,09 / E_QG,1 > 1,3×10^20 GeV" = de ML-waarde 11 E_Pl, en voor sub de PV-waarde 7,6 E_Pl (9,3×10^19 GeV): beste-van-methodes. Voor een toets die moet kunnen falen is Tab. V (gemiddelde, intrinsiek meegenomen) veiliger: 1,8 sub / 3,2 sup.
4. **Vasileiou over 090926A:** de auteurs noemen de sub-grenzen zelf "suspiciously strong (SMM)" of niet berekenbaar (PV). SMM sub 8 E_Pl en ML 1,2 E_Pl voor 090926A zijn dus geen betrouwbare grenzen.
5. **Abdo 2009 (080916C-limiet).** Het Science-artikel (Abdo et al. 2009, Science 323, 1688) is paywalled; ik heb het niet kunnen lezen. Wat ik las: Nature-artikel 090510: "previous best limit of this kind (M_QG,1/M_Planck ≥ 0.1 from GRB080916C)" en het Tajima-proceedings (arXiv:0907.0714): "M_QG > 1.30×10^18 GeV/c²" (13,2 GeV foton, enkel-foton). Geen 95%-CL, dus **niet als rij opgenomen**.
6. **Alle grenzen hierboven zijn richtingsonafhankelijke analyses** (één E_QG per GRB). Voor een model dat per richting een andere coëfficiënt voorspelt (n̂x·n̂y·n̂z), is "E_QG,1 > X" per GRB een grens op het product coëfficiënt × oriëntatiefactor in die richting. De omzetting is aan Emmy; ik heb hem niet gedaan.
7. **Meetbare hemelrichting is alleen de bronpositie.** Geen enkel paper geeft een richtingsafhankelijke n=1-grens (Vasileiou Tab. VI is d=6, n=2, niet overgenomen).

## 7. Niet gelezen / ontbrekend

- Abdo et al. 2009, Science 323, 1688 (GRB 080916C), het eigenlijke artikel: paywall (science.org gaf HTTP 403). Alleen het Tajima-proceedings (arXiv:0907.0714) en de Nature-verwijzing gelezen. Gevolg: geen 080916C-rij uit die paper.
- Abdo et al. 2009 Nature, Supplementary Information 6-A (kosmologische correctie op Δt) en 6 (keuze t_start): niet in de arXiv-PDF opgenomen; formule voor cosmologische Δt in dit paper dus niet gelezen.
- Vasileiou et al. 2013: alleen arXiv v1 gelezen (er is geen v2). De gepubliceerde PRD-versie (10.1103/PhysRevD.87.122001) niet gelezen; het gepubliceerde abstract bevat wel "7.6 times the Planck energy". Tab. VI (SME-coëfficiënten) niet overgenomen.
- LHAASO: arXiv v3 (13 feb 2026) gelezen; v2 (25 aug 2024) heeft dezelfde tabelwaarden (tekstvergelijking: alleen kop-/datumregels verschillen). De PRL-versie zelf niet gelezen. Supplemental Material niet gelezen.
- MAGIC: Supplemental Material (kalibratie van CI's) niet gelezen; gepubliceerde PRL niet gelezen (arXiv v4).
- Piran & Ofengeim 2024: alleen abstract (5,9 / 6,2 E_Pl); tabellen, CL en conventie niet gelezen. Zelfde GRB en richting als LHAASO.
- Positiebron 080916C: Swift-XRT noemt de bron "possible afterglow" (8" onzekerheid); de GROND-positie uit het Tajima-proceedings (arXiv:0907.0714) (07h59m23.32s, −56°38'18.0") heb ik niet als hoofdpositie genomen. De Science-paper-positie niet gelezen.
- Epoche van de LAT-posities in de GCN-circulaires (8246, 9334, 9867, 9934): niet vermeld.
- Niet onderzocht (kandidaten, geen controle gedaan): Ellis et al. 2019 (PRD 99, 083009; populatie, geen per-GRB-grens), H.E.S.S.-GRB-analyses (zoekopdracht gaf geen per-GRB-n=1-ToF-grens voor GRB 190829A), overige Fermi-GRB's met spectrale-lag-grenzen (veel zwakker).
- Hoekfouten in de hoek-tabel: ik heb alleen de nominale posities gebruikt; de formele onzekerheden zijn arcseconden (hoofdpositie) tot ~0,2° (LAT) en veranderen geen conclusie.

## 8. Ruwe data

`verification/grb-list/`: arXiv-PDF's en tekstextracties (Vasileiou, LHAASO v1/v2/v3, Abdo 2009, MAGIC, Piran, Greiner, D'Elia, Tajima), gerenderde tabelpagina's (PNG), `gcn/` (ruwe GCN-pagina's), `build/` (script dat elk citaat tegen de brontekst controleert) en `SHA256SUMS`.
