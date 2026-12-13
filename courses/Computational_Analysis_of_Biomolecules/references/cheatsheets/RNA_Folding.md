# Cheat Sheet — RNA Secondary Structure

**Pairs.** G–C, A–U, G–U. Secondary structure = nested pairs (no i < k < j < l). Minimum hairpin loop 3.

**Nussinov.** N(i,j) = max{N(i+1,j), N(i,j–1), N(i+1,j–1) + δ(i,j), max_{i<k<j} N(i,k) + N(k+1,j)}; N(i,j) = 0 if j – i < 4. O(n³) time, O(n²) memory.

**Accuracy.** Sensitivity = TP/|reference|; PPV = TP/|predicted|.

**Nearest-neighbour energy.** E = Σ loops: stacks (negative), hairpin/bulge/interior by length, multiloop a + b·branches + c·unpaired.
Turner 2004 (ViennaRNA 2.8.0 parameter file): 5'GG/3'CC –3.3; 5'GC/3'CG –3.4; 5'CG/3'GC –2.4; hairpin 3/4/5 nt +5.4/+5.6/+5.7; multiloop a 9.3, b –0.9, c 0.

**Zuker.** V(i,j) = min{hairpin(i,j), min_{p,q} [loop(i,j,p,q) + V(p,q)], multiloop from WM}; WM(i,j) multiloop segments; W(j) exterior. Interior loops ≤ 30 nt → O(n³).

**McCaskill.** Z = Σ_S exp(–E(S)/RT); RT = 0.61632 kcal/mol at 37 °C; G = –RT ln Z; P(S) = exp(–(E(S) – G)/RT); pair probabilities by inside–outside.

**Grammars.** HMM ↔ regular grammar; SCFG ↔ nested pairs. CYK ↔ Viterbi; inside ↔ forward; outside ↔ backward. Covariance model = profile SCFG (Infernal, Rfam).

**Mutual information.** M_ij = Σ f_ij(ab) log₂[f_ij(ab)/(f_i(a) f_j(b))].

**Course numbers (yeast tRNA-Phe, 76 nt, 21 pairs).** Nussinov 28 pairs, sens 0.24, PPV 0.18; reduced energy model –23.7, sens 0.33, PPV 0.32 (cloverleaf –13.7 in that model); RNAfold MFE –22.40 = cloverleaf (1.0/1.0), ensemble –24.13, MFE frequency 0.061, diversity 23.38; Rfam RF00005 consensus 21/21 pairs. GGGGAAACCCC ((((...)))) = –4.5.
