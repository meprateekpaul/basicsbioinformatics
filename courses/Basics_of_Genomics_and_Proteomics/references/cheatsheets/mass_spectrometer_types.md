# Cheat Sheet — Mass Spectrometer Types

## Ion sources
| Source | Sample | Ions | Typical use |
|---|---|---|---|
| MALDI | solid, co-crystallised with matrix (CHCA, sinapinic acid) | mostly [M+H]⁺ | PMF of gel spots, microbial biotyping |
| ESI | liquid stream | multiply charged [M+zH]^z+ | LC-MS/MS (shotgun proteomics) |

## Mass analysers
| Analyser | Principle | Resolution | Typical use |
|---|---|---|---|
| TOF (reflectron) | flight time ∝ √(m/z) | ~10,000–40,000 | MALDI-TOF PMF; Q-TOF |
| Quadrupole | stable trajectories in RF/DC fields; mass filter | unit | ion selection; triple quad targeted quantification |
| Ion trap | trap and eject by m/z | low–medium | MSⁿ, fast MS/MS |
| Orbitrap | axial oscillation frequency, Fourier transform | 60,000–500,000+ | high-accuracy discovery proteomics |
| FT-ICR | cyclotron frequency in a magnet | highest | top-down, complex mixtures |

## Fragmentation
CID / HCD (collision): b- and y-ions · ETD (electron transfer): c- and z-ions, keeps labile PTMs.

## Formulas
- [M+H]⁺ = Σ residue masses + 18.01056 + 1.00728
- m/z of [M+zH]^z+ = (M + z × 1.00728) / z
- isotope spacing = 1.00336 / z
- ppm error = (measured − true) / true × 10⁶
- b-ion = Σ N-terminal residues + 1.00728; y-ion = Σ C-terminal residues + 18.01056 + 1.00728

## Common mass shifts
phospho +79.966 · acetyl +42.011 · oxidation (M) +15.995 · carbamidomethyl (C) +57.021 · methyl +14.016 · GG (ubiquitin remnant) +114.043
