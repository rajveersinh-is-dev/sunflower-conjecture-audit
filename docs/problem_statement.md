# Problem statement (as adopted for this project)

## 1. The target conjecture

**Erdős–Rado sunflower conjecture (1960).**
For every integer $w \ge 3$ there exists a constant $C_w > 0$ such that every family of
distinct sets of cardinality at most $m$, with more than $C_w^{\,m}$ members, contains a
$w$-sunflower (a family of $w$ distinct sets whose pairwise intersections all coincide).

Equivalently, with $\operatorname{Sun}(w,k)$ the least $N$ such that every family of $N$
distinct $k$-element sets contains a $w$-sunflower:
$$\operatorname{Sun}(w,k) \le C_w^{\,k}\qquad\text{for all }k\ge 2 .$$

## 2. Verified status before this project

Status: **OPEN** (verified against primary and survey sources; see
`docs/literature_review.md` for the full list with dates).

* Classical: Erdős–Rado proved $\operatorname{Sun}(w,k)\le k!(w-1)^k+1$ and gave an
  example with $(w-1)^k$ members and no $w$-sunflower.
* Best known general upper bound: $\operatorname{Sun}(w,k)\le (C_w\log k)^k$
  (Alweiss–Lovett–Wu–Zhang 2021; Rao 2020, 2026; Bell–Chueluecha–Warnke 2021).
* Rao's survey (*The story of sunflowers*, J. London Math. Soc. 113 (2026), e70380;
  arXiv:2509.14790, v1 dated 18 Sep 2025) states: "Erdős and Rado's conjecture remains
  open, despite extensive efforts to resolve it."
* Two unrefereed preprints claim proofs: Fukuyama (arXiv:2212.13609, v3 of 22 Jun 2026)
  and Mishra (arXiv:2606.02667, v1 of 1 Jun 2026; v2 of 8 Jun 2026 retitled to a
  claim for *shifted* families). Neither is refereed; neither is mentioned in the 2026
  survey.

## 3. Why this target was selected

* *Significance.* The sunflower conjecture is one of the best-known open problems in
  extremal combinatorics, with applications in dynamic data structures, monotone circuit
  complexity, and the Kahn–Kalai threshold theorem.
* *A live, verifiable gap.* Because unverified proofs are circulating, the question
  "is the conjecture resolved?" has a concrete, decidable form: the claimed proofs can be
  audited, and the audit is itself a mathematical contribution.
* *A plausible attack route.* The 2026 claims use a specific, checkable framework
  (spread families, pair counting, core extraction). Auditing it requires re-deriving
  the framework, which is exactly the kind of work that can also produce new theorems
  about the obstruction.

## 4. What this project claims — and does not claim

**Claimed.** The sunflower conjecture is *not* established by arXiv:2212.13609v3; four
independent defects are exhibited and proved. Moreover, the *template* used by that
preprint (extract a $\Gamma(B)$-spread subfamily, then count pairs) provably cannot
prove the sunflower conjecture at the conjectured scale, for any parameters.

**Not claimed.** No resolution of the sunflower conjecture (in either direction); no
claim that the conjecture is false; no line-by-line verdict on arXiv:2606.02667; no
claim of priority over work not read in full.

## 5. Definition of "sunflower-free", conventions

See `proofs/definitions.md` for the full notation, including the $\kappa$-spread and
$\Gamma(B)$ conditions used throughout.
