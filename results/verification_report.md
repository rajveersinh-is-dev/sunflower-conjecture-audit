# Verification report

## 0. Separation of deductive and computational content

The **deductive** argument of this project is in `proofs/lemmas.md`,
`proofs/main_proof.md` and `paper/main.tex`. Nothing in this report is used as a
premise of any theorem; the report only corroborates finite claims.

Everything below is **finite** evidence produced by
`experiments/src/audit_machine.py` (Python 3.14.6, standard library only, no external
dependencies). The raw output is in `results/verification_output.txt` and is regenerated
by CI on every push.

## 1. What was run

```
python experiments/src/audit_machine.py
```

## 2. Results

### E1 — the classical spread lemma (Lemma 2 of the proofs)

Exhaustive over all families of $m$-subsets of $[n]$ for $n\le 6$, $m\le 3$, $w=3$
(plus random sampling above the exhaustive range): **5039 families checked, no
counterexample**. The lemma is proved analytically in `proofs/lemmas.md`; the experiment
only checks the implementation-independent statement on small instances.

### E2 — coverage of the audited paper's case split

Grid: $k\in\{2,3,4,5,10\}$, $m\in\{2,3,5,10,20,50,100,200,500,1000,10^{4},10^{6}\}$,
$\varepsilon\in\{0.01,0.05,0.1,0.2,0.4,0.6,0.8,0.9\}$ — **480 triples**.

| Quantity | Value |
|---|---|
| triples where branch (I) ($m>k^{3}e^{c^{2}}$) holds | 3 |
| triples where branch (II) ($3mh^{8}k^{4}<b$) holds | 300 |
| triples where the sunflower-lemma fallback is valid | 420 |
| **triples where (I) and (II) hold simultaneously** | **0** |
| triples covered by neither branch | 60 |

The zero in the fourth row is the numerical counterpart of Lemma 6, which proves it
symbolically for all admissible parameters.

### E3 — the extraction obstruction (Lemma 7)

Exhaustive over all families of $2$-subsets of $[5]$: for each $B\in\{1.5,2,2.5,3\}$ and
each family with $|\Fa|\le B^{2}$, all $2^{|\Fa|}$ subfamilies were enumerated and tested
against the $\Gamma(B)$-condition: **2309 families checked, no $\Gamma(B)$-subfamily
exists**, as Lemma 7 predicts.

### E4 — the audited paper's machinery, re-implemented

The four steps were re-implemented from the paper's definitions (no code taken from the
author). Random $\Gamma(B)$-families with a *feasible* $B$ (i.e. one for which the
condition can hold at all), with all other parameter relations of the paper kept intact
($b_+=(hk)^2$, $\beta=\lceil m/c\rceil$, $\gamma=(hb_+)^{-\beta-3}$): **36 families
tested**.

| Claim of the paper | Violated in |
|---|---|
| Lemma 2.1 ($\|\sig_-(\Ms)\|<3^{\beta}\gam\|\sig_+(\Ns)\|$) | **6 of 36** families |
| Step 3 (existence of an admissible core) | **6 of 36** families (exactly the Lemma 2.1 failures) |
| Lemma 2.2(i) (at the core selected by Step 3) | 0 |
| Lemma 2.2(ii) (at the core selected by Step 3) | 0 |
| Proposition 2.3 (count of "good" sets in $\Fa[C]$) | 0 |

**How to read this.** The failures of Lemma 2.1 are *not* a refutation of that lemma,
for two independent reasons. (i) The paper's Case-3 definition of $\sig^{j}_{-}$
refers to objects $U_i$ that are never defined, so $\sig_{-}$ is not well posed in that
case; our implementation uses the most natural reading. (ii) The failures occur exactly
when the paper's own Remark C fails, i.e. when the "exceptional" pairs are not rare
enough — which in a small random family they never are. The rigorous objection to
Lemma 2.1 is therefore the *algebraic* one of Lemma 8 (the constant $\gam$ in Case 2 is
not justified), not the numerical one.

### E5 — targeted test of the paper's displayed inequality (2.3)

The paper's proof of Lemma 2.1 asserts, for every $j\in[0,\beta]$,
$\frac{|(\Ns-\Ms)\cap\Pj|}{|\Ps_{g(j)}|}<\gam$. Testing this inequality directly:
**359 instances checked, 22 violations**, all in "Case 1" and all with ratio exactly
$1.0$, i.e. $(\Ns-\Ms)\cap\Pj = \Pj$. As explained above, these are instances in which
Remark C fails (in our random families $\psi(\varnothing)$ fails, so $\Ms=\varnothing$).
The Case-2 defect (Lemma 8) is a separate, purely algebraic finding: from the paper's
own estimates one obtains $2\beta(\beta+1)\gam+2\beta\gam^{2}$ instead of $\gam$.

### E6 — do Frankl shifts preserve $s$-sunflower-freeness?

Exhaustive over all families of $3$-subsets of $[5]$ ($968$ families): for each family
that is $3$-sunflower-free, all $\binom 52=10$ individual $(i,j)$-compressions were
computed and tested. **277 counterexamples** were found, i.e. families that are
$3$-sunflower-free but whose compression contains a $3$-sunflower. A minimal example
(found by the search): $F=\{\{1,2,3\},\{1,2,5\},\{1,3,4\}\}$, whose $(2,3)$-compression is
$\{\{1,2,3\},\{1,2,5\},\{1,2,4\}\}$, a $3$-sunflower with core $\{1,2\}$.

This is the computational counterpart of Proposition 3.5, and it is the reason why the
second claimed proof (arXiv:2606.02667v2), which establishes the conjecture for
*shifted* families, does not settle the conjecture for arbitrary families.

## 3. What these results do and do not establish

* They **do** corroborate: the spread lemma (Lemma 2) on small instances; the
  impossibility of branches (I) and (II) holding together; the impossibility of
  extracting a $\Gamma(B)$-subfamily from a family of size $\le B^{m}$; the numerical
  fragility of the audited paper's Lemma 2.1.
* They **do not** establish anything about the truth of the Erdős–Rado sunflower
  conjecture, which is a statement about all $m$ and all families, and which is open.
* They **do not** constitute a machine-checked proof of the audit: the audit's four
  defects are proved symbolically in `proofs/`, and the experiments only test them on
  finite instances and on parameter grids.

## 4. Continuous integration

The workflow `.github/workflows/ci.yml` runs on every push and performs three checks:

1. `python experiments/src/audit_machine.py` (experiments E1–E6) and
   `python -m pytest experiments/tests -q`;
2. compilation of `paper/main.tex` with a standard TeX Live image, uploading the PDF as
   a build artifact;
3. a consistency check that greps the README, the docs and the manuscript for any
   statement claiming that the conjecture has been settled, and fails the build if one
   is found. (The wording of this description is chosen so that the check does not
   match itself.)

**Last verified green run:** commit `1a317cd`, run id `39639189628`, all three jobs
successful (the manuscript PDF was produced and uploaded as the artifact
`manuscript-pdf`); the immediately preceding commit `fcc00e6` failed only the
consistency check, because the description of that check quoted the very phrase it
searches for — fixed in `1a317cd`.

Passing CI means that the LaTeX compiles and that the finite checks reproduce. It is
**not** evidence that the central theorems are correct or novel: those are proved
symbolically in `proofs/` and in the manuscript.

## 5. Known limitations of the computational work

* E1 and E3 are exhaustive only for small parameters; larger cases are sampled.
* E2 is a grid scan, not a symbolic proof (the symbolic proof is Lemma 6).
* E4/E5 depend on a reading of the paper's ambiguous Case-3 definition.
* No SAT/SMT solver or proof assistant was used; see `docs/research_log.md` §6 for why
  (no Mathlib available offline in the time budget; the finite claims are covered by the
  Python suite instead).
