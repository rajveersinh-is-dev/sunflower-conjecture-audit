# Proof ledger

Status vocabulary: **Proved** (complete argument in `proofs/`), **Cited** (established
fact with a verifiable source), **Conditional** (proved under a named hypothesis),
**Computational** (finite, machine-checked evidence), **Plausible/unproved**,
**Refuted**, **Open**.

| ID | Statement | Status | Where | Depends on |
|---|---|---|---|---|
| L1 | $\Gamma(B)$-family with a member $A$ has $|\Fa|>B^{|A|}$ | Proved | `proofs/lemmas.md` Lemma 1 | — |
| L1.1 | $m$-uniform $\Gamma(B)$-family has $|\Fa|>B^m$ | Proved | Lemma 1, Cor 1.1 | L1 |
| L2 | Erdős–Rado spread lemma: $\kappa$-spread family, sets of size $\le m$, $\kappa>(w-1)m$ $\Rightarrow$ $w$-sunflower | Proved | Lemma 2 | — (classical) |
| L2.1 | $m$-uniform $\Gamma(B)$-family with $B>(w-1)m$ contains a $w$-sunflower | Proved | Lemma 2, Cor 2.1 | L1, L2 |
| L3 | The Step-1 chain of arXiv:2212.13609v3 requires $3mh^{8}k^{4}<b$ | Proved | Lemma 3 | — |
| L4 | The sunflower-lemma fallback requires $ck^{4}>(k-1)(m!)^{1/m}$, hence $m<2ec\,k^{3}$ | Proved | Lemma 4, Lemma 9 | — |
| L5 | The case split of arXiv:2212.13609v3 leaves $[2ec\,k^{3},\,k^{3}e^{c^{2}}]$ uncovered | Proved | Lemma 5 | L4 |
| L6 | Branches (I) and the Step-1 requirement are mutually contradictory | Proved | Lemma 6 | L3 |
| L7 | A family of $m$-sets of size $\le B^m$ has no $\Gamma(B)$-subfamily | Proved | Lemma 7 | L1 |
| L7.1 | The critical window $(ck^4)^m<\|\Fa\|\le b^m$ exists for all $m,k$ | Proved | Lemma 7, Cor 7.1 | L6, L7 |
| L8 | Lemma 2.1 of arXiv:2212.13609v3 needs $2\beta(\beta+1)\gamma+2\beta\gamma^{2}$ in place of $\gamma$ in Case 2 | Proved | Lemma 8 | — |
| L8.1 | The Case-3 definition of $\sigma^{j}_{-}$ refers to undefined objects $U_i$ | Proved (textual) | Remark 8.1 | — |
| L9 | $m!\ge e(m/e)^m$ | Proved | Lemma 9 | — |
| T3.1 | The spread-extraction + pair-counting template cannot prove the sunflower conjecture | Proved | `proofs/main_proof.md` Thm 3.1 | L1.1, L3 |
| T3.2 | arXiv:2212.13609v3 does not prove the sunflower conjecture | Proved | Thm 3.2 | L3–L8 |
| T3.3 | Spread-or-sunflower reformulation | Proved | Thm 3.3 | L2 |
| P3.4 | Quantitative extraction obstruction | Proved | Prop 3.4 | L1.1, L2.1 |
| P3.5 | A Frankl shift can create an $s$-sunflower; hence the shifted case does not imply the general conjecture | Proved | Prop 3.5 | — |
| P3.6 | What the audit does and does not establish | Proved | Prop 3.6 | — |
| P3.7 | Open questions | — | Prop 3.7 | — |
| S1 | $\operatorname{Sun}(w,k)\le (C_w\log k)^k$ is the best known general bound | Cited | `docs/literature_review.md` §2 | ALWZ21, Rao20, Rao26, BCW21 |
| S2 | $\operatorname{Sun}(w,k)\le k!(w-1)^k+1$ | Cited | ER60 | — |
| S3 | $\operatorname{Sun}(w,k)>(w-1)^k$ | Cited | ER60 | — |
| S4 | The conjecture is open as of the 2026 survey | Cited | Rao26 §1.1 | — |
| S5 | Robust sunflowers cannot deliver base $O(1)$ | Cited | ALWZ21 (as reported in Rao26 §1.1) | — |
| C1 | Spread lemma verified exhaustively on small instances | Computational | `experiments/src/audit_machine.py` E1 | — |
| C2 | Coverage analysis of the case split (480 triples) | Computational | E2 | L3–L5 |
| C3 | Extraction obstruction verified exhaustively (2309 families) | Computational | E3 | L7 |
| C4 | Machinery claims tested on random $\Gamma(B)$-families | Computational | E4, E5 | L8 |
| C5 | Frankl shifts create sunflowers: 277 counterexamples among 968 families of 3-subsets of $[5]$ | Computational | E6 | P3.5 |
| — | Audit of arXiv:2606.02667 (Mishra, "shifted families") | **Partial**: the shifted-case argument appears sound (one implicit step inserted); the claim does not imply the general conjecture | Prop 3.5, Cor 3.5.1 | — |
| — | Sunflower conjecture itself | **Open** | — | — |

## Status changes during the project

* The claim "Lemma 2.1 of the audited paper is false" was **downgraded** from "proved
  false" to "the stated constant is not justified by the paper's own estimates"
  (Lemma 8) after re-reading the paper's Case-2 computation: the defect is a factor
  $O(\beta^{2})$ in a constant, not a contradiction. The corresponding computational
  observation is reported as *evidence*, with the caveat that the Case-3 definition is
  ambiguous.
* An earlier reading of the paper's "Case 1" step suggested a further contradiction;
  on re-derivation, Case 1 is valid (because $f(j)$ true implies $\Pj\subseteq\Ns_{\ast}$),
  and this was **retracted** from the defect list.
* An earlier claim that the paper's Proposition 2.3 over-counts the "good" sets was
  **retracted** after re-deriving the counting argument: the paper's conclusion does
  follow. The corresponding computational test now reports $0$ violations for
  Proposition 2.3 and for Lemma 2.2 (evaluated at the core actually selected by Step 3).
