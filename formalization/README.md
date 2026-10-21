# Formalization

**No proof-assistant artefact is claimed in this project.**

## Why

* The authoring environment has a Lean 4 toolchain (`elan`), but no Mathlib, and no
  network-fetched Mathlib build was completed within the time budget.
* The quantitative core of the audit (Lemmas 3–8) is a set of inequalities involving
  $\exp$, $\log$ and factorials. Formalising them faithfully requires Mathlib's
  `Real.exp`/`Real.log` theory and its supporting library; re-deriving that infrastructure
  was not feasible here, and a half-formalised artefact would be worse than none.
* Coq, Isabelle and Sage were not available in the environment.

## What was done instead

* Every algebraic claim of the audit is proved symbolically, by hand, with all
  intermediate steps displayed, in `proofs/lemmas.md` and `proofs/main_proof.md`; the
  same argument appears in the manuscript `paper/main.tex`.
* Every *finite* numerical claim (the coverage grid, the exhaustive small-instance
  checks, the direct tests of the audited paper's displayed inequalities) is
  machine-checked by `experiments/src/audit_machine.py` and re-run in CI.
* The parameter algebra was additionally verified in log space in code, so that the
  comparisons are performed without floating-point overflow in the region
  $c=\exp(1/\varepsilon)$ with $\varepsilon\to 0$.

## If someone wants to formalise this

The natural target is a Lean file stating:

1. `lemma gamma_forces_size : Gamma B F -> A ∈ F -> F.card > B ^ A.card`;
2. `lemma spread_lemma` (the Erdős–Rado spread lemma);
3. `lemma branch_I_branch_II_incompatible : ...` (Lemma 6);
4. `lemma extraction_obstruction` (Lemma 7).

Statements 1, 2 and 4 are elementary and would formalise quickly; statement 3 needs
care with `Real.exp` monotonicity. We estimate this at a few hundred lines of Lean 4
with Mathlib, and we regard it as a good target for a follow-up contribution.
