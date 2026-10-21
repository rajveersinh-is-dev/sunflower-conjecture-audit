# Novelty audit

Question posed: *is any part of this project's contribution already in the literature?*

## 1. Claims of this project and their novelty status

| # | Claim | Where | Novelty status |
|---|---|---|---|
| N1 | The proof in arXiv:2212.13609v3 of Theorem 1.1 is invalid, with four independent defects | `proofs/main_proof.md`, Thm 3.2 | **New.** No refutation, erratum or discussion of this preprint was found in the searches of §3. The author continues to defend the proof on his blog (post of 29 June 2026), which indicates the claim is not publicly accepted as settled either way. |
| N2 | The "spread-extraction + pair-counting" template cannot prove the sunflower conjecture at the conjectured scale | `proofs/main_proof.md`, Thm 3.1 | **New as stated.** The underlying ingredients ($\Gamma(B)$-condition ⇒ size $>B^m$; Erdős–Rado spread lemma) are classical/obvious; the *combination* as an obstruction theorem for this template does not appear in the sources read. Stated conservatively: "the literature search did not identify a prior statement of this obstruction". |
| N3 | Spread-or-sunflower reformulation of the sunflower conjecture | `proofs/main_proof.md`, Thm 3.3 | **New as stated**, but it is a one-line consequence of the classical spread lemma; the corresponding case-split already appears implicitly in Rao (2026) §3 (Case 1/Case 2 of the induction). We therefore do **not** claim this as an independent conceptual advance; it is a formalisation. |
| N4 | Machine-checked finite evidence: exhaustive verification of the spread lemma on small cases, of the extraction obstruction, and of the coverage analysis of the two claimed proofs | `experiments/src/audit_machine.py`, `results/verification_report.md` | Supporting evidence; not a mathematical claim. |

## 2. Closest prior work and the exact difference

| Prior result | What it establishes | What it does *not* establish | Difference |
|---|---|---|---|
| Erdős–Rado (1960) | $\operatorname{Sun}(w,k)\le k!(w-1)^k+1$; lower bound $(w-1)^k$ | Anything at the conjectured scale | classical benchmark |
| Alweiss–Lovett–Wu–Zhang (2021) | $\operatorname{Sun}(w,k)\le (C\log k\log\log k)^k$; robustness is tight up to lower-order terms | The conjecture; any obstruction to the non-robust route at the conjectured scale | our Thm 3.1 applies to the *non-robust* spread route, which ALWZ do not use |
| Rao (2020, 2026) | $\operatorname{Sun}(w,k)\le (C_w\log(pk))^k$; the spread case of the induction | The conjecture; an audit of the 2026 preprints | our analysis of the $\Gamma$-condition is in Rao's notation; the barrier and the audit are new |
| Naslund–Sawin (2018) | Erdős–Szemerédi sunflower conjecture for $w=3$ via slice rank | The Erdős–Rado conjecture; $w\ge4$ of Erdős–Szemerédi | different conjecture |
| Fukuyama (arXiv:2212.13609v3) | *claims* the sunflower conjecture | — | refuted here (Thm 3.2) |
| Mishra (arXiv:2606.02667v2) | *claims* the sunflower conjecture for shifted families | the general conjecture (v1 claimed more) | not audited |

## 3. Searches performed for equivalence

* Full-text read of arXiv:2212.13609v3 (HTML) — the object of the audit.
* Full-text read of arXiv:2509.14790v1 (HTML) — the authoritative survey; searched for
  "$\Gamma$", "spread", "extraction", "fragmentation" to see whether the obstruction of
  Thm 3.1 is already recorded. It is not.
* Abs/HTML pages of arXiv:2606.02667 (v1, v2).
* Web searches: "sunflower conjecture proven", "sunflower conjecture 2026", "refutation
  sunflower conjecture Fukuyama", "Fukuyama sunflower conjecture error", "sunflower
  conjecture still open 2026".
* Publisher records for the cited journal articles.

## 4. Limitations of this audit

* We did not read every paper citing ALWZ or Rao (2020); a theorem equivalent to Thm 3.1
  could in principle exist in a paper we did not open.
* We did not check non-English literature.
* No attempt was made to contact the authors.
* Accordingly the phrasing used in `paper/main.tex` is: "To the best of our knowledge,
  these statements are new; we make no claim of priority over work we did not read."

## 5. What would falsify the novelty claim

A preprint or paper stating (i) that the $\Gamma(B)$-condition forces size $>B^{|A|}$ and
(ii) that a pair-counting argument requiring large $B$ is therefore incompatible with a
threshold of the form $(ck^{4})^{m}$, together with an application to the 2026 claimed
proofs. We are not aware of such a work.
