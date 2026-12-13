# Cheat Sheet — Phylogenetic Trees

**Counting.** Unrooted binary trees: (2n–5)!!; rooted: (2n–3)!!. n = 4: 3; 5: 15; 6: 105; 7: 945; 8: 10 395; 10: 2 027 025.

**Distances.** p = differences / compared sites. Poisson d = –ln(1–p). Kimura protein d = –ln(1 – p – 0.2p²). Jukes–Cantor (DNA) d = –¾ ln(1 – 4p/3).

**UPGMA.** Join min d_ij; height d_ij/2; d(u,k) = (|i|d_ik + |j|d_jk)/(|i|+|j|). Assumes a clock.

**Neighbour joining.**
- r_i = Σ_k d_ik; Q(i,j) = (n–2)d_ij – r_i – r_j → join min Q.
- l_i = d_ij/2 + (r_i – r_j)/(2(n–2)); l_j = d_ij – l_i.
- d(u,k) = (d_ik + d_jk – d_ij)/2. Exact for additive distances.

**Four-point condition.** For leaves i,j,k,l the two largest of d_ij+d_kl, d_ik+d_jl, d_il+d_jk are equal.

**Fitch (one site).** Leaf {state}; node: L∩R if non-empty, else L∪R and +1.

**Sankoff.** S_k(a) = Σ_children min_b [S_c(b) + cost(a,b)]; leaves 0 / ∞; answer min_a S_root(a).

**Informative site.** ≥ 2 states, each in ≥ 2 taxa.

**Bootstrap.** Resample L columns with replacement; rebuild; support = % replicates with the split. Not a probability of truth.

**Likelihood.** L = Π_sites P(site | tree, branch lengths, model); pruning algorithm; models JC, LG; compare lnL on the same alignment.

**Robinson–Foulds.** |splits(T1) Δ splits(T2)|; max 2(n–3).

**Course numbers.** Cytochrome c: 19 taxa, 116 columns; human–yeast p 0.375, Poisson 0.470, Kimura 0.516; PhyML LG lnL –1756.737; RF(NJ, PhyML) = 6; RF(UPGMA, PhyML) = 20; 5-taxon parsimony best 47 (unique), worst 52.
