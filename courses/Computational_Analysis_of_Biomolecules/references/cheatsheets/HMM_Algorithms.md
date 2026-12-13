# Cheat Sheet — Markov Chains, HMMs and Profile HMMs

**Markov chain.** P(x) = P(x₁) Π a_{x_{i–1}x_i}; log-odds S = Σ log₂(a⁺/a⁻) = Σ β.

**HMM.** States k; transitions a_kl; emissions e_k(b); start a_0k. P(x, π) = a_{0π₁} Π e_{π_i}(x_i) a_{π_iπ_{i+1}}.

| Algorithm | Recurrence | Termination | Gives |
|---|---|---|---|
| Viterbi | v_l(i+1) = e_l(x_{i+1}) max_k v_k(i) a_kl (keep argmax) | max_k v_k(n); traceback | best path π* |
| Forward | f_l(i+1) = e_l(x_{i+1}) Σ_k f_k(i) a_kl | P(x) = Σ_k f_k(n) | P(x) |
| Backward | b_k(i) = Σ_l a_kl e_l(x_{i+1}) b_l(i+1); b_k(n) = 1 | — | with f: posteriors |
| Posterior | P(π_i = k \| x) = f_k(i) b_k(i) / P(x) | — | per-position confidence |
| Baum–Welch | A_kl = Σ_x (1/P(x)) Σ_i f_k(i) a_kl e_l(x_{i+1}) b_l(i+1); E_k(b) = Σ_x (1/P(x)) Σ_{i: x_i=b} f_k(i) b_k(i); normalise | iterate | parameters (local optimum) |

All in log space: log(e^a + e^b) = max + log(1 + e^{–|a–b|}). Cost O(nK²).

**Casino check values.** "266": Viterbi LLL (0.010125); forward P = 0.014044. "66": P = 0.1319. "3166626": P = 2.767 × 10⁻⁵, best path LLLLLLL (1.661 × 10⁻⁵).

## Profile HMMs
States M_k (emit e_Mk), I_k (emit background), D_k (silent). Match columns: < 50 % gaps. Estimates: counts + pseudocounts (Laplace: (n+1)/(N+20)).

Viterbi (log-odds):
- V^M_j(i) = log(e_Mj(x_i)/q_{x_i}) + max{V^M_{j–1}(i–1)+log a_{M_{j–1}M_j}, V^I_{j–1}(i–1)+log a_{I_{j–1}M_j}, V^D_{j–1}(i–1)+log a_{D_{j–1}M_j}}
- V^I_j(i) = max{V^M_j(i–1)+log a_{M_jI_j}, V^I_j(i–1)+log a_{I_jI_j}, V^D_j(i–1)+log a_{D_jI_j}}
- V^D_j(i) = max{V^M_{j–1}(i)+log a_{M_{j–1}D_j}, V^I_{j–1}(i)+log a_{I_{j–1}D_j}, V^D_{j–1}(i)+log a_{D_{j–1}D_j}}

**HMMER.** hmmbuild (weights, Dirichlet priors), hmmsearch (forward scores, E-values). PF00042 seed: 73 sequences, 141 columns, LENG 117, EFFN 6.35.

## MSA scoring
SP = Σ_columns Σ_{k<l} s(m_k, m_l) (gap–gap 0); entropy H = –Σ p_a log₂ p_a; exact N-way DP O(2^N L^N).
