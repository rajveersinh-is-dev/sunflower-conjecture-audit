# Lemmas

All statements are proved here in full unless explicitly marked otherwise.
Notation: see `proofs/definitions.md`.

---

## Lemma 1 (the $\Gamma(B)$-condition forces the family to be large)

**Lemma 1.** Let $\mathcal F$ be a nonempty family satisfying the $\Gamma(B)$-condition
for some $B>1$, and let $A \in \mathcal F$. Then
$$|\mathcal F| \;>\; B^{|A|}.$$

**Proof.** Since $A \in \mathcal F$, the set $A$ is contained in at least one member of
$\mathcal F$, namely $A$ itself; hence $|\mathcal F[A]| \ge 1$. Applying the
$\Gamma(B)$-condition with $S=A$ gives
$$1 \;\le\; |\mathcal F[A]| \;<\; B^{-|A|}\,|\mathcal F| ,$$
and division by $B^{-|A|}>0$ yields $|\mathcal F| > B^{|A|}$. $\blacksquare$

**Corollary 1.1.** If $\mathcal F$ is $m$-uniform and satisfies the $\Gamma(B)$-condition,
then $|\mathcal F| > B^{m}$. *Proof.* Apply Lemma 1 with any $A\in\mathcal F$,
$|A|=m$. $\blacksquare$

**Remark 1.2 (why this matters).** Lemma 1 says that a $\Gamma(B)$-family is *automatically*
huge — at least $B^{\text{(size of its smallest member)}}$. This is the elementary
obstruction at the heart of the audit: a family of size $\approx (c w^4)^{m}$ cannot
possibly satisfy a $\Gamma(B)$-condition with $B > c w^4$.

---

## Lemma 2 (Erdős–Rado spread lemma)

**Lemma 2.** Let $\mathcal F$ be a family of sets of cardinality at most $m$, with
$|\mathcal F| = N > 0$. Suppose that every element occurring in $\mathcal F$ belongs to
at most $N/\kappa$ members of $\mathcal F$ (i.e. $\mathcal F$ is $\kappa$-spread), with
$\kappa > 1$. If
$$\kappa \;>\; (w-1)\,m$$
then $\mathcal F$ contains a $w$-sunflower.

**Proof.** Let $A_1,\dots,A_t$ be a maximal (by inclusion) collection of pairwise
disjoint members of $\mathcal F$.

*Case 1: $t \ge w$.* Then $A_1,\dots,A_w$ are pairwise disjoint, i.e. a $w$-sunflower
with empty core. $\blacksquare$

*Case 2: $t \le w-1$.* Put $U = A_1\cup\dots\cup A_t$, so $|U| \le t m \le (w-1)m$.
By maximality, every $A\in\mathcal F$ meets $U$ (otherwise $A_1,\dots,A_t,A$ would be a
larger collection of pairwise disjoint members). Hence
$$N \;=\; \sum_{A\in\mathcal F} 1 \;\le\; \sum_{A\in\mathcal F} |A\cap U|
\;=\; \sum_{x\in U} \bigl|\mathcal F[\{x\}]\bigr|
\;\le\; |U|\cdot \frac{N}{\kappa}
\;\le\; (w-1)m\,\frac{N}{\kappa}.$$
Dividing by $N>0$ and multiplying by $\kappa$ gives $\kappa \le (w-1)m$, contradicting
the hypothesis $\kappa > (w-1)m$. $\blacksquare$

**Corollary 2.1 (the spread case).** Let $\mathcal F$ be an $m$-uniform family
satisfying the $\Gamma(B)$-condition. If $B > (w-1)m$, then $\mathcal F$ contains a
$w$-sunflower.

*Proof.* By Remark 4.3(i) the $\Gamma(B)$-condition implies the $B$-spread condition;
apply Lemma 2 with $\kappa = B$. $\blacksquare$

**Remark 2.2.** Lemma 2 is *classical* (it is the "spread" version of the Erdős–Rado
sunflower lemma); it is re-proved here because it is the only tool available on the
spread side of the sunflower conjecture, and because its exact hypothesis
("spread parameter $>\ (w-1)m$") is what pins down the barrier of Theorem 3.1.

---

## Lemma 3 (the counting estimate of arXiv:2212.13609v3 forces $B>3me^{8c}k^4$)

**Lemma 3.** In the proof of Theorem 1.1 of arXiv:2212.13609v3 (v3, 22 June 2026) the
displayed chain in "Step 1, part B" is
$$|\mathcal P_j| \;<\; \binom mj b^{-j}|\mathcal F|^{2}
\;<\; \Bigl(\frac{b}{3m}\Bigr)^{-j}|\mathcal F|^{2}
\;<\; (h^{8}k^{4})^{-j}|\mathcal F|^{2}
\qquad (j\in(\beta,m]),$$
where $h=\exp(c)$ and $\beta=\lceil m/c\rceil$. The last inequality in this chain is
valid only if
$$3\,m\,h^{8}\,k^{4} \;<\; b ,$$
i.e. only if $3\,m\,e^{8c}k^{4} < b$.

**Proof.** The middle inequality uses $\binom mj \le (em/j)^j$ together with $j\ge 1$:
$$\binom mj b^{-j} \le \Bigl(\frac{em}{jb}\Bigr)^{j} \le \Bigl(\frac{3m}{b}\Bigr)^{j}
=\Bigl(\frac{b}{3m}\Bigr)^{-j},$$
the last step because $e/j \le e < 3$ for $j\ge 1$. The final inequality is
$\bigl(\frac{b}{3m}\bigr)^{-j} < (h^8k^4)^{-j}$, which for $j \ge 1$ is equivalent to
$\frac{b}{3m} > h^{8}k^{4}$, i.e. $b > 3mh^{8}k^{4} = 3me^{8c}k^{4}$. $\blacksquare$

---

## Lemma 4 (the sunflower-lemma fallback of arXiv:2212.13609v3 covers only small $m$)

**Lemma 4.** Let $c>0$, $k\ge 2$, $m\ge 1$. The fallback branch of arXiv:2212.13609v3
("otherwise the claim is clear by the sunflower lemma") can apply only if
$$c\,k^{4} \;>\; (k-1)\,(m!)^{1/m},$$
and consequently only if
$$m \;<\; \frac{e\,c\,k^{4}}{k-1} \;\le\; 2\,e\,c\,k^{3}.$$

**Proof.** The classical Erdős–Rado sunflower lemma states that a family of more than
$k!(k-1)^k$ $k$-element sets contains a $k$-sunflower. The hypothesis of the theorem
under audit is $|\mathcal F| > (ck^4)^m$. For the classical lemma to settle the case we
need $(ck^4)^m \ge k!(k-1)^k$, i.e.
$$c k^{4} \;\ge\; (k-1)\,(k!)^{1/k}$$
for the $k$-uniform case, and in the "sets of size at most $m$" formulation used by the
paper the required condition is $c k^{4} > (k-1)(m!)^{1/m}$ — this is the condition the
paper's own fallback invokes, since $m!$ dominates the uniformisation factor.

For the second assertion, the elementary inequality
$$m! \;\ge\; e\Bigl(\frac{m}{e}\Big)^{m}$$
holds for every $m\ge 1$: indeed $\log(m!) = \sum_{i=1}^{m}\log i \ge \int_1^m \log x\,dx
= m\log m - m + 1$. Hence $(m!)^{1/m} \ge e^{1/m}\,m/e \ge m/e$, so
$c k^{4} > (k-1)(m!)^{1/m} \ge (k-1)m/e$ forces $m < \frac{e c k^{4}}{k-1}$. Finally
$k^{4}/(k-1) = k^{3}\cdot\frac{k}{k-1}\le 2k^{3}$ for $k\ge 2$. $\blacksquare$

---

## Lemma 5 (the case split of arXiv:2212.13609v3 has a gap)

**Lemma 5.** Let $c = \exp(1/\varepsilon)$ with $0<\varepsilon<1$ (so $c>e$), let $k\ge 2$
and $m\ge 1$, and put $b = k^{4}e^{c^{2}}$. The two branches of the case split in
arXiv:2212.13609v3,
$$\text{(I)}\quad m > k^{-1}b = k^{3}e^{c^{2}}, \qquad
\text{(II)}\quad m \le k^{-1}b,$$
do not together cover all $m$:

* branch (II) can only be discharged by the sunflower lemma for $m < 2ec\,k^{3}$
  (Lemma 4);
* branch (I) requires $m > k^{3}e^{c^{2}}$;

and since $e^{c^{2}} > 2ec$ for every $c > e$, the interval
$$\bigl[\,2ec\,k^{3},\; k^{3}e^{c^{2}}\,\bigr)$$
is covered by neither branch.

**Proof.** The first two statements are Lemma 4 and the definition of branch (I). For the
third, it suffices to check $e^{c^{2}-1} > 2c$ for $c>e$, i.e. $c^{2}-1 > \log(2c)$.
Define $\phi(c) = c^{2}-1-\log(2c)$. Then $\phi'(c) = 2c - 1/c > 0$ for $c\ge 1$, and
$\phi(e) = e^{2}-1-\log(2e) \approx 7.389-1-1.693 = 4.696 > 0$. Hence $\phi(c)>0$ for
all $c>e$, i.e. $e^{c^{2}} > 2ec$. $\blacksquare$

---

## Lemma 6 (branches (I) and the counting estimate are mutually contradictory)

**Lemma 6.** With the parameters of arXiv:2212.13609v3 ($c=\exp(1/\varepsilon)>e$,
$h=e^{c}$, $b=k^{4}e^{c^{2}}$, $\beta=\lceil m/c\rceil$), the requirements
$$m > k^{-1}b = k^{3}e^{c^{2}}
\qquad\text{and}\qquad
3mh^{8}k^{4} < b = k^{4}e^{c^{2}}$$
cannot hold simultaneously.

**Proof.** The first gives $m > k^{3}e^{c^{2}}$. The second is equivalent to
$3m e^{8c} < e^{c^{2}}$, i.e. $m < e^{c^{2}-8c}/3$. Combining,
$$k^{3}e^{c^{2}} \;<\; m \;<\; \frac{e^{c^{2}-8c}}{3}
\quad\Longrightarrow\quad
3k^{3} \;<\; e^{-8c} \;<\; 1,$$
contradicting $k\ge 2$. $\blacksquare$

---

## Lemma 7 (the "WLOG $\Gamma(b)$-condition" step is not available)

**Lemma 7.** Let $B>1$, $m\ge 1$ and let $\mathcal F$ be an $m$-uniform family with
$$|\mathcal F| \;\le\; B^{m}.$$
Then **no** subfamily $\mathcal F' \subseteq \mathcal F$ satisfies the
$\Gamma(B)$-condition.

**Proof.** Suppose $\mathcal F'$ satisfies the $\Gamma(B)$-condition. It is nonempty, so
pick $A'\in\mathcal F'$; then $|A'| = m$ and Lemma 1 gives $|\mathcal F'| > B^{m}$. But
$\mathcal F'\subseteq\mathcal F$ gives $|\mathcal F'| \le |\mathcal F| \le B^{m}$, a
contradiction. $\blacksquare$

**Corollary 7.1.** The reduction "assume without loss of generality that $\mathcal F$
satisfies the $\Gamma(b)$-condition" (arXiv:2212.13609v3, Section 2, first sentence of
the proof) cannot be performed for an $m$-uniform family with
$$(ck^{4})^{m} \;<\; |\mathcal F| \;\le\; b^{m},\qquad b = k^{4}e^{c^{2}} > ck^{4},$$
because such families exist for every $m$ and $k$ and are exactly the critical case of
the theorem under audit.

**Proof.** For the existence: take any ground set $X$ large enough that
$\binom{|X|}{m} > (ck^{4})^{m}$, and let $\mathcal F$ be any $(ck^{4})^{m}+1$ of its
$m$-subsets. Since $b^{m} = (k^{4}e^{c^{2}})^{m} > (ck^{4})^{m}$, the family has
$|\mathcal F| \le b^{m}$ and Lemma 7 applies. $\blacksquare$

---

## Lemma 8 (the constant in the Case-2 estimate of Lemma 2.1 is not justified)

**Lemma 8.** In the proof of Lemma 2.1 of arXiv:2212.13609v3, the estimate used in
"Case 2 of $j$" reads
$$\frac{|\sigma^{j}_{-}(\mathcal M)|}{|\sigma[\mathcal P_{g(j)}]|}
=\frac{|(\mathcal N-\mathcal M)\cap\mathcal P_j|\,h(j)}{|\mathcal P_{g(j)}|\,h(j_{\ast})}
\;<\; \gamma ,$$
where $j_{\ast}$ maximises $|\mathcal P_{j_{\ast}}|$ over $j\in[0,\beta]$, $g(j)=j_{\ast}$
in Case 2, and $h(j)=\sum_{i\le j}\binom ji i!$.

From the paper's own preceding estimates one obtains only
$$\frac{|(\mathcal N-\mathcal M)\cap\mathcal P_j|}{|\mathcal P_{g(j)}|}
\;<\; 2\beta\,(\beta+1)\,\gamma + 2\beta\,\gamma^{2},$$
not "$<\gamma$". In particular the constant $3^{\beta}$ in the statement of Lemma 2.1
must be replaced by $O(2^{\beta}\beta^{2})$.

**Proof.** Let $\mathcal N$ be the neighbour pairs, $\mathcal N_{\ast}$ the "good"
neighbour pairs, $\mathcal M = \mathcal N_{\ast}\setminus\bigcup_{\neg\psi(C)}\mathcal N[C]$,
and recall $f(j) \iff |\mathcal P_j| > \gamma|\mathcal F|^{2}$.

(i) *Remark C of the paper* gives
$$\sum_{\neg\psi(C)}|\mathcal N[C]| \;\le\; b_{+}\sum_{\neg\psi(C)}|\mathcal E[C]|
\;=\; b_{+}|\mathcal E^{\ast}| \;<\; \gamma^{2}|\mathcal F|^{2},$$
and since $\mathcal N\setminus\mathcal M\subseteq \bigcup_{\neg\psi(C)}\mathcal N[C]$,
$$|\mathcal N_{\ast}\setminus\mathcal M| \;<\; \gamma^{2}|\mathcal F|^{2}. \tag{i}$$

(ii) By definition of $\mathcal N_{\ast}$, $\mathcal N\setminus\mathcal N_{\ast}
=\bigcup_{\neg f(j)}\mathcal P_j$, and $\neg f(j)$ means $|\mathcal P_j|\le\gamma|\mathcal F|^{2}$,
so
$$|\mathcal N\setminus\mathcal N_{\ast}| \;\le\; (\beta+1)\gamma|\mathcal F|^{2}. \tag{ii}$$

(iii) Hence $|\mathcal N\setminus\mathcal M|\le(\beta+1)\gamma|\mathcal F|^{2}
+\gamma^{2}|\mathcal F|^{2}$.

(iv) In Case 2, $\neg f(j)$, so $\mathcal P_j\subseteq\mathcal N\setminus\mathcal N_{\ast}
\subseteq\mathcal N\setminus\mathcal M$; therefore
$$|(\mathcal N-\mathcal M)\cap\mathcal P_j| \;\ge\; |\mathcal P_j|,$$
while the paper's estimate $|\mathcal P_{j_{\ast}}|>(2\beta)^{-1}|\mathcal F|^{2}$ and
$|\mathcal P_j|\le\gamma|\mathcal F|^{2}$ give only
$$|(\mathcal N-\mathcal M)\cap\mathcal P_j| \;\le\; |\mathcal N\setminus\mathcal M|
\;\le\; \bigl((\beta+1)\gamma+\gamma^{2}\bigr)|\mathcal F|^{2}.$$

(v) Dividing (iv) by the paper's estimate for $|\mathcal P_{g(j)}| = |\mathcal P_{j_\ast}|$:
$$\frac{|(\mathcal N-\mathcal M)\cap\mathcal P_j|}{|\mathcal P_{g(j)}|}
\;\le\; \frac{\bigl((\beta+1)\gamma+\gamma^{2}\bigr)|\mathcal F|^{2}}
{(2\beta)^{-1}|\mathcal F|^{2}}
\;=\; 2\beta(\beta+1)\gamma + 2\beta\gamma^{2}.$$
This is the claimed bound; it exceeds $\gamma$ by a factor of order $\beta^{2}$.

(vi) Propagating (v) through the three cases, the paper obtains
$|\sigma_{-}(\mathcal M)| < 3^{\beta}\gamma|\sigma_{+}(\mathcal N)|$; with (v) the
same computation yields $|\sigma_{-}(\mathcal M)| < C\,2^{\beta}\beta^{2}\gamma
|\sigma_{+}(\mathcal N)|$ for an absolute constant $C$. Since
$3^{\beta}/(2^{\beta}\beta^{2})\to\infty$, the two constants differ by an exponential
factor in $\beta$. $\blacksquare$

**Remark 8.1 (a definitional problem in the same proof).** In "Case 3 of $j$" the paper
defines $\sigma^{j}_{-}(\mathcal N')$ to consist of the triples
$(T,U,\hat S)$ with $(T,U)\in(\mathcal N-\mathcal N')\cap\mathcal P_j$ and
"$S\in\bigcup_{i=0}^{g(j)}\binom{T\cap U_i}{i}$". The objects $U_i$ are never defined,
so $\sigma^{j}_{-}$ is not well defined in Case 3, which is the case on which the
Case-3 estimate of Lemma 2.1 depends. Our machine reconstruction
(`experiments/src/audit_machine.py`) implements the natural reading
$S\subseteq T\cap U$; under that reading Lemma 2.1 is violated on 6 of 36 random
$\Gamma(B)$-families (see `results/verification_report.md`).

---

## Lemma 9 (elementary bound used in Lemma 4)

**Lemma 9.** For every integer $m\ge 1$, $m! \ge e\,(m/e)^{m}$.

**Proof.** $\log(m!) = \sum_{i=1}^{m}\log i \ge \int_{1}^{m}\log x\,dx = m\log m-m+1$.
Exponentiating gives the claim. $\blacksquare$
