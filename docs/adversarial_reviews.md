# Adversarial reviews

Three reviewer personas were run **separately**, each with its own brief, and their
objections were collected before any synthesis. All three personas are simulated by the
same underlying model (the research agent itself); **their agreement is therefore not
independent external verification**, and none of them is a real referee. They are
recorded here because the reasoning they forced is part of the proof record, not because
they constitute peer review.

---

## Reviewer 1 — the hostile specialist

**Brief.** Assume the claimed theorem is false or already known; find the strongest
overlooked literature, counterexamples, false implicit assumptions, and any dependence on
the desired result.

**Verdict.** The mathematical content is correct but the framing is weak; the work is a
referee report on an unrefereed preprint, and the barrier theorem is close to a
tautology. The novelty claim is not supported by any evidence of prior-art search for
*obstruction theorems*, only for the conjecture itself.

**Objections.**

| # | Objection | Severity | Resolution |
|---|---|---|---|
| R1.1 | "Theorem 3.1 is dressed-up triviality: it says you cannot have both a large spread parameter and a small family. Where is the content?" | Medium | Accepted in tone. Rewritten to state the *quantitative* consequence (Proposition 3.4) and to identify the precise pair of incompatible requirements. The theorem is retained because it excludes a whole template, not one proof. |
| R1.2 | "You claim the sunflower conjecture is open, but two preprints claim otherwise; a reader may take your word for the state of the art." | High | Accepted. The openness claim is now explicitly attributed to Rao's 2026 JLMS survey with a quotation, and the two preprints are listed as unrefereed claims. The manuscript says "the sunflower conjecture itself is not resolved by this work". |
| R1.3 | "You did not check whether the obstruction is known in the TCS literature, where 'sunflowers in data structures' is a big topic; e.g. the Rao survey itself discusses spread lemmas." | Medium | Partially accepted. The Rao survey was read in full and its spread case is incorporated (Remark 3.3.1). A broader TCS search was not performed; this is recorded as a limitation in `docs/novelty_audit.md` §4. |
| R1.4 | "Your Theorem 3.1 assumes the extraction produces a *subfamily* with the $\Gamma(B)$-condition; the paper applies the condition to $\mathcal F$ itself. Does your theorem even bite?" | Medium | Accepted and fixed: noted in the proof of Theorem 3.1 that one may take $\mathcal F'=\mathcal F$, so the theorem covers the stronger reading. |
| R1.5 | "You have not produced a single new instance of the sunflower conjecture. Is this worth publishing?" | High | Not resolvable by argument; recorded honestly in the final report and in `results/theorem_status.md` as the main limitation of the project. |

**Unresolved objections.** R1.5 stands.

---

## Reviewer 2 — the proof auditor

**Brief.** Assume the result might be true but the proof is unreliable; check every
definition, quantifier, hypothesis, exceptional case, and inference.

**Verdict.** Mostly sound, with several repairable gaps in the presentation.

**Objections.**

| # | Objection | Severity | Resolution |
|---|---|---|---|
| R2.1 | "Lemma 4 mixes the uniform and non-uniform formulations of the sunflower lemma. State exactly which is used: for families of sets of size at most $m$, the lemma gives a $w$-sunflower when $|\Fa|>m!(w-1)^m$; hence the fallback needs $ck^4\ge (k-1)(m!)^{1/m}$." | High | Accepted. Lemma 4 was rewritten to state the non-uniform form explicitly and to show the implication step by step. |
| R2.2 | "Lemma 5 asserts $e^{c^2}>2ec$ for $c>e$; show it (do not assert it)." | Medium | Accepted. A monotonicity argument for $\phi(c)=c^{2}-1-\log(2c)$ was added. |
| R2.3 | "Corollary 7.1 asserts the existence of critical-window families without proof; a ground set must be large enough." | Medium | Accepted. Existence argument added (choose $X$ with $\binom{|X|}{m}>(ck^4)^m$). |
| R2.4 | "In Lemma 8(v) you divide by $|\Ps_{g(j)}|$; make sure $g(j)=j_\ast$ in Case 2 and that the paper's estimate $|\Ps_{j_\ast}|>(2\beta)^{-1}|\Fa|^2$ is the one being used." | Medium | Accepted; both points are now explicit in the proof of Lemma 8. |
| R2.5 | "Theorem 3.2 is stated too strongly: the paper's proof does cover $m<2ec\,k^{3}$ (via the sunflower lemma). Saying 'applies to no instance' is wrong." | High | Accepted. Theorem 3.2 was reworded: the *machinery* applies to no instance; the proof only reaches its technical steps in the regime where the classical lemma already settles the case. |
| R2.6 | "Theorem 3.1 uses $|\Fa'|>B^m$, which needs $\Fa'$ to be $m$-uniform; state this." | Low | Accepted: stated in the theorem's proof ("$\Fa'$ is $m$-uniform, being a subfamily of the $m$-uniform $\Fa$"). |
| R2.7 | "Check the strict inequality in the middle step of Lemma 3: $\binom mj\le(em/j)^j$ and $e/j<3$ for $j\ge1$." | Low | Accepted and verified ($e\approx2.718<3$). |
| R2.8 | "The empirical claim 'Lemma 2.1 violated in 6 of 36 families' is presented without saying that the Case-3 definition is ambiguous; a reader could think Lemma 2.1 has been refuted." | High | Accepted. The manuscript and `results/verification_report.md` now state explicitly that this is *evidence* and not a refutation, because the Case-3 definition is not well posed (Remark 8.1). |

**Unresolved objections.** None.

---

## Reviewer 3 — the senior research editor

**Brief.** Assume the proof is correct but the contribution may be unimportant or already
known; assess novelty, the strongest defensible significance claim, and presentation.

**Verdict.** Correct, but of modest standing; the natural home is a note, a comment on the
arXiv preprint, or a letter, not a full research article. The strongest defensible claim
is narrower than the title suggests: *"the 2026 claimed proof does not work, and here is
why the general approach it embodies cannot work either."* The paper should not be
presented as advancing the sunflower conjecture.

**Objections.**

| # | Objection | Severity | Resolution |
|---|---|---|---|
| R3.1 | "The title must not suggest the conjecture is resolved or advanced. It is currently titled 'an audit of two 2026 claimed proofs', but the second one was not audited." | High | Accepted. The title was changed to "an audit of the 2026 claimed proof" and the abstract now states explicitly that only the Fukuyama preprint is audited and that Mishra's is not. |
| R3.2 | "Add a positive mathematical result; a pure negative report is weak." | High | Accepted. Proposition 3.4 (quantitative extraction obstruction) was added and Theorem 3.3 (reformulation) retained as the positive structural content. |
| R3.3 | "The novelty section must state what was *not* searched." | Medium | Accepted: `docs/novelty_audit.md` §4 lists the unsearched areas, and the manuscript uses the hedged formulation "to the best of our knowledge". |
| R3.4 | "The empirical section must be clearly separated from the deductive argument." | Medium | Accepted: `results/verification_report.md` begins with an explicit separation statement, and the manuscript labels the whole section as finite evidence. |
| R3.5 | "Do not overstate the consequence for the TCS community: the sunflower conjecture's relation to $P$ vs $NP$ is the authors' claim, not yours." | Medium | Accepted: the manuscript makes no claim about $P$ vs $NP$; the blog's framing is reported as the author's claim only. |

**Unresolved objections.** None.

---

## Synthesis and the final state after review

| Objection | Disposition |
|---|---|
| R1.1, R1.4, R2.5, R2.6, R2.7 | Fixed in the proofs and the manuscript |
| R1.2, R2.1, R2.2, R2.3, R2.4, R3.2, R3.3, R3.4, R3.5 | Fixed in the proofs, docs and manuscript |
| R2.8 | Fixed in the presentation of the computational evidence |
| R1.3 | Partially fixed; the limitation is stated explicitly |
| R1.5 | **Not fixable by argument.** The project contains no new instance of the sunflower conjecture, and the final report says so. |

The reviewers' personas are simulated. No external referee, editor or automated
proof-checker has seen this work, and no claim of external validation is made.
