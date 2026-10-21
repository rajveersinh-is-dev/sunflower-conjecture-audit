# Main results

Complete proofs of the statements claimed in this project. Lemmas are proved in
`proofs/lemmas.md`; notation in `proofs/definitions.md`.

Throughout, $k$ (resp. $w$) denotes the number of petals, $m$ the uniformity, $c>0$ a
constant, $h=\exp(c)$, $B>1$ a "spread" parameter, and $b=k^{4}\exp(c^{2})$ the value
of $B$ used by the preprint audited here.

---

## Theorem 3.1 (barrier: the spread-extraction + pair-counting paradigm is infeasible)

**Theorem 3.1.** Let $c>0$, $k\ge 2$, $m\ge 1$, $B>1$. Consider an argument that
purports to prove the sunflower conjecture by

1. replacing the given family $\mathcal F$ by a subfamily $\mathcal F' \subseteq \mathcal F$
   satisfying the $\Gamma(B)$-condition, and
2. applying a pair-counting estimate of the type used in arXiv:2212.13609v3, which
   requires (Lemma 3)
   $$B \;>\; 3\,m\,e^{8c}k^{4}.$$

Then the argument cannot treat an $m$-uniform family $\mathcal F$ with
$$(ck^{4})^{m} \;<\; |\mathcal F| \;\le\; 2\,(ck^{4})^{m}.$$
Such families exist for every $c,k,m$. Consequently **no** argument of this template can
prove the sunflower conjecture.

**Proof.** By step 1, $\mathcal F'$ satisfies the $\Gamma(B)$-condition and is
$m$-uniform; Lemma 1 (or Corollary 1.1) therefore gives $|\mathcal F'| > B^{m}$. Since
$\mathcal F' \subseteq \mathcal F$,
$$B^{m} \;<\; |\mathcal F'| \;\le\; |\mathcal F| \;\le\; 2\,(ck^{4})^{m},$$
and taking $m$-th roots,
$$B \;<\; 2^{1/m}\,c\,k^{4} \;\le\; 2\,c\,k^{4}. \tag{1}$$

On the other hand step 2 requires $B > 3me^{8c}k^{4}$ (Lemma 3). For $m\ge 1$ and
$c>0$ we have
$$3\,m\,e^{8c} \;>\; 2c,$$
because this is equivalent to $3m > 2c\,e^{-8c}$, and the function $c\mapsto c e^{-8c}$
satisfies $\max_{c>0} c e^{-8c} = 1/(8e) < 3/2 \le 3m/2$. Hence
$$B \;>\; 3\,m\,e^{8c}k^{4} \;>\; 2\,c\,k^{4}, \tag{2}$$
contradicting (1). $\blacksquare$

**Remark 3.1.1 (the gap cannot be closed by re-parameterisation).** The obstruction is
not an artefact of the particular constants used by the audited preprint. Any template
that (i) extracts a $\Gamma(B)$-spread subfamily and (ii) needs a pair-counting estimate
with $B > \Psi(m,k,c)$ for some $\Psi$ growing with $m$, faces the same tension: by
Lemma 1 the extraction requires $B^{m} < |\mathcal F| \approx (ck^{4})^{m}$, i.e.
$B \lesssim ck^{4}$, while (ii) asks for $B$ to be large. Only if the counting estimate
works for $B \le ck^{4}$ can the template succeed; but then the counting estimate is
evaluated at a spread parameter at which the *classical* spread lemma (Lemma 2) already
applies only for $B > (k-1)m$, which is $\gg ck^{4}$ for $m=k$. This is the conceptual
core of the barrier.

---

## Theorem 3.2 (audit verdict on arXiv:2212.13609v3)

**Theorem 3.2.** The proof of Theorem 1.1 in *J. Fukuyama, "The Sunflower Conjecture
Proven", arXiv:2212.13609v3 (22 June 2026)* does not establish that theorem. More
precisely: the pair-counting machinery of the paper is applicable to **no** value of
its parameters; the only regime in which the proof reaches its first technical step is
the regime in which the classical Erdős–Rado sunflower lemma already settles the case
trivially. In addition, the case split leaves a nonempty interval of values of $m$
uncovered, the "without loss of generality" reduction on which the whole proof rests is
unavailable in the critical range of the theorem, and one of its central lemmas is
stated with a constant that does not follow from the paper's own estimates.

**Proof.** We exhibit four independent defects; each is proved below.

### (a) The counting estimate and the case split are contradictory (Lemma 6)

The proof of Theorem 1.1 assumes
$$\text{(I)}\qquad m > k^{-1}b = k^{3}e^{c^{2}},$$
"otherwise the claim is clear by the sunflower lemma", and the Step 1 estimate
(Remark B) uses
$$\text{(II)}\qquad 3mh^{8}k^{4} < b = k^{4}e^{c^{2}},$$
which is necessary for the last inequality of the displayed chain (Lemma 3).
By Lemma 6, (I) and (II) cannot hold simultaneously: they would give
$3k^{3} < e^{-8c} < 1$.

Since (II) is *necessary* for the Step 1 estimate (Lemma 3), branch (I) is empty: the
paper's pair-counting machinery is never applicable. The proof therefore only reaches
Step 1 through branch (II), where the sunflower lemma is invoked; and by Lemma 4 that
fallback is valid only for $m<2ec\,k^{3}$.

### (b) The case split has a gap (Lemma 5)

The fallback branch (II) can only be discharged when $m < 2ec\,k^{3}$ (Lemma 4), whereas
branch (I) requires $m > k^{3}e^{c^{2}}$, and $e^{c^{2}} > 2ec$ for $c>e$ (Lemma 5).
Hence the interval $[2ec\,k^{3},\, k^{3}e^{c^{2}}]$ is covered by neither branch. So even
without (a), the argument does not treat all instances.

### (c) The "WLOG $\Gamma(b)$-condition" reduction is unavailable (Lemma 7)

The proof begins: *"Assume WLOG that $\mathcal F$ given by Theorem 1.1 satisfies the
$\Gamma(b)$-condition, which implies $|\mathcal F|>b^{m}$."*

The conditional is correct (Lemma 1), but the reduction is not. A $\Gamma(B)$-family of
$m$-sets has more than $B^{m}$ members (Corollary 1.1); therefore a family of size at
most $B^{m}$ — and in particular a family of size in the critical window
$(ck^{4})^{m} < |\mathcal F| \le b^{m}$, which exists for every $m,k$ (Corollary 7.1) —
has **no** subfamily satisfying the $\Gamma(B)$-condition (Lemma 7). No extraction
lemma can change this, because extraction can only decrease the size of the family.

Moreover, the defect cannot be repaired by choosing a smaller spread parameter: if the
$\Gamma$-condition is instead imposed with $B \le ck^{4}$, then the Step 1 estimate
requires $B > 3me^{8c}k^{4} > 2ck^{4}$ (Lemma 3 and the inequality used in Theorem 3.1),
again impossible. This is precisely the barrier of Theorem 3.1.

### (d) The constant in Lemma 2.1 does not follow from the paper's estimates (Lemma 8)

In "Case 2 of $j$" the paper asserts $|({\cal N}-{\cal M})\cap{\cal P}_j|
< \gamma\,|{\cal P}_{g(j)}|$, but the paper's own Remark C and the definition of
$f(j)$ only give $|({\cal N}-{\cal M})\cap{\cal P}_j|/|{\cal P}_{g(j)}|
< 2\beta(\beta+1)\gamma + 2\beta\gamma^{2}$ (Lemma 8). Propagating this through the
three cases replaces the constant $3^{\beta}$ in the statement of Lemma 2.1 by
$O(2^{\beta}\beta^{2})$; since $3^{\beta}/(2^{\beta}\beta^{2})\to\infty$, the two
differ by an exponential factor in $\beta \approx m/c$. In addition, the Case-3
definition of $\sigma^{j}_{-}$ refers to objects $U_i$ that are never defined
(Remark 8.1), so the Case-3 estimate is not even well posed.

Since (a), (b), (c), (d) are independent of one another, the theorem follows. $\blacksquare$

**Corollary 3.2.1.** The Erdős–Rado sunflower conjecture is *not* resolved by
arXiv:2212.13609v3. Its Theorem 1.1 remains an unproved claim.

**Remark 3.2.2 (scope of the verdict).** Theorem 3.2 says that *the proof as written*
fails. It does not say that the theorem is false, nor that no proof of it exists; it
also does not adjudicate the correctness of the *ideas* in the paper. The claims of
Lemma 3.2(a)–(c) are statements about the parameter algebra of the submitted proof and
are independent of the truth of the sunflower conjecture.

---

## Theorem 3.3 (reformulation: where the difficulty actually sits)

**Theorem 3.3.** Let $w \ge 3$. The following are equivalent.

1. *(Sunflower conjecture for $w$ petals.)* There is a constant $C_w>0$ such that every
   family of sets of cardinality at most $m$ with more than $C_w^{\,m}$ members
   contains a $w$-sunflower.
2. *(Spread-or-sunflower form.)* There is a constant $C_w>0$ such that every family
   $\mathcal F$ of sets of cardinality at most $m$ with $|\mathcal F|>C_w^{\,m}$ either
   contains a $w$-sunflower, or contains a subfamily $\mathcal F'$ that is $\kappa$-spread
   with $\kappa>(w-1)m$.

**Proof.** (2) $\Rightarrow$ (1): if $\mathcal F$ contains a $w$-sunflower we are done;
otherwise take the $\kappa$-spread subfamily $\mathcal F'$ with $\kappa>(w-1)m$ and apply
Lemma 2.

(1) $\Rightarrow$ (2): let $\mathcal F$ have more than $C_w^{\,m}$ members. By (1) it
contains a $w$-sunflower, which is the first alternative. $\blacksquare$

**Remark 3.3.1.** Theorem 3.3 isolates the bottleneck of the "spread" approach: by
Lemma 2 the only tool available on the spread side is the requirement that the spread
parameter exceed $(w-1)m$, and by Lemma 1 a $\Gamma(B)$-spread family is automatically
of size $>B^{m}$. The conjecture asks for a threshold $C_w^{\,m}$ independent of $m$,
whereas the classical spread lemma needs a spread parameter of order $w^{2}$ when
$m=w$. The modern approach (Alweiss–Lovett–Wu–Zhang 2021; Rao 2020 and 2026;
Bell–Chueluecha–Warnke 2021) sidesteps Lemma 2 by using *robust* sunflowers, which
yields the base $O(\log k)$ rather than the conjectured base $O(1)$; the
optimality example of Alweiss–Lovett–Wu–Zhang shows that the robust route cannot
reach base $O(1)$.

---

## Proposition 3.4 (quantitative form of the extraction obstruction)

**Proposition 3.4.** Let $\mathcal F$ be an $m$-uniform family and let
$\mathcal F' \subseteq \mathcal F$ satisfy the $\Gamma(B)$-condition. Then
$$B^{m} \;<\; |\mathcal F'| .$$
Consequently, if $\mathcal F'$ retains a fraction $\delta\in(0,1]$ of $\mathcal F$, i.e.
$|\mathcal F'|\ge\delta|\mathcal F|$, then
$$B \;\le\; \bigl(|\mathcal F|/\delta\bigr)^{1/m}.$$
If in addition $\mathcal F$ contains no $w$-sunflower, then
$$B \;\le\; \min\Bigl\{\,(w-1)m,\; (|\mathcal F|/\delta)^{1/m}\Bigr\}.$$

**Proof.** The first inequality is Corollary 1.1 applied to $\mathcal F'$. If
$|\mathcal F'|\ge\delta|\mathcal F|$, then $B^{m}<|\mathcal F'| \le |\mathcal F|/\delta$,
giving the second display after taking $m$-th roots. For the last display: if
$B>(w-1)m$, then Corollary 2.1 gives a $w$-sunflower inside $\mathcal F'$, hence inside
$\mathcal F$; so a sunflower-free $\mathcal F$ forces $B\le (w-1)m$. $\blacksquare$

**Remark 3.4.1 (why this is the heart of the matter).** Proposition 3.4 quantifies the
tension that Theorem 3.1 exhibits non-quantitatively. A spread-based proof must
(i) extract a $\Gamma(B)$-spread subfamily, (ii) keep a non-negligible fraction of the
family, and (iii) find a sunflower at a spread parameter that is *small* (at most
$(w-1)m$, by Corollary 2.1). But (i)+(ii) force that spread parameter to be at most
$|\mathcal F|^{1/m}$, while the pair-counting estimate of \Fuk{Step~1} requires it to be
of order $m e^{8c}k^{4}$. For the conjectured threshold $|\mathcal F|\approx(ck^{4})^{m}$
these two requirements differ by an exponential factor in $m$.

---

## Proposition 3.5 (a theorem for shifted families does not imply the conjecture)

**Proposition 3.5.** Let $\mathcal F\subseteq 2^{[n]}$ be a family and let $1\le i<j\le n$.
The Frankl $(i,j)$-compression $C_{ij}$ (as defined in Mishra, arXiv:2606.02667v2,
Definition 2) can create $s$-sunflowers: there are families $\mathcal F$ that are
$s$-sunflower-free while $C_{ij}(\mathcal F)$ contains an $s$-sunflower.

Explicitly, with $n\ge 5$,
$$\mathcal F=\bigl\{\{1,2,3\},\ \{1,2,5\},\ \{1,3,4\}\bigr\}$$
is $3$-sunflower-free, whereas
$$C_{2,3}(\mathcal F)=\bigl\{\{1,2,3\},\ \{1,2,5\},\ \{1,2,4\}\bigr\}$$
is a $3$-sunflower with core $\{1,2\}$.

**Proof.** The pairwise intersections in $\mathcal F$ are
$\{1,2,3\}\cap\{1,2,5\}=\{1,2\}$, $\{1,2,3\}\cap\{1,3,4\}=\{1,3\}$ and
$\{1,2,5\}\cap\{1,3,4\}=\{1\}$; these are not all equal, so $\mathcal F$ contains no
$3$-sunflower.

For the compression: $\{1,2,3\}$ and $\{1,2,5\}$ contain $i=2$ and are therefore left
unchanged; $\{1,3,4\}$ does not contain $2$, contains $3$, and
$(\{1,3,4\}\setminus\{3\})\cup\{2\}=\{1,2,4\}\notin\mathcal F$, so it is replaced by
$\{1,2,4\}$. In $C_{2,3}(\mathcal F)$ all three pairwise intersections equal $\{1,2\}$,
so the compressed family is a $3$-sunflower with core $\{1,2\}$. $\blacksquare$

**Corollary 3.5.1.** A theorem asserting the sunflower conjecture for *shifted*
families does not, by itself, give the conjecture for arbitrary families: the reduction
"shift $\mathcal F$ and apply the shifted case" fails, because the shift may create the
very sunflower one is looking for. Mishra's own Lemma 4 (arXiv:2606.02667v2, App. B)
bounds the damage at a factor $2$ per individual shift; since a full compression
performs $\binom n2$ shifts, that estimate is useless for the conjecture. This explains
why the same author's v1 (1 June 2026), which claimed the full conjecture, was replaced
by v2 (8 June 2026), which claims only the shifted case.

**Remark 3.5.2 (exhaustive evidence).** An exhaustive search over all families of
$3$-subsets of $[5]$ ($968$ families) finds $277$ families that are $3$-sunflower-free
but whose $(i,j)$-compression contains a $3$-sunflower (experiment E6 in
`experiments/src/audit_machine.py`).

**Remark 3.5.3 (what would close the gap).** To deduce the general conjecture from a
shifted-case theorem, one would need a compression operator that never creates an
$s$-sunflower, or one that creates at most a constant number of them. No such operator
is known to us; this is an open question raised by the second claimed proof.

---

## Proposition 3.6 (what the audit does and does not establish)

**Proposition 3.6.** The following statements are established by this project.

* (E1) The sunflower conjecture is open; the best known general upper bound is
  $\operatorname{Sun}(w,k)\le (C_w\log k)^{k}$ (Rao 2026, J. London Math. Soc. 113(1));
  the classical bound is $\operatorname{Sun}(w,k)\le k!(w-1)^k+1$; Erdős–Rado's example
  gives $\operatorname{Sun}(w,k)>(w-1)^k$. *Status: established fact (cited).*
* (E2) arXiv:2212.13609v3 does not prove the sunflower conjecture (Theorem 3.2).
  *Status: proved theorem.*
* (E3) The spread-extraction + pair-counting template cannot prove the sunflower
  conjecture (Theorem 3.1). *Status: proved theorem.*
* (E4) The spread-or-sunflower reformulation (Theorem 3.3) isolates the obstruction.
  *Status: proved theorem.*

**Proof.** (E1) is a citation of the literature documented in `docs/literature_review.md`;
(E2), (E3), (E4) are Theorems 3.2, 3.1 and 3.3 above. $\blacksquare$

---

## Proposition 3.7 (open questions left by this project)

**Proposition 3.7.** The following are *not* settled here and are recorded as open:

1. Whether the sunflower conjecture is true — untouched by this project.
2. **The precise next target.** By Theorem 3.3 and Corollary 2.1, the conjecture would
   follow from the following statement, which is exactly the bottleneck the barrier
   exposes:

   > **(Open Question 1.)** Let $\mathcal F$ be a $\Gamma(B)$-family of $m$-element
   > sets with $B = C k^{4}$ for an absolute constant $C$. Must $\mathcal F$ contain a
   > $k$-sunflower once $|\mathcal F| > (C'k^{4})^{m}$ for some absolute $C'$?

   Equivalently (Theorem 3.3), it suffices to prove the *spread-or-sunflower* form of
   the conjecture. Two sub-questions arise: (i) does the spread case admit a proof at
   spread parameter $B \asymp k^{4}$ (the classical spread lemma of Lemma 2 needs
   $B>(k-1)m$, which is far too large), and (ii) does every family of $m$-sets have a
   $\Gamma(Ck^{4})$-spread subfamily of size $\Omega(|\mathcal F|)$ (a quantitative
   "fragmentation" lemma; Proposition 3.4 shows that any such extraction must satisfy
   $B\le (|\mathcal F|/\delta)^{1/m}$, so the required statement is sharp in the
   constant but not in the exponent)?
3. Whether the *strategy* of arXiv:2212.13609v3 can be repaired. The corrections
   identified in Theorem 3.2(a),(b) are of the type "replace $3^{\beta}$ by
   $O(2^{\beta}\beta^{2})$"; whether the remainder of the argument survives such a
   correction was not determined, and Lemma 3.1 suggests it cannot survive at the
   conjectured scale.
4. Whether a compression that never creates an $s$-sunflower exists (Proposition 3.5);
   such a compression would make the shifted case of arXiv:2606.02667v2 sufficient for
   the general conjecture.
5. The status of arXiv:2606.02667 (Mishra). We have *not* found a defect in its
   shifted-case argument once the single implicit step "if $\mathcal F$ already contains
   an $s$-sunflower we are done, otherwise $\tau(\mathcal F)\le s-1\le k$, which is the
   hypothesis of its Lemma 2" is inserted; but by Proposition 3.5 the shifted case does
   not imply the general conjecture, so that preprint does not resolve it either. A
   complete line-by-line audit of that preprint (its Appendices A and B) was not
   performed here.
