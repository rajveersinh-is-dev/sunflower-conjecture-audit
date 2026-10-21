# Research log

Chronological record of the project, including the paths that were considered and
rejected. Failures are preserved deliberately.

## 0. Environment (Phase 1)

* Working directory `C:\Users\davea\Downloads\conj` was empty; no git repository.
* Available: Python 3.14.6, git 2.53, GitHub CLI (`gh`, authenticated as
  `daveaddams91-dev`, scopes `repo`, `workflow`, `user`, `read:org`, `gist`), Lean
  (`elan`), Node, .NET, network access (verified: `https://api.github.com` returns 200).
* Not available: LaTeX (`pdflatex`/`latexmk` absent), Coq, Isabelle, Sage, Julia.
  Consequence: the manuscript is delivered as LaTeX source that is compiled by CI
  (GitHub Actions ships a TeX toolchain); no local PDF is produced. No proof-assistant
  formalisation is claimed (see §6).

## 1. Candidate discovery and selection (Phases 2–3)

Portfolio considered, with the reason for rejection or selection:

| Candidate | Status verified | Why rejected / selected |
|---|---|---|
| Erdős–Straus conjecture ($4/n=1/x+1/y+1/z$) | open (erdosproblems.com #242; verified to $10^{18}$, Mihnea–Dumitru 2025) | A genuine open problem, but the known "type I/type II" theory makes new partial results incremental; low expected novelty. |
| Ryser conjecture (transversals in odd-order Latin squares) | open; Keevash–Pokrovskiy–Sudakov–Yepremyan (2022) give $n-O(\log n/\log\log n)$; order 9 is the first open case | The remaining gap is finite and requires large-scale computation; not feasible here. |
| "Perfect Golomb ruler" (no perfect ruler with $\ge5$ marks) | **solved** (Golomb 1972; MathWorld/Wikipedia) | Dropped: the classical conjecture is already settled. The companion conjecture $G(n)<n^2$ (Erdős) remains open but no attack route was found. |
| Sunflower conjecture (Erdős–Rado) | open; **two unrefereed 2026 preprints claim proofs** | **Selected.** Open, high significance, and — unusually — there is a concrete, checkable question: are the claimed proofs valid? |
| Erdős–Szemerédi sunflower conjecture for $w\ge4$ | open | Interesting but the $w=3$ case required the cap-set theorem; no route for $w=4$. |
| Smallest-$n$ questions for $f(3,4),f(3,5)$ (sunflower-free uniform families) | open (2026 paper gives $39\le f(3,4)\le49$ etc.) | Requires computer-assisted upper bounds beyond what was feasible here. |
| Alon–Tarsi, Rota's basis conjecture, Cap-set asymptotics, $3$-SUM, etc. | open | Not pursued; no attack route within reach. |

Scoring (weights: significance 25 %, originality 20 %, attack route 20 %, conceptual
advance 15 %, clarity 10 %, community relevance 10 %; scores 0–10, judged from the
verified literature status):

| Candidate | Signif. | Orig. | Route | Concept. | Clarity | Relevance | Weighted |
|---|---|---|---|---|---|---|---|
| Sunflower conjecture (audit route) | 9 | 8 | 9 | 8 | 9 | 9 | **8.65** |
| Erdős–Straus | 8 | 5 | 6 | 5 | 9 | 8 | 6.90 |
| Ryser ($n=9$) | 7 | 7 | 3 | 5 | 8 | 7 | 6.25 |
| Erdős–Szemerédi ($w\ge4$) | 7 | 7 | 4 | 7 | 8 | 6 | 6.55 |
| $f(3,k)$ improvements | 5 | 7 | 4 | 4 | 6 | 6 | 5.25 |

Selected: the sunflower conjecture, approached by audit + obstruction analysis.

## 2. Reading the claimed proofs (Phases 4–5)

* Read the **full HTML text** of arXiv:2212.13609v3 (Fukuyama) and extracted the
  parameter definitions: $c=e^{1/\varepsilon}$, $h=e^{c}$, $b=(hk)^2$, $\beta=\lceil m/c\rceil$,
  $\gamma=(hb_+)^{-\beta-3}$, $b=k^{4}e^{c^{2}}$.
* Read arXiv:2509.14790 (Rao's survey, the authoritative account of the state of the art)
  to fix the framework: the $\Gamma$-condition is the *second case* of an induction, and
  the known bound is $(C_w\log k)^k$.
* Located the author's blog series (six posts, June 2026) which assembles the same proof
  step by step; used only as corroboration that the preprint is the current state of the
  claim.
* Checked arXiv:2606.02667 (Mishra): v1 claimed the full conjecture; v2 (8 June 2026)
  claims only the shifted case. Not audited further (time).

## 3. First attack: reading the proof line by line (Phase 6)

First three candidate defects, in the order they were found:

1. **"WLOG $\Gamma(b)$-condition" is impossible.** The $\Gamma(B)$-condition applied to
   $S=A\in\Fa$ gives $|\Fa|>B^{|A|}$; for uniform families $|\Fa|>B^{m}$. A family of
   size in the critical window $(ck^4)^m<\|\Fa\|\le b^m$ therefore admits **no**
   $\Gamma(B)$-subfamily at all, so the reduction cannot be performed. *(Confirmed.)*
2. **Contradiction inside the parameter conditions.** The case split demands
   $m>k^{-1}b=k^{3}e^{c^{2}}$; the Step-1 chain demands $3mh^{8}k^{4}<b=k^{4}e^{c^{2}}$.
   Together: $3k^{3}<e^{-8c}<1$. *(Confirmed.)*
3. **The sunflower-lemma fallback does not cover the gap.** It needs
   $ck^{4}>(k-1)(m!)^{1/m}$, i.e. $m<2ec\,k^{3}$, whereas branch 1 needs
   $m>k^{3}e^{c^{2}}$, and $e^{c^{2}}>2ec$ for $c>e$. *(Confirmed.)*

## 4. Failed and abandoned intermediate ideas (recorded, not hidden)

* **Attempt to refute the *conjecture* rather than the proof.** No route; the conjecture
  is believed true, and no counterexample is plausible. Abandoned.
* **Attempt to repair Fukuyama's proof.** Two repairs were analysed: (i) replace the
  constant $3^{\beta}$ in Lemma 2.1 by $O(2^{\beta}\beta^{2})$ — Lemma 8 shows this is
  forced, but the repair does not by itself restore the theorem; (ii) re-parameterise
  so that the counting estimate works with $B\le ck^{4}$ — Theorem 3.1 shows this is
  impossible, because the $\Gamma(B)$-condition then forces the family to be larger than
  the conjecture's threshold. Both routes closed; documented as open question 2 in
  Proposition 3.6.
* **Attempt to use a "nearly lossless extraction" to evade the barrier.** Any extraction
  that retains a constant fraction of the family forces $B\le(|\Fa|/\delta)^{1/m}$
  (Proposition 3.4), so no improvement of the extraction lemma can help at the
  conjectured scale. This produced Proposition 3.4 instead of a proof.
* **An earlier, incorrect reading of Case 1 of Lemma 2.1** suggested another
  contradiction; re-derivation showed Case 1 is valid (because $f(j)$ true implies
  $\Pj\subseteq\Ns_{\ast}$). *Retracted* — recorded in `docs/proof_ledger.md`.
* **An earlier, incorrect reading of Proposition 2.3** suggested the counting argument
  over-counts "good" sets; re-derivation showed the paper's conclusion does follow.
  *Retracted*; the computational test now confirms $0$ violations there.
* **Attempted verification of Mishra's v2 claim.** The full HTML text of arXiv:2606.02667v2
  was read. The shifted-case argument (shadow lemma + link-at-1 induction) appears sound
  once the implicit step "if $\Fa$ contains an $s$-sunflower we are done, otherwise
  $\tau(\Fa)\le s-1\le k$" is inserted — this is the hypothesis of the paper's Lemma 2,
  which the proof of its Theorem 1 uses without stating it. However, the claim is
  strictly weaker than the conjecture: a Frankl shift can create a sunflower (explicit
  counterexample found and verified by exhaustive search, 277 among 968 families), so
  the shifting reduction does not work. This is recorded as Proposition 3.5.

## 5. Computational work (Phase 7)

`experiments/src/audit_machine.py` was written from the paper's definitions (not copied
from any source). It contains: an exhaustive checker for the spread lemma (E1); a
coverage analysis of the paper's case split (E2); an exhaustive checker for the
extraction obstruction (E3); a from-scratch re-implementation of the paper's four steps
with tests of Lemmas 2.1, 2.2 and Proposition 2.3 (E4); and a targeted test of the
paper's displayed inequality (2.3) (E5).

Bugs in my own re-implementation found and fixed during this phase: (i) `sigma_minus`
initially used the argument family instead of `(N - N') ∩ P_j`, contrary to the paper's
text; (ii) Lemma 2.2 was initially tested on *all* cores instead of the core selected by
Step 3; (iii) an overflow in `exp(c)` for large $c$ was replaced by log-space
comparisons. After these fixes, Lemmas 2.2(i),(ii) and Proposition 2.3 hold in every
tested instance, while Lemma 2.1 fails in 6 of 36 — the honest reading being that the
paper's Lemma 2.1 is not merely unverified but numerically fragile, with the caveat that
the Case-3 definition is ambiguous.

## 6. Formal verification (Phase 11)

Lean (`elan`) is present but no Mathlib is installed and fetching/building it was not
feasible in the time budget; no formal proof is claimed. The finite claims of the audit
are instead machine-checked by the Python suite (which is run in CI), and the symbolic
claims are proved in `proofs/` and in the manuscript. This limitation is stated in the
README and in the final report.

## 7. Review and revision (Phase 10)

Three reviewer personas were run separately (see `docs/adversarial_reviews.md`).
Objections that changed the work:

* The proof auditor required the case-split conclusion to be stated precisely: the
  argument does cover $m<2ec\,k^{3}$ via the classical sunflower lemma; the machinery
  itself is never applicable. The statement of Theorem 3.2 was reworded accordingly.
* The proof auditor required an explicit existence argument for the critical-window
  families (Corollary 7.1) — added.
* The hostile specialist required that the barrier theorem cover the case where the
  paper assumes the $\Gamma$-condition on $\mathcal F$ itself rather than on an
  extracted subfamily — noted in the proof of Theorem 3.1 (take $\mathcal F'=\mathcal F$).
* The senior editor required an explicit positive statement; Proposition 3.4 was added
  as the quantitative form of the obstruction.

## 8. Final state

See `results/theorem_status.md` for the authoritative status of every claim and
`README.md` for the summary.
