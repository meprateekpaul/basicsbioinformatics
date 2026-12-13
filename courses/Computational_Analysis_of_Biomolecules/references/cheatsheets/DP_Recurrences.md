# Cheat Sheet — Pairwise Alignment and Score Statistics

Gap scores are negative (Biopython convention). s(a,b) from a substitution matrix; d linear gap; o, e affine open/extend (a gap of g scores o + (g–1)e).

| Algorithm | Initialisation | Recurrence | Answer | Cost |
|---|---|---|---|---|
| Needleman–Wunsch (global) | F(i,0) = i·d, F(0,j) = j·d | F(i,j) = max{F(i–1,j–1)+s(x_i,y_j), F(i–1,j)+d, F(i,j–1)+d} | F(n,m) | O(nm) |
| Smith–Waterman (local) | row/col 0 = 0 | as NW plus 0 | max cell; traceback to 0 | O(nm) |
| Overlap (ends free) | row/col 0 = 0 | as NW | max over last row and column | O(nm) |
| Repeated matches (threshold T) | F(0,0)=0 | F(i,0) = max{F(i–1,0), F(i–1,j) – T}; F(i,j) = max{F(i,0), diag, up, left} | max{F(n,0), F(n,j) – T} | O(nm) |
| Gotoh (affine) | M(0,0)=0; X(i,0)=o+(i–1)e; Y(0,j)=o+(j–1)e | M = s + max{M,X,Y}(i–1,j–1); X = max{M(i–1,j)+o, X(i–1,j)+e, Y(i–1,j)+o}; Y symmetric | max{M,X,Y}(n,m) | O(nm) |
| Banded | only |i–j| ≤ w | NW inside the band | F(n,m) (needs w ≥ |n–m|) | O(wn) |
| Hirschberg | — | split column = argmax_j F_top(mid,j) + F_bottom_rev(mid,j); recurse | alignment | O(nm) time, O(n+m) memory |

**Conventions.** EMBOSS `-gapopen 10 -gapextend 0.5` = Biopython open –10, extend –0.5; Needle's end gaps are free (`end_gap_score = 0`). NCBI BLAST "existence a, extension b" costs a + b·g = Biopython open –(a+b), extend –b.

**Heuristics.** FASTA: k-tuple hits per diagonal → init1 → initn → banded SW (opt). BLAST: words of length 3 scoring ≥ T, two hits within 40 on a diagonal, X-drop ungapped then gapped extension.

## Statistics
- Log-odds: s(a,b) = (1/λ) log(p_ab / q_a q_b); BLOSUM62 in half-bits.
- λ: Σ q_a q_b e^{λ s_ab} = 1 (needs Σ q_a q_b s_ab < 0). +1/–1 uniform DNA: λ = ln 3.
- E = K m n e^{–λS}; bit score S' = (λS – ln K)/ln 2; E = m n 2^{–S'}; P = 1 – e^{–E}.
- Relative entropy H = Σ p_ab λ s_ab (bits per pair).
- Gumbel by moments: λ = π/(SD√6), μ = mean – 0.5772/λ, P(S ≥ x) = 1 – exp(–e^{–λ(x–μ)}).
- BLOSUM: q_ab weighted pair frequency; p_a = q_aa + Σ_{b≠a} q_ab/2; e_aa = p_a², e_ab = 2p_a p_b; s = round(2 log₂ q/e). PAM-n = (PAM1)ⁿ.

## Course numbers to remember
NW/SW/overlap/repeat (Durbin toy, BLOSUM50, –8): 1 / 28 / 25 / 9. HBA–HBB Needle 292.5 (43.6 %); HBA–LGB2 40.5 (16.4 %). λ(BLOSUM62, course background) = 0.310; E[s] = –0.93; H = 0.547 bits.
