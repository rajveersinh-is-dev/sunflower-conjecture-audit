# Literature review and verified state of the art

All sources were accessed in October 2026. "Verified" means that the claim attributed to
the source was read in the source itself (abstract page, HTML full text, or the
publisher's record), not merely inferred from a search snippet.

## 1. Foundational

| Source | What it establishes | Where verified |
|---|---|---|
| Erdős & Rado, *Intersection theorems for systems of sets*, J. London Math. Soc. (1) **35** (1960), 85–90 | The sunflower lemma $\operatorname{Sun}(w,k)\le k!(w-1)^k+1$; the lower-bound example $(w-1)^k$; the conjecture itself | Statement and conjecture quoted in Rao (2026) §1 and in Naslund–Sawin (2018) |
| Kostochka, in *The Mathematics of Paul Erdős II*, Springer (1997), 229–235 | First improvement of the $k!$ factor, for $w=3$ | Described in Rao (2026) §1.1 and in ALWZ (2020/2021) |

## 2. The modern bound

| Source | What it establishes | Where verified |
|---|---|---|
| Alweiss, Lovett, Wu, Zhang, *Improved bounds for the sunflower lemma*, Ann. of Math. **194** (2021), 795–815 | $\operatorname{Sun}(w,k)\le (C\log k\log\log k)^{k}$; the *robust* sunflower lemma; the example of $\Omega(\log k)^{k-\sqrt{k}}$ sets with no $(1/2,1/2)$-robust sunflower | Rao (2026) §1.1, §3; Rao's own presentation in the LMS version, which states "This dependence is necessary for robust sunflowers … Nevertheless, it is quite possible that the sunflower conjecture of Erdős and Rado holds in its original form." |
| Rao, *Coding for sunflowers*, Discrete Analysis **2** (2020), 8 pp. | Simplification of ALWZ via Shannon entropy; $\operatorname{Sun}(w,k)\le (C_w\log(pk))^k$ | Rao (2026) §1.1; Bell–Chueluecha–Warnke (2021) |
| Bell, Chueluecha, Warnke, *Note on sunflowers*, Discrete Math. **344** (2021), 112367 | The same bound with a minor variant of the probabilistic step | Quoted in Rao (2026) §1.1 |
| Frankston, Kahn, Narayanan, Park, Ann. of Math. **194** (2021), 475–495 | The "threshold versus fractional expectation-threshold" refinement used in the robust sunflower lemma | Rao (2026) §1.1, reference [11] |

**Best known general upper bound:** $\operatorname{Sun}(w,k)\le (C_w\log k)^k$.
**Lower bound:** $\operatorname{Sun}(w,k)>(w-1)^k$ (Erdős–Rado's own example, described in
Rao (2026) §1).

## 3. The authoritative survey

Rao, *The story of sunflowers*, J. London Math. Soc. **113** (2026), e70380; preprint
arXiv:2509.14790 (v1, 18 Sep 2025). Verified by reading the arXiv HTML full text.
Key statements used in this project:

* §1.1: "Erdős and Rado's conjecture remains open, despite extensive efforts to resolve
  it."
* §1.1 (end): "Nevertheless, it is quite possible that the sunflower conjecture of
  Erdős and Rado holds in its original form."
* §3 (proof of the robust sunflower lemma): the induction on the uniformity splits into
  the case "there exists a set $Z$ with $0<|Z|<k$ contained in at least $r^{\,k-|Z|}$
  sets" and the case "for every non-empty set $Z$, the number of sets of the family
  containing $Z$ is at most $r^{\,k-|Z|}$". The second case is precisely the
  $\Gamma(r)$-condition of Definition 4.2. **This is the structural fact that our
  Theorem 3.3 (reformulation) formalises: the spread case is reached directly by the
  induction, not by an extraction step.**

## 4. Related conjectures (context only)

* Erdős–Szemerédi sunflower conjecture: for $w\ge3$, a $w$-sunflower-free family
  $\mathcal S\subseteq 2^{[n]}$ satisfies $|\mathcal S|<c_w^{\,n}$ with $c_w<2$. The case
  $w=3$ follows from the cap-set theorem (Ellenberg–Gijswijt) via the reduction of
  Alon–Shpilka–Umans; see Naslund–Sawin (2018) and Hegedűs. **The conjecture is open
  for $w\ge4$** (stated explicitly in Hegedűs, *Near-sunflowers and focal families*,
  2024, which we read in the NSF-Public-Access copy).
* The cap-set/$\Delta$-system connection and Naslund–Sawin's "Upper bounds for
  sunflower-free sets" (Proc. AMS **146** (2018), 5097–5106) are the classical route to
  the $w=3$ case of the Erdős–Szemerédi conjecture.

## 5. Claimed proofs found in the literature (status: unrefereed, unverified)

### 5.1 Fukuyama, arXiv:2212.13609 (v1 Dec 2022, v2 27 Apr 2026, v3 22 Jun 2026)

*The Sunflower Conjecture Proven.* Abstract (read in full on the arXiv abs page):
"We demonstrate the truth of the sunflower conjecture by showing that a family $\mathcal F$
of sets each of cardinality at most $m$ includes a $k$-sunflower, if $|\mathcal F|>
(ck^4)^m$ for a constant $c>0$ independent of $m$ and $k$."

Notes verified in the source:

* The base $ck^4$ depends only on $k$, so the claim is the sunflower conjecture
  (Theorem 1.1 of the paper says so explicitly).
* The paper's own "Comments" field: "8 pages to fix the error of Ver. 2. Please visit
  this https URL for additional information on the proof".
* The author's blog series *The Sunflower Conjecture and P vs. NP Problem*
  (sites.psu.edu/sunflowerconjecture) posts the four steps of the proof separately
  between June 2026 and 29 June 2026; in the post of 15 June 2026 the author writes
  that the proof "had been yet to be stable containing some incompleteness and
  irrelevances" and that "there is no fundamental difference between the
  $\left(\frac{ck^2\ln m}{\ln\ln m}\right)^m$ and $(ck^4)^m$ sunflower bounds".
* **Prior track record (relevant context, not an argument):** Fukuyama (arXiv:1809.10318,
  2018/2022) claims $\operatorname{Sun}(3,k)\le cm^{3/4}k$; the ALWZ paper (NSF-Public-Access
  copy, §1) states that this proof "has yet to be verified". We state this as recorded
  history, not as evidence about the 2026 paper.

**Our verdict:** the proof is invalid (Theorem 3.2 of `proofs/main_proof.md`), with four
independent defects, two of which are contradictions among the paper's own displayed
inequalities.

### 5.2 Mishra, arXiv:2606.02667 (v1 1 Jun 2026, v2 8 Jun 2026)

v1 is titled *Erdős Rado Sunflower (Conjecture) Theorem* and claims the full conjecture
("In this paper, we prove the conjecture."). v2 is retitled *Erdős Rado Sunflower Theorem
for Shifted Families* and claims only the shifted case ("We prove the conjecture for
shifted families"), with Theorem 1 giving the recurrence
$f'(k,s)\le s^{2k}$ for $k\le s-1$ and $f'(k,s)\le 2f'(k-1,s)$ otherwise, and Corollary 1
giving $f'(k,s)\le s^{2s-2}2^{k}$, which indeed implies the conjecture for shifted
families with the constant $C(s)=2s^{s-1}$.

We read the **full HTML text** of v2. Structure: a shadow lemma (Lemma 1:
$|\Fa|\le(\tau(\Fa)/k)|\partial\Fa|$), the Frankl shift (Definition 2), a compression
lemma (Lemma 5: in a shifted family with $\tau(\Fa)\le k$, the link $\mathcal A_i$ at
element $i$ has size at least $|\Fa|/2$), a small-$k$ theorem ($f(k,s)\le s^{2k}$ for
$k\le s$), and the shifted-case theorem.

**Our assessment.** We find no defect in the shifted-case argument after inserting one
implicit sentence: *"if $\Fa$ contains an $s$-sunflower we are done; otherwise
$\tau(\Fa)\le s-1\le k$, which is the hypothesis of Lemma 5"*. With that sentence the
induction on $k$ (link at element $1$, which is again shifted) is sound, as is the
shadow bound.

**But the claim is strictly weaker than the conjecture**, for a reason we prove
(Proposition 3.5 of `proofs/main_proof.md`): a Frankl shift can *create* sunflowers, so
"shift the family and apply the shifted case" is not a valid reduction. The author's own
Lemma 4 (Appendix B) bounds the damage at a factor $2$ per individual shift, which is
useless after $\binom n2$ shifts. We exhibit a minimal counterexample
($\{\{1,2,3\},\{1,2,5\},\{1,3,4\}\}$) and, exhaustively, $277$ counterexamples among
the $968$ families of $3$-subsets of $[5]$.

**Our verdict:** arXiv:2606.02667v2 does not resolve the sunflower conjecture either,
though — unlike the Fukuyama preprint — its stated (shifted) claim appears to be correct.

## 6. Search protocol

Searches performed (web search + arXiv listing pages + publisher records):
"sunflower conjecture", "Erdős–Rado sunflower conjecture open 2025 2026", "sunflower
conjecture proven", "Ryser conjecture" (adjacent candidate), "Erdős–Straus conjecture"
(adjacent candidate), "perfect Golomb ruler" (adjacent candidate), "sunflower bound
sub-logarithmic base", "Erdős–Szemerédi sunflower conjecture r=4", "The story of sunflowers
fragmentation lemma", plus a full read of the arXiv HTML of arXiv:2212.13609v3,
arXiv:2509.14790v1, arXiv:2606.02667 (abs pages and HTML).

Adjacent candidate problems were examined and rejected (see `docs/research_log.md`);
the rejection reasons are recorded there, not here.
