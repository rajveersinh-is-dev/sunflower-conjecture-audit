# The Erdős–Rado sunflower conjecture is still open
### An audit of a 2026 claimed proof, and a barrier theorem for spread-extraction strategies

**Status of this repository: a rigorous research report on an *unresolved* problem.**
The sunflower conjecture is **not** resolved here. What *is* established is that the
2026 preprint which claims to resolve it does not, and that the general strategy it
embodies provably cannot resolve it either.

---

## 1. The problem

A family $A_1,\dots,A_w$ of distinct sets is a **$w$-sunflower** if all pairwise
intersections coincide (the common part is the *core*). Erdős and Rado (1960) proved
that every family of more than $k!(w-1)^k$ $k$-element sets contains a $w$-sunflower,
and conjectured that the factorial can be replaced by a constant depending only on $w$:

> **Erdős–Rado sunflower conjecture.** For every $w\ge 3$ there is $C_w>0$ such that
> every family of sets of cardinality at most $m$ with more than $C_w^{\,m}$ members
> contains a $w$-sunflower.

The conjecture is **open** (Rao, *The story of sunflowers*, J. London Math. Soc. **113**
(2026), e70380: "Erdős and Rado's conjecture remains open, despite extensive efforts to
resolve it"). The best known general bound is $\operatorname{Sun}(w,k)\le (C_w\log k)^k$
(Alweiss–Lovett–Wu–Zhang 2021; Rao 2020, 2026; Bell–Chueluecha–Warnke 2021).

In 2026 two unrefereed preprints claimed proofs. This repository audits the more
detailed of them — J. Fukuyama, *The Sunflower Conjecture Proven*
(arXiv:2212.13609v3) — and proves that its proof cannot be correct.

## 2. What this repository establishes

| # | Result | Kind |
|---|---|---|
| **T3.1** | The template *extract a $\Gamma(B)$-spread subfamily, then count pairs* **cannot** prove the sunflower conjecture, for any choice of parameters. | proved theorem |
| **T3.2** | The proof of Theorem 1.1 of arXiv:2212.13609v3 is **invalid**: four independent defects, the two most decisive being contradictions among the paper's own displayed inequalities. | proved theorem |
| **T3.3** | The sunflower conjecture is equivalent to its *spread-or-sunflower* form, which isolates the obstruction. | proved theorem |
| **P3.4** | Quantitative form of the obstruction: a $\Gamma(B)$-spread subfamily retaining a fraction $\delta$ forces $B\le(|\Fa|/\delta)^{1/m}$. | proved theorem |
| **P3.5** | A Frankl shift can **create** an $s$-sunflower (explicit example; 277 exhaustive counterexamples). Hence the second 2026 claimed proof — for *shifted* families (arXiv:2606.02667v2), whose argument appears sound — still does **not** give the conjecture. | proved theorem |
| L1, L2 | The $\Gamma(B)$-condition forces $|\Fa|>B^{|A|}$; the classical Erdős–Rado spread lemma (re-proved). | proved theorems |
| E1–E6 | Machine-checked finite corroboration of every numerical claim in the audit. | computational evidence |

**Not established:** the sunflower conjecture itself (open); a full line-by-line audit of
arXiv:2606.02667; any claim of external peer review (none — the three reviewers are
simulated personas of the same model).

**The next target** (see `proofs/main_proof.md`, Prop. 3.7): must a $\Gamma(B)$-family of
$m$-sets with $B = Ck^{4}$ contain a $k$-sunflower once $|\Fa| > (C'k^{4})^{m}$? Together
with a constant-loss $\Gamma(Ck^{4})$-extraction lemma, this single statement is
equivalent to the sunflower conjecture.

## 3. The four defects in brief

1. **Contradictory parameter conditions.** The proof assumes
   $m>k^{-1}b=k^{3}e^{c^{2}}$ ("otherwise the claim is clear by the sunflower lemma"),
   while its Step-1 estimate requires $3mh^{8}k^{4}<b=k^{4}e^{c^{2}}$. Together these
   give $3k^{3}<e^{-8c}<1$. The machinery is therefore never applicable.
2. **The case split has a gap.** The sunflower-lemma fallback covers only
   $m<2ec\,k^{3}$, while branch 1 needs $m>k^{3}e^{c^{2}}$, and $e^{c^{2}}>2ec$ for
   $c>e$; the interval in between is covered by neither branch.
3. **The "WLOG $\Gamma(b)$-condition" reduction is impossible.** A $\Gamma(B)$-family of
   $m$-sets has more than $B^{m}$ members, so a family of size in the critical window
   $(ck^{4})^{m}<|\Fa|\le b^{m}$ has *no* $\Gamma(B)$-subfamily at all.
4. **A constant in Lemma 2.1 is unjustified.** The paper's own estimates give
   $2\beta(\beta+1)\gamma+2\beta\gamma^{2}$ where the proof asserts $\gamma$; and the
   Case-3 definition of $\sigma^{j}_{-}$ refers to objects that are never defined.

And, for the second claimed proof (arXiv:2606.02667v2, "shifted families"):

5. **The shifted case does not imply the conjecture.** A Frankl shift can *create* a
   sunflower: $\bigl\{\{1,2,3\},\{1,2,5\},\{1,3,4\}\bigr\}$ is 3-sunflower-free, but its
   $(2,3)$-compression is the 3-sunflower $\bigl\{\{1,2,3\},\{1,2,4\},\{1,2,5\}\bigr\}$.
   Hence "shift the family and apply the shifted case" is not a valid reduction.

## 4. Repository layout

```
README.md                     this file
LICENSE                       MIT
CITATION.cff                  citation metadata
docs/
  problem_statement.md        the conjecture, its verified status, selection rationale
  literature_review.md        sources consulted, what each establishes, dates
  novelty_audit.md            what is claimed as new, and what was (not) searched
  proof_ledger.md             status of every lemma, theorem and piece of evidence
  adversarial_reviews.md      three reviewer personas, objections, resolutions
  research_log.md             chronological record incl. failed approaches and retractions
proofs/
  definitions.md              notation and conventions
  lemmas.md                   Lemmas 1–9 with complete proofs
  main_proof.md               Theorems 3.1–3.3, Propositions 3.4–3.6
paper/
  main.tex                    the manuscript (LaTeX)
  references.bib              bibliography
experiments/
  src/audit_machine.py        from-scratch re-implementation + finite checks (E1–E5)
  tests/test_audit_machine.py unit tests wrapping the same checks
  README.md                   how to run, what each experiment does and does not show
results/
  theorem_status.md           authoritative status of every claim
  verification_report.md      computational results, with separation from the proof
  verification_output.txt     raw output of the last run
formalization/
  README.md                   why no proof-assistant artefact is claimed
```

## 5. Reproducing the verification

```bash
python experiments/src/audit_machine.py          # E1–E5, ~1 minute
python -m pytest experiments/tests -q            # unit tests
```

The manuscript is LaTeX; no local TeX toolchain was available in the authoring
environment, so CI compiles it with a standard GitHub Actions TeX image and uploads the
PDF as an artifact. **CI success means the LaTeX compiles and the finite checks pass; it
is not evidence that the central theorems are correct or novel** (they are proved
symbolically in `proofs/`).

## 6. Honest assessment

This is a **rigorous negative result about a specific proof, plus a structural
obstruction theorem** — a genuine contribution to the literature, but *not* a resolution
of the sunflower conjecture and not an S-tier breakthrough. The strongest claim that can
be defended is:

> *The 2026 claimed proof of the Erdős–Rado sunflower conjecture does not work; and the
> strategy it embodies (spread extraction + pair counting) provably cannot work at the
> conjectured scale. The conjecture remains open.*

See `docs/proof_ledger.md` for the status of every individual statement and
`docs/adversarial_reviews.md` for the objections that were raised and how they were
answered.
