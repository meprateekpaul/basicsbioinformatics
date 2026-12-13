# Lecture 12 — Mass Spectrometry I: Ionisation and Analysers

**Course:** CBBI-504: Basics of Genomics & Proteomics  
**Programme:** B.Tech. Bioinformatics, Semester III  
**Unit 2:** The Proteome and Tools of Proteomics  
**Syllabus Topic:** Tools of proteomics: types of mass spectrometers  
**Primary Learning Outcome:** LO3 — Explain the principle, output and limits of 2D-PAGE, liquid chromatography and the main types of mass spectrometer, and follow a peptide-mass-fingerprint identification from spectrum to protein.  
**Teaching week:** 11 (lecture 2 of 2)

---

## Slide Deck Outline (8 Slides)

```
================================================================================
SLIDE 1: What a Mass Spectrometer Measures
================================================================================
Topic: m/z, not mass

  ion source -> mass analyser -> detector
  output: intensity vs m/z (mass-to-charge ratio)

Speaker Bullets:
* Only ions can be steered by electric and magnetic fields, so molecules
  must first be charged.
* For an ion of charge z: m/z = (M + z x 1.00728) / z for protonated ions.
```

```
================================================================================
SLIDE 2: Soft Ionisation
================================================================================
Topic: Getting large, fragile molecules into the gas phase intact

  MALDI (matrix-assisted laser desorption/ionisation) - Karas & Hillenkamp; Tanaka
  ESI   (electrospray ionisation)                     - Fenn

Speaker Bullets:
* Fenn and Tanaka shared the 2002 Nobel Prize in Chemistry.
* Older methods (electron impact) fragment peptides beyond recognition.
```

```
================================================================================
SLIDE 3: MALDI
================================================================================
* Sample co-crystallised with a UV-absorbing matrix (CHCA, sinapinic acid).
* A laser pulse vaporises matrix and analyte; protons transfer to analyte.
* Mostly singly charged ions: [M+H]+.
* Pulsed, solid sample: pairs naturally with TOF; used for PMF of gel spots.

Speaker Bullets:
* One peak per peptide makes MALDI spectra easy to read.
```

```
================================================================================
SLIDE 4: ESI
================================================================================
* Liquid sprayed from a fine needle at several kV; charged droplets shrink
  until ions are released.
* Multiply charged ions: [M+2H]2+, [M+3H]3+ ...
* Continuous, liquid sample: couples directly to LC (Lecture 11).

Speaker Bullets:
* Multiple charging brings large molecules into the m/z range of any
  analyser: a 50-kDa protein with 50 charges appears near m/z 1,000.
```

```
================================================================================
SLIDE 5: Mass Analysers
================================================================================
  analyser            principle                        typical use
  TOF                 flight time in a field-free tube MALDI-TOF PMF
  quadrupole          stable paths in RF/DC fields     filtering, triple quad
  ion trap            trap, then eject by m/z          MS^n, fast scanning
  Orbitrap            orbital frequency around spindle high resolution
  FT-ICR              cyclotron frequency in a magnet  highest resolution

Speaker Bullets:
* Hybrid instruments combine analysers: Q-TOF, Q-Orbitrap, TOF/TOF.
```

```
================================================================================
SLIDE 6: Resolution and Mass Accuracy
================================================================================
  resolution  R = m / delta m (peak width at half height)
  accuracy    ppm = (measured - true) / true x 10^6

  MALDI-TOF (reflectron): R ~ 20,000, ~10-50 ppm
  Orbitrap: R 60,000-500,000, < 5 ppm

Speaker Bullets:
* At m/z 1,000, 10 ppm = 0.01 Da. Tighter accuracy -> fewer chance matches
  in database searches (U02_C2, Ex 2.7).
```

```
================================================================================
SLIDE 7: Reading a Mass Spectrum
================================================================================
Topic: Isotope envelope and charge state

* Each peptide gives several peaks 1.003 Da / z apart (13C isotopes).
* Spacing 1.0 -> z = 1; spacing 0.5 -> z = 2; 0.33 -> z = 3.
* The first peak of the envelope is the monoisotopic mass.

Speaker Bullets:
* MALDI-TOF PMF uses monoisotopic [M+H]+ values, as in our peak lists.
```

```
================================================================================
SLIDE 8: Summary
================================================================================
* MS measures m/z of ions; MALDI and ESI make intact peptide ions.
* TOF, quadrupole, ion trap, Orbitrap, FT-ICR differ in resolution and use.
* Isotope spacing reveals the charge.

Speaker Bullets:
* Next: using peptide masses to identify proteins.
```

---

## Detailed Comprehensive Technical Notes

### 1. Components

A mass spectrometer has an **ion source** (makes gas-phase ions), a **mass analyser** (separates ions by m/z) and a **detector** (counts ions, usually with an electron multiplier or by image current). The instrument works under vacuum so that ions do not collide with gas molecules on the way.

### 2. Ionisation

**MALDI.** The analyte is mixed with a matrix such as α-cyano-4-hydroxycinnamic acid (CHCA, for peptides) or sinapinic acid (for proteins) and dried on a target plate. A pulsed UV laser (337 or 355 nm) is absorbed by the matrix, which sublimes and carries the analyte into the gas phase; proton transfer produces mainly [M+H]⁺ ions. MALDI tolerates salts and is fast, which makes it ideal for identifying gel spots.

**ESI.** A solution flows through a needle held at 2–5 kV. A Taylor cone forms and emits charged droplets; solvent evaporation and Coulomb fission release protonated ions. Tryptic peptides typically carry 2+ or 3+ charges. Because ESI works on a liquid stream it couples directly to LC.

### 3. Analysers

- **Time-of-flight (TOF).** Ions accelerated through the same potential have kinetic energy zV = ½mv², so lighter ions fly faster; flight time ∝ √(m/z). A reflectron (ion mirror) corrects small energy differences and improves resolution.
- **Quadrupole.** Four rods with combined RF and DC voltages let only ions of one m/z pass at a time; used as a mass filter and in triple-quadrupole instruments for targeted quantification.
- **Ion trap.** Ions are stored in an RF field and ejected by m/z; can isolate and fragment repeatedly (MSⁿ).
- **Orbitrap.** Ions orbit a central spindle; the frequency of axial oscillation depends on m/z and is read by Fourier transform. High resolution and accuracy.
- **FT-ICR.** Ions circle in a strong magnetic field; cyclotron frequency gives m/z; the highest resolution of all.

### 4. Charge state and isotopes

Carbon-13 makes up about 1.1 % of carbon, so a peptide of 100 carbons has a sizeable M+1 peak. Isotope peaks are separated by 1.00336/z in m/z. The **monoisotopic** peak contains only ¹²C, ¹H, ¹⁴N, ¹⁶O and ³²S. For large proteins the monoisotopic peak becomes too small to see, and average masses are used instead.

### 5. Mass accuracy matters

Mass accuracy determines how many candidate peptides match by chance. At ±0.5 Da many peptides from unrelated proteins fall in the window; at ±5 ppm few do. Notebook U02_C2 shows that widening the tolerance shrinks the score gap between the correct protein and the runner-up.

---

## Worked Example: Charge State from ESI Peaks

An ESI spectrum shows isotope peaks at m/z 750.382, 750.884, 751.385.

**Step 1.** Spacing ≈ 0.502, so z = 1.003/0.502 ≈ 2.  
**Step 2.** Neutral monoisotopic mass M = z × (m/z) − z × 1.00728 = 2 × 750.382 − 2.01456 = **1,498.749 Da**.  
**Step 3.** The singly protonated ion [M+H]⁺ would appear at 1,499.756 in a MALDI spectrum. (Practice notebook U02_P, Ex 2.3 does the reverse calculation.)

---

## Formative In-Class Checks

### Question 1
Why does ESI couple more easily than MALDI to liquid chromatography?  
**Answer:** ESI ionises directly from a continuous liquid stream; MALDI needs the sample dried with matrix on a plate.

### Question 2
Which analyser determines m/z from the frequency of ion oscillation around a central electrode?  
**Answer:** The Orbitrap.

### Question 3
A measured peptide mass is 1,000.010 Da and the true mass is 1,000.000 Da. What is the error in ppm?  
**Answer:** 0.010 / 1,000 × 10⁶ = 10 ppm.
