# Theorem status

The authoritative, machine-readable-ish summary of what this project establishes.

| ID | Statement | Status | Proof location |
|---|---|---|---|
| **T3.1** | The template "extract a $\Gamma(B)$-spread subfamily, then count pairs" cannot prove the Erdős–Rado sunflower conjecture, for any parameters: the $\Gamma(B)$-condition forces $|\Fa'| > B^{m}$ while the pair-counting estimate of the 2026 preprint requires $B > 3me^{8c}k^{4}$. | **Proved theorem** | `proofs/main_proof.md` Thm 3.1 |
| **T3.2** | The proof of Theorem 1.1 in arXiv:2212.13609v3 (Fukuyama, *The Sunflower Conjecture Proven*) does not establish that theorem. Four independent defects. | **Proved theorem** | `proofs/main_proof.md` Thm 3.2 |
| **T3.3** | The sunflower conjecture for $w$ petals is equivalent to its "spread-or-sunflower" form. | **Proved theorem** | `proofs/main_proof.md` Thm 3.3 |
| **P3.4** | Quantitative form: a $\Gamma(B)$-spread subfamily retaining a fraction $\delta$ forces $B \le (|\Fa|/\delta)^{1/m}$; if $\Fa$ is sunflower-free then $B \le \min\{(w-1)m, (|\Fa|/\delta)^{1/m}\}$. | **Proved theorem** | `proofs/main_proof.md` Prop 3.4 |
| **P3.5** | A Frankl shift can create an $s$-sunflower (explicit example + 277 exhaustive counterexamples); hence a theorem for *shifted* families does not imply the sunflower conjecture for arbitrary families. | **Proved theorem** | `proofs/main_proof.md` Prop 3.5 |
| L1 | $\Gamma(B)$-families are automatically large: $|\Fa| > B^{|A|}$ for every $A \in \Fa$. | **Proved theorem** | `proofs/lemmas.md` Lemma 1 |
| L2 | Erdős–Rado spread lemma (re-proved). | **Proved theorem** (classical) | `proofs/lemmas.md` Lemma 2 |
| L3–L9 | Auxiliary lemmas of the audit (counting requirement, fallback bound, case-split gap, contradiction, extraction obstruction, Lemma 2.1 constant, factorial bound). | **Proved theorems** | `proofs/lemmas.md` |
| E1–E6 | Finite computational corroboration. | **Computational evidence** | `results/verification_report.md` |
| — | The Erdős–Rado sunflower conjecture. | **Open** (not resolved here) | — |
| — | **Open Question 1 (the next target).** Must a $\Gamma(B)$-family of $m$-sets with $B=Ck^{4}$ contain a $k$-sunflower once $|\Fa|>(C'k^{4})^{m}$? (Together with a constant-loss $\Gamma(Ck^{4})$-extraction lemma, this is equivalent to the conjecture.) | **Open** | `proofs/main_proof.md` Prop 3.7 |
| — | arXiv:2606.02667v2 (Mishra): the shifted-case argument appears sound, but it does not imply the conjecture (Prop 3.5). | **Partial assessment** | Prop 3.5 |
| — | Whether the *strategy* of arXiv:2212.13609v3 can be repaired with a different constant balance. | **Open** | `proofs/main_proof.md` Prop 3.6 |

## Summary sentence

**This project proves that the 2026 claimed proof of the Erdős–Rado sunflower conjecture
does not work, and that the general strategy it embodies provably cannot work at the
conjectured scale. It does not resolve the sunflower conjecture.**
