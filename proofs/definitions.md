# Definitions and conventions

This file fixes the notation used throughout `proofs/`, `docs/` and `paper/`.

## 1. Families and sub-families

For a set $X$ and a family $\mathcal F \subseteq 2^X$ we write

* $\mathcal F[S] := \{A \in \mathcal F : S \subseteq A\}$  (the *link* of $\mathcal F$ at $S$);
* $|\mathcal F| =: N$ for the size of $\mathcal F$;
* $\mathcal F$ is *$m$-uniform* if every $A \in \mathcal F$ has $|A| = m$;
* $\mathcal F$ has *sets of size at most $m$* if $|A| \le m$ for all $A \in \mathcal F$.

For a family $\mathcal F$ and a set $S$ we write $\mathcal F[S]$ also when $S$ is
not a member of $\mathcal F$; for $S=\varnothing$ we have $\mathcal F[\varnothing]=\mathcal F$.

## 2. Sunflowers

**Definition 2.1 (sunflower, $\Delta$-system).**
A family of $k$ distinct sets $A_1,\dots,A_k$ is a *$k$-sunflower* if all pairwise
intersections coincide:
$$A_i \cap A_j = C \quad\text{for all } i \neq j .$$
The common set $C$ is the **core**; the sets $A_i \setminus C$ are the **petals**.
A $k$-sunflower with $C=\varnothing$ is a family of $k$ pairwise disjoint sets.

A family is **$k$-sunflower-free** if it contains no $k$-sunflower.

## 3. The Erdős–Rado sunflower conjecture

**Definition 3.1.**
Let $\operatorname{Sun}(w,k)$ be the least integer $N$ such that every family of
$N$ distinct $k$-element sets contains a $w$-sunflower.

**Conjecture 3.2 (Erdős–Rado sunflower conjecture, 1960).**
For every $w \ge 3$ there is a constant $C_w > 0$ such that
$$\operatorname{Sun}(w,k) \le C_w^{\,k} \qquad\text{for all } k \ge 2 .$$

Equivalently: for every $w \ge 3$ there is $C_w>0$ such that every family of sets of
cardinality at most $m$ with more than $C_w^{\,m}$ members contains a $w$-sunflower.
(Fukuyama, arXiv:2212.13609v3, Theorem 1.1, is stated in the second form with
$C_w = c w^4$; note that this is *not* the sunflower conjecture unless the base
$c w^4$ is independent of $m$, which it is — the base depends only on $w$.)

The classical Erdős–Rado lemma gives $\operatorname{Sun}(w,k) \le k!(w-1)^k+1$ and
Erdős–Rado's own example gives $\operatorname{Sun}(w,k) > (w-1)^k$.

## 4. Spread conditions

**Definition 4.1 ($\kappa$-spread).**
A family $\mathcal F$ (with $N=|\mathcal F|>0$) is **$\kappa$-spread** if every
element of the ground set that occurs in $\mathcal F$ belongs to at most $N/\kappa$
members of $\mathcal F$.

**Definition 4.2 ($\Gamma(B)$-condition).**
A family $\mathcal F$ (with $N=|\mathcal F|>0$) satisfies the **$\Gamma(B)$-condition**
if for every nonempty $S$ that is contained in some member of $\mathcal F$,
$$|\mathcal F[S]| \;<\; B^{-|S|}\, N .$$

**Remark 4.3.**
(i) The $\Gamma(B)$-condition implies the $B$-spread condition, since
$|\mathcal F[\{x\}]| < B^{-1}N$.
(ii) The $\Gamma(B)$-condition is *stronger* than $B$-spread: it constrains the
number of sets containing any *set* $S$, not only the number containing a single
element.
(iii) The name follows Fukuyama (arXiv:2212.13609v3), who uses exactly this
definition; the same condition appears in Rao, *The story of sunflowers*,
J. London Math. Soc. 113 (2026), Lemma 2 (proof of the robust sunflower lemma),
where it is the "otherwise" case of the induction on the uniformity.

## 5. Conventions used in the audit

* All logarithms are natural unless stated otherwise.
* $m!, (m!)^{1/m}$ denote the factorial and its $m$-th root.
* $e$ is the base of natural logarithms.
* Statements attributed to a specific numbered equation of a cited paper refer to
that paper's numbering.

## 6. What "proved", "established" and "conjectured" mean here

* *Proved theorem* — a complete argument is given in `proofs/`.
* *Established fact* — attributed to a verifiable published source (given with full
bibliographic data in `paper/references.bib`).
* *Computational evidence* — output of `experiments/src/audit_machine.py`; each such
statement is finite and is flagged as such.
* *Conjectured* — used only for statements that are not proved here.
