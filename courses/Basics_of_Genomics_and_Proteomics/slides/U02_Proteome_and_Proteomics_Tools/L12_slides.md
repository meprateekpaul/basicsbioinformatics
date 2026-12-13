---
marp: true
theme: default
paginate: true
header: "CBBI-504 · Lecture 12: Mass Spectrometry I: Ionisation and Analysers"
footer: "Basics of Genomics & Proteomics · B.Tech. Bioinformatics, Semester III"
style: |
  section {
    font-family: 'Inter', sans-serif;
    font-size: 20px;
    padding: 30px;
    background: #0f172a;
    color: #f8fafc;
  }
  h1, h2, h3 {
    color: #38bdf8;
  }
  pre {
    background: #020617;
    color: #a5f3fc;
    border: 1px solid #1e293b;
    border-radius: 8px;
    padding: 12px;
    font-size: 14px;
  }
  footer, header {
    font-size: 11px;
    color: #64748b;
  }
---

<!-- _class: lead -->
# Lecture 12 — Mass Spectrometry I: Ionisation and Analysers
### Basics of Genomics & Proteomics (CBBI-504)
**Unit 2:** The Proteome and Tools of Proteomics
**Learning outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.


---

## Slide 1: What a Mass Spectrometer Measures

```text
Topic: m/z, not mass

  ion source -> mass analyser -> detector
  output: intensity vs m/z (mass-to-charge ratio)
```

**Speaker notes:**
* Only ions can be steered by electric and magnetic fields, so molecules
  must first be charged.
* For an ion of charge z: m/z = (M + z x 1.00728) / z for protonated ions.

<!--
* Only ions can be steered by electric and magnetic fields, so molecules
  must first be charged.
* For an ion of charge z: m/z = (M + z x 1.00728) / z for protonated ions.
-->


---

## Slide 2: Soft Ionisation

```text
Topic: Getting large, fragile molecules into the gas phase intact

  MALDI (matrix-assisted laser desorption/ionisation) - Karas & Hillenkamp; Tanaka
  ESI   (electrospray ionisation)                     - Fenn
```

**Speaker notes:**
* Fenn and Tanaka shared the 2002 Nobel Prize in Chemistry.
* Older methods (electron impact) fragment peptides beyond recognition.

<!--
* Fenn and Tanaka shared the 2002 Nobel Prize in Chemistry.
* Older methods (electron impact) fragment peptides beyond recognition.
-->


---

## Slide 3: MALDI

```text
* Sample co-crystallised with a UV-absorbing matrix (CHCA, sinapinic acid).
* A laser pulse vaporises matrix and analyte; protons transfer to analyte.
* Mostly singly charged ions: [M+H]+.
* Pulsed, solid sample: pairs naturally with TOF; used for PMF of gel spots.
```

**Speaker notes:**
* One peak per peptide makes MALDI spectra easy to read.

<!--
* One peak per peptide makes MALDI spectra easy to read.
-->


---

## Slide 4: ESI

```text
* Liquid sprayed from a fine needle at several kV; charged droplets shrink
  until ions are released.
* Multiply charged ions: [M+2H]2+, [M+3H]3+ ...
* Continuous, liquid sample: couples directly to LC (Lecture 11).
```

**Speaker notes:**
* Multiple charging brings large molecules into the m/z range of any
  analyser: a 50-kDa protein with 50 charges appears near m/z 1,000.

<!--
* Multiple charging brings large molecules into the m/z range of any
  analyser: a 50-kDa protein with 50 charges appears near m/z 1,000.
-->


---

## Slide 5: Mass Analysers

```text
  analyser            principle                        typical use
  TOF                 flight time in a field-free tube MALDI-TOF PMF
  quadrupole          stable paths in RF/DC fields     filtering, triple quad
  ion trap            trap, then eject by m/z          MS^n, fast scanning
  Orbitrap            orbital frequency around spindle high resolution
  FT-ICR              cyclotron frequency in a magnet  highest resolution
```

**Speaker notes:**
* Hybrid instruments combine analysers: Q-TOF, Q-Orbitrap, TOF/TOF.

<!--
* Hybrid instruments combine analysers: Q-TOF, Q-Orbitrap, TOF/TOF.
-->


---

## Slide 6: Resolution and Mass Accuracy

```text
  resolution  R = m / delta m (peak width at half height)
  accuracy    ppm = (measured - true) / true x 10^6

  MALDI-TOF (reflectron): R ~ 20,000, ~10-50 ppm
  Orbitrap: R 60,000-500,000, < 5 ppm
```

**Speaker notes:**
* At m/z 1,000, 10 ppm = 0.01 Da. Tighter accuracy -> fewer chance matches
  in database searches (U02_C2, Ex 2.7).

<!--
* At m/z 1,000, 10 ppm = 0.01 Da. Tighter accuracy -> fewer chance matches
  in database searches (U02_C2, Ex 2.7).
-->


---

## Slide 7: Reading a Mass Spectrum

```text
Topic: Isotope envelope and charge state

* Each peptide gives several peaks 1.003 Da / z apart (13C isotopes).
* Spacing 1.0 -> z = 1; spacing 0.5 -> z = 2; 0.33 -> z = 3.
* The first peak of the envelope is the monoisotopic mass.
```

**Speaker notes:**
* MALDI-TOF PMF uses monoisotopic [M+H]+ values, as in our peak lists.

<!--
* MALDI-TOF PMF uses monoisotopic [M+H]+ values, as in our peak lists.
-->


---

## Slide 8: Summary

```text
* MS measures m/z of ions; MALDI and ESI make intact peptide ions.
* TOF, quadrupole, ion trap, Orbitrap, FT-ICR differ in resolution and use.
* Isotope spacing reveals the charge.
```

**Speaker notes:**
* Next: using peptide masses to identify proteins.

<!--
* Next: using peptide masses to identify proteins.
-->
