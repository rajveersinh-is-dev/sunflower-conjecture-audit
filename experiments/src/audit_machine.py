"""
Machine-verified evidence for the audit of
    J. Fukuyama, "The Sunflower Conjecture Proven", arXiv:2212.13609v3 (22 Jun 2026).

Every experiment here is FINITE and checks a *finite* statement (a parameter
inequality, an exhaustive small-instance search, or an intermediate inequality of
the paper's machinery on random small families).  None of them is offered as
evidence for an infinite statement; the infinite statements are proved
symbolically in proofs/ and in paper/main.tex.

Run:  python experiments/src/audit_machine.py
"""

from __future__ import annotations

import itertools
import math
import random
from dataclasses import dataclass
from typing import Dict, FrozenSet, Iterable, List, Sequence, Set, Tuple

Set_ = FrozenSet[int]

# ==================================================================================
# Basic combinatorics
# ==================================================================================


def subsets(s: Set_) -> List[Set_]:
    elems = sorted(s)
    out: List[Set_] = []
    for r in range(len(elems) + 1):
        for comb in itertools.combinations(elems, r):
            out.append(frozenset(comb))
    return out


def sequences_of(s: Set_) -> List[Tuple[Set_, ...]]:
    """'Sequences of a set' (Fukuyama): S_0 = {}, S_i in C(S, i); there are |S|! of them."""
    out: List[Tuple[Set_, ...]] = []
    for perm in itertools.permutations(sorted(s)):
        out.append(tuple(frozenset(perm[:i]) for i in range(len(perm) + 1)))
    return out


def h(j: int) -> int:
    """h(j) = sum_{i<=j} C(j,i) i!."""
    return sum(math.comb(j, i) * math.factorial(i) for i in range(j + 1))


def is_sunflower(members: Sequence[Set_], k: int) -> bool:
    if len(members) != k:
        return False
    cores = [a & b for a, b in itertools.combinations(members, 2)]
    return all(c == cores[0] for c in cores)


def subsets_of_family(fam: Sequence[Set_]) -> List[Set_]:
    seen: Set[Set_] = set()
    for a in fam:
        for s in subsets(a):
            seen.add(s)
    return sorted(seen, key=lambda s: (len(s), sorted(s)))


# ==================================================================================
# Gamma(b)-families
# ==================================================================================


def gamma_condition(fam: Sequence[Set_], b: float) -> bool:
    """|F[S]| < b^{-|S|} |F| for every nonempty S."""
    n = len(fam)
    if n == 0:
        return True
    counts: Dict[Set_, int] = {}
    for a in fam:
        for s in subsets(a):
            if s:
                counts[s] = counts.get(s, 0) + 1
    return all(cnt < (b ** (-len(s))) * n for s, cnt in counts.items())


def max_gamma_parameter(fam: Sequence[Set_]) -> float:
    """Largest b with the Gamma(b)-condition (supremum)."""
    n = len(fam)
    if n == 0:
        return math.inf
    counts: Dict[Set_, int] = {}
    for a in fam:
        for s in subsets(a):
            if s:
                counts[s] = counts.get(s, 0) + 1
    return min(((n / cnt) ** (1.0 / len(s))) for s, cnt in counts.items())


# ==================================================================================
# E1 -- the classical Erdos-Rado spread lemma, re-derived and exhaustively checked
# ==================================================================================


def spread_lemma_exhaustive(k_max: int = 3, m_max: int = 3, n_max: int = 6) -> Dict:
    """Check: if every element of the ground set lies in at most |F|/kappa members of F
    (kappa-spread) and kappa > (k-1) m, then F contains a k-sunflower.

    Exhaustive over all subfamilies of C([n], m) for small n, random sampling above.
    """
    checked = 0
    max_kappa_ratio = 0.0
    for n in range(1, n_max + 1):
        universe = list(range(n))
        all_sets = [frozenset(c) for c in itertools.combinations(universe, m_max)]
        if len(all_sets) <= 12:
            def iterator():
                for mask in range(0, 1 << len(all_sets)):
                    yield [all_sets[i] for i in range(len(all_sets)) if mask >> i & 1]
        else:
            rng = random.Random(12345 + n)

            def iterator():
                for _ in range(4000):
                    yield [all_sets[i] for i in range(len(all_sets)) if rng.random() < 0.5]
        for fam in iterator():
            fam = list(fam)
            if not fam:
                continue
            checked += 1
            cnt: Dict[int, int] = {}
            for a in fam:
                for x in a:
                    cnt[x] = cnt.get(x, 0) + 1
            if not cnt:
                continue
            kappa = len(fam) / max(cnt.values())
            if kappa <= (k_max - 1) * m_max:
                continue
            has = any(is_sunflower(list(c), k_max) for c in itertools.combinations(fam, k_max))
            if not has:
                return {"ok": False, "counterexample": fam, "kappa": kappa}
    return {"ok": True, "families_checked": checked}


# ==================================================================================
# E2 -- coverage analysis of the paper's case split
# ==================================================================================
#
# The paper (v3, Section 2) fixes
#       c = exp(1/eps) with 0 < eps < 1      (so c > e)
#       h = exp(c),   b_+ = (h k)^2,   beta = ceil(m/c),   gamma = (h b_+)^{-beta-3}
#       b = k^4 exp(c^2)
# and then makes the case split
#       (I)  m > k^{-1} b = k^3 exp(c^2)          ... "otherwise the claim is clear
#                                                   by the sunflower lemma"
#       (II) Step 1B uses   C(m,j) b^{-j} |F|^2  <  (b/(3m))^{-j} |F|^2
#                                     <  (h^8 k^4)^{-j} |F|^2 ,
#            whose last step requires      3 m h^8 k^4 < b.
#
# Everything below is evaluated in logarithms to avoid overflow (c can be astronomically
# large because c = exp(1/eps) with eps -> 0).


def branch_I(c: float, k: int, m: int) -> bool:
    """m > k^{-1} b = k^3 exp(c^2)."""
    return math.log(m) > 3 * math.log(k) + c * c


def branch_II(c: float, k: int, m: int) -> bool:
    """3 m h^8 k^4 < b = k^4 exp(c^2)  <=>  log(3m) + 8c < c^2."""
    return math.log(3 * m) + 8 * c < c * c


def fallback_valid(c: float, k: int, m: int) -> bool:
    """The sunflower-lemma fallback: (c k^4)^m must beat the Erdos-Rado bound
    (k-1)^m m!, i.e.  c k^4 > (k-1) (m!)^{1/m}."""
    if k <= 1:
        return True
    lhs = math.log(c) + 4 * math.log(k)
    rhs = math.log(k - 1) + math.lgamma(m + 1) / m
    return lhs > rhs


def paper_conditions(c: float, k: int, m: int) -> Dict[str, bool]:
    """The four conditions the audited paper places on its parameters.

    All comparisons are in logarithmic form, because the admissible range of c
    (c = exp(1/eps), 0 < eps < 1) contains values for which exp(c) overflows.
    """
    cond_i = math.log(m) > 3 * math.log(k) + c * c                 # m > k^3 e^{c^2}
    cond_ii = math.log(3 * m) + 8 * c < c * c                      # 3 m e^{8c} < e^{c^2}
    cond_iii = math.log(m) > 3 * c + 2 * math.log(k)              # m > e^{3c} k^2
    m_fact_root_log = math.lgamma(m + 1) / m if m >= 1 else 0.0
    cond_iv = (math.log(c) + 4 * math.log(k) > math.log(k - 1) + m_fact_root_log) if k > 1 else True
    return {
        "cond_i_m>k^-1 b": cond_i,
        "cond_ii_3mh^8k^4<b": cond_ii,
        "cond_iii_m>h b_+": cond_iii,
        "cond_iv_sunflower_lemma_fallback": cond_iv,
    }


def parameter_scan() -> Dict:
    """Scan the audited paper's four parameter conditions and report feasibility.

    (i)    m > k^{-1} b = k^3 exp(c^2)                [the case split]
    (ii)   3 m h^8 k^4 < b = k^4 exp(c^2)             [the Step 1 chain]
    (iii)  m > h b_+ = e^{3c} k^2                      [h^beta > (h b_+)^7]
    (iv)   c k^4 > (k-1) (m!)^{1/m}                   [the sunflower-lemma fallback]
    """
    keys = ["cond_i_m>k^-1 b", "cond_ii_3mh^8k^4<b",
            "cond_iii_m>h b_+", "cond_iv_sunflower_lemma_fallback"]
    rows = []
    for k in (2, 3, 4, 5, 10):
        for m in (2, 3, 5, 10, 20, 50, 100, 200, 500, 1000, 10 ** 4, 10 ** 6):
            for eps in (0.01, 0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 0.9):
                c = math.exp(1.0 / eps)
                cond = paper_conditions(c, k, m)
                rows.append({"k": k, "m": m, "eps": eps, "c": c, **cond,
                             "all": all(cond.values())})
    return {"rows": rows,
            "feasible_rows": [r for r in rows if r["all"]],
            "n_rows": len(rows),
            "counts": {key: sum(1 for r in rows if r[key]) for key in keys}}


def coverage_scan(eps_values=(0.01, 0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 0.9),
                   k_values=(2, 3, 4, 5, 10),
                   m_values=(2, 3, 5, 10, 20, 50, 100, 200, 500, 1000, 10 ** 4, 10 ** 6)) -> Dict:
    """For every admissible parameter triple, record which of the paper's branches apply."""
    rows = []
    for k in k_values:
        for m in m_values:
            for eps in eps_values:
                c = math.exp(1.0 / eps)
                I = branch_I(c, k, m)
                II = branch_II(c, k, m)
                FB = fallback_valid(c, k, m)
                rows.append({
                    "k": k, "m": m, "eps": eps, "c": c,
                    "I": I, "II": II, "fallback": FB,
                    "covered": (I and II) or FB,
                    "I_and_II": I and II,
                })
    gap = [r for r in rows if not r["covered"]]
    both = [r for r in rows if r["I_and_II"]]
    return {"rows": rows, "gap_rows": gap, "rows_with_I_and_II": both, "n_rows": len(rows)}


# ==================================================================================
# E3 -- the extraction obstruction, brute force on tiny instances
# ==================================================================================


def extraction_obstruction_exhaustive(m: int = 2, n: int = 5) -> Dict:
    """Exhaustively check the claim used in the audit:

        If F is a family of m-element sets with |F| <= b^m, then no subfamily
        F' of F satisfies the Gamma(b)-condition.

    Reason (proved symbolically in proofs/audit.md): Gamma(b) forces |F'| > b^m,
    while |F'| <= |F| <= b^m.
    """
    universe = list(range(n))
    all_sets = [frozenset(c) for c in itertools.combinations(universe, m)]
    checked = 0
    for b in (1.5, 2.0, 2.5, 3.0):
        b_m = b ** m
        if b_m > 2 ** len(all_sets):
            continue
        for mask in range(0, 1 << len(all_sets)):
            fam = [all_sets[i] for i in range(len(all_sets)) if mask >> i & 1]
            if not fam or len(fam) > b_m:
                continue
            checked += 1
            for sub_mask in range(0, 1 << len(fam)):
                sub = [fam[i] for i in range(len(fam)) if sub_mask >> i & 1]
                if not sub:
                    continue
                if gamma_condition(sub, b):
                    return {"ok": False, "counterexample": sub, "b": b, "F": fam}
    return {"ok": True, "families_checked": checked}


# ==================================================================================
# E4 -- the paper's machinery, re-implemented, tested on random Gamma(b)-families
# ==================================================================================


@dataclass
class Params:
    k: int
    m: int
    c: float
    h: float
    b: float
    b_plus: float
    beta: int
    gamma: float

    @staticmethod
    def paper(k: int, m: int, c: float) -> "Params":
        h = math.exp(c)
        b_plus = (h * k) ** 2
        beta = math.ceil(m / c)
        gamma = (h * b_plus) ** (-beta - 3)
        b = k ** 4 * math.exp(c ** 2)
        return Params(k, m, c, h, b, b_plus, beta, gamma)


class Machinery:
    """Re-implementation of the four steps of arXiv:2212.13609v3."""

    def __init__(self, fam: Sequence[Set_], p: Params):
        self.F = list(fam)
        self.p = p
        self.Nfam = len(self.F)
        self._pairs = [(a, b) for a in self.F for b in self.F]
        self._Pj: Dict[int, List[Tuple[Set_, Set_]]] = {}
        for j in range(0, max((len(a & b) for a, b in self._pairs), default=0) + 1):
            self._Pj[j] = [(a, b) for a, b in self._pairs if len(a & b) == j]
        self._N = [pr for pr in self._pairs if len(pr[0] & pr[1]) <= p.beta]
        self._E = [pr for pr in self._pairs if len(pr[0] & pr[1]) > p.beta]
        self._nstar: Set[Tuple[Set_, Set_]] = set()
        bad: Set[Tuple[Set_, Set_]] = set()
        for j in range(0, p.beta + 1):
            if not self.f(j):
                bad.update(self._Pj.get(j, []))
        self._nstar = set(self._N) - bad

    def P_j(self, j: int) -> List[Tuple[Set_, Set_]]:
        return self._Pj.get(j, [])

    def f(self, j: int) -> bool:
        return len(self.P_j(j)) > self.p.gamma * self.Nfam ** 2

    def psi(self, c: Set_) -> bool:
        NC = [pr for pr in self._N if c <= pr[0] and c <= pr[1]]
        EC = [pr for pr in self._E if c <= pr[0] and c <= pr[1]]
        return len(EC) < (self.p.b_plus ** -1) * len(NC)

    def sigma(self, pairs: Iterable[Tuple[Set_, Set_]]) -> List[Tuple[Set_, Set_, Tuple[Set_, ...]]]:
        out = []
        for a, b in pairs:
            for s in subsets(a & b):
                for seq in sequences_of(s):
                    out.append((a, b, seq))
        return out

    def M_pairs(self) -> List[Tuple[Set_, Set_]]:
        bad: Set[Tuple[Set_, Set_]] = set()
        for c in subsets_of_family(self.F):
            if not self.psi(c):
                for pr in self._N:
                    if c <= pr[0] and c <= pr[1]:
                        bad.add(pr)
        return [pr for pr in self._nstar if pr not in bad]

    def sigma_minus(self, pairs: Iterable[Tuple[Set_, Set_]]) -> List[Tuple[Set_, Set_, Tuple[Set_, ...]]]:
        """sigma_-(N') of Step 2 of the paper.

        Paper (v3) text:
          "Denote by sigma^j_-(N') the family sigma[(N - N') cap P_j] if j is in Case 1
           or Case 2, and the family
             {(T,U,S^) : (T,U) in (N - N') cap P_j, S in union_{i=0}^{g(j)} C(T cap U_i)}
           in Case 3."

        NOTE: the Case-3 expression "union_{i=0}^{g(j)} C(T cap U_i)" refers to objects
        U_i that are never defined in the paper.  We implement the most natural reading,
        in which the allowed subsets are those of T cap U.  This ambiguity is itself
        recorded as an audit finding (the quantity is not well defined in the source).
        """
        pairs = list(pairs)
        in_arg = set(pairs)
        p = self.p
        jstar = max(range(0, p.beta + 1), key=lambda j: len(self.P_j(j)))
        g: Dict[int, int] = {}
        for j in range(0, p.beta + 1):
            if self.f(j):
                g[j] = j
            elif j <= jstar:
                g[j] = jstar
            else:
                prev = [jj for jj in range(0, j) if self.f(jj)]
                g[j] = max(prev) if prev else 0
        out = []
        for j in range(0, p.beta + 1):
            # (N - N') cap P_j  -- the paper's literal definition for Cases 1 and 2
            sel = [pr for pr in self._N if pr not in in_arg and len(pr[0] & pr[1]) == j]
            for a, b in sel:
                if g[j] == j:  # Case 1 or 2
                    out.extend(self.sigma([(a, b)]))
                else:  # Case 3: S subset union_{i<=g(j)} C(T cap U_i)  (natural reading)
                    allowed: Set_ = a & b
                    for s in subsets(allowed):
                        for seq in sequences_of(s):
                            out.append((a, b, seq))
        return out

    def lemma22(self, C: Set_) -> Tuple[bool, bool, float, float]:
        p = self.p
        nstar_c = [pr for pr in self._nstar if C <= pr[0] and C <= pr[1]]
        total = 0
        for D in subsets_of_family(self.F):
            if C < D:
                total += len([pr for pr in self._nstar if D <= pr[0] and D <= pr[1]])
        i_ratio = total / max(1, len(nstar_c))
        nc = [pr for pr in self._N if C <= pr[0] and C <= pr[1]]
        mc = [pr for pr in self.M_pairs() if C <= pr[0] and C <= pr[1]]
        ii_ratio = (len(nc) - len(mc)) / max(1, len(nstar_c))
        return i_ratio < 2 * p.b_plus ** -1, ii_ratio < 2 * p.b_plus ** -1, i_ratio, ii_ratio

    # ---- Step 3: select the core C ---------------------------------------------
    def step3_core(self) -> Tuple[Set_ | None, Dict]:
        """Find a maximal sequence C^ with

               |sigma_-(M)[C^]|  <  b_+^{-beta+|C|-1} |sigma_+(N)[C^]|      (2.4)

        as in Step 3 of the paper, and report the auxiliary quantities.
        """
        p = self.p
        M = self.M_pairs()
        sm = self.sigma_minus(M)
        sp = self.sigma([pr for pr in self._N if pr in self._nstar])

        def sigma_filtered(fam, seq_hat):
            return [t for t in fam if seq_hat <= t[2]]

        cands: List[Tuple[Set_, Tuple[Set_, ...]]] = []
        for C in subsets_of_family(self.F):
            if len(C) > p.beta:
                continue
            for seq in sequences_of(C):
                lhs = len(sigma_filtered(sm, seq))
                rhs = (p.b_plus ** (-p.beta + len(C) - 1)) * len(sigma_filtered(sp, seq))
                if lhs < rhs:
                    cands.append((C, seq))
        if not cands:
            return None, {"candidates": 0}
        # maximality with respect to the subsequence order on sequences
        def seq_le(a: Tuple[Set_, ...], b: Tuple[Set_, ...]) -> bool:
            return len(a) <= len(b) and all(a[i] <= b[i] for i in range(len(a)))

        maximal = [c for c in cands if not any(c[0] != d[0] and seq_le(c[1], d[1]) for d in cands)]
        C, seq = max(maximal, key=lambda c: len(c[0]))
        return C, {"candidates": len(cands), "maximal": len(maximal)}

    def step4_good_sets(self, C: Set_) -> Tuple[int, int]:
        """Count the sets T in F[C] with many partners U in F[C] with T cap U = C.

        Returns (number of good sets, |F[C]|).
        """
        FC = [u for u in self.F if C <= u]
        good = 0
        for T in FC:
            partners = sum(1 for U in FC if T & U == C)
            if partners > (1 - (self.p.c * self.p.k) ** -1) * len(FC):
                good += 1
        return good, len(FC)


def random_gamma_family(rng: random.Random, n: int, m: int, b: float, tries: int = 5000) -> List[Set_]:
    universe = list(range(n))
    all_sets = [frozenset(c) for c in itertools.combinations(universe, m)]
    for _ in range(tries):
        fam = [s for s in all_sets if rng.random() < 0.5]
        if len(fam) >= 2 and gamma_condition(fam, b):
            return fam
    return []


def machinery_claims_scan(seed: int = 11, trials: int = 60) -> Dict:
    """Two-part test of the paper's machinery.

    E4a  Unsatisfiability at the paper's own scale.  Step 1B of the paper forces
         b > 3 m h^8 k^4.  But the Gamma(b)-condition forces |F| > b^m (apply it to
         S = A, A in F).  Hence for the required b no family of sets of size m that
         fits in a ground set of any feasible size can satisfy the Gamma(b)-condition.

    E4b  Testing the intermediate claims in the *closest feasible* regime, i.e. with a
         Gamma-parameter b small enough for the condition to be satisfiable, but with
         all of the paper's other relations (b_+ = (h k)^2, beta = ceil(m/c),
         gamma = (h b_+)^{-beta-3}) kept intact.
    """
    rng = random.Random(seed)
    fails = {"Lemma 2.1": 0, "Lemma 2.2(i)": 0, "Lemma 2.2(ii)": 0,
             "Step 3: no admissible core": 0, "Proposition 2.3": 0}
    checked = 0
    examples: List[Dict] = []
    unsatisfiable = 0
    for _ in range(trials):
        n = rng.randint(4, 6)
        m = rng.randint(1, 3)
        k = rng.randint(2, 4)
        c = rng.choice([0.5, 1.0, 1.5])
        h = math.exp(c)
        # E4a: the b that Step 1B requires
        b_paper = 3 * m * h ** 8 * k ** 4 * 1.0000001
        max_family_size = math.comb(n, m)
        if b_paper ** m > max_family_size:
            unsatisfiable += 1
        # E4b: closest feasible Gamma-parameter
        b_feas = rng.choice([1.5, 2.0, 2.5])
        fam = random_gamma_family(rng, n, m, b_feas)
        if not fam:
            continue
        checked += 1
        p = Params.paper(k, m, c)
        p = Params(k, m, c, h, b_feas, (h * k) ** 2, math.ceil(m / c),
                   (h * (h * k) ** 2) ** (-p.beta - 3))
        mach = Machinery(fam, p)
        M = mach.M_pairs()
        sm = mach.sigma_minus(M)
        sp = mach.sigma([pr for pr in mach._N if pr in mach._nstar])
        lhs, rhs = len(sm), (3 ** p.beta) * p.gamma * len(sp)
        if not lhs < rhs:
            fails["Lemma 2.1"] += 1
            examples.append({"claim": "Lemma 2.1", "lhs": lhs, "rhs": rhs, "n": len(fam)})
        # Step 3 selects the core C; Lemma 2.2 is asserted for THAT core only.
        C, info = mach.step3_core()
        if C is None:
            fails["Step 3: no admissible core"] += 1
            continue
        i_ok, ii_ok, i_r, ii_r = mach.lemma22(C)
        if not i_ok:
            fails["Lemma 2.2(i)"] += 1
            examples.append({"claim": "Lemma 2.2(i)", "ratio": i_r, "n": len(fam), "C": sorted(C)})
        if not ii_ok:
            fails["Lemma 2.2(ii)"] += 1
            examples.append({"claim": "Lemma 2.2(ii)", "ratio": ii_r, "n": len(fam), "C": sorted(C)})
        # Step 4 / Proposition 2.3: the count of "good" sets T in F[C]
        good, size_fc = mach.step4_good_sets(C)
        if not good > (1 - (p.c * p.k) ** -1) * size_fc:
            fails["Proposition 2.3"] += 1
            examples.append({"claim": "Proposition 2.3", "good": good, "F[C]": size_fc, "n": len(fam)})
    return {"families_checked": checked, "failures": fails, "examples": examples[:6],
            "unsatisfiable_at_paper_scale": unsatisfiable, "trials": trials}


# ==================================================================================
# main
# ==================================================================================


def lemma21_step23_scan(seed: int = 3, trials: int = 200) -> Dict:
    """E5 -- targeted check of the paper's own displayed inequality (2.3).

    In the proof of Lemma 2.1 the paper claims, for every j in [0,beta],

        |(N - M) cap P_j| / |P_{g(j)}|  <  gamma                       (2.3)

    and infers Case 1 and Case 2 from it.  We test (2.3) directly, on random
    Gamma(b)-families, in the closest feasible parameter regime.
    """
    rng = random.Random(seed)
    checked = 0
    violations: List[Dict] = []
    case2_violations = 0
    case1_violations = 0
    for _ in range(trials):
        n = rng.randint(4, 6)
        m = rng.randint(1, 3)
        k = rng.randint(2, 4)
        c = rng.choice([0.5, 1.0, 1.5])
        h = math.exp(c)
        b = rng.choice([1.5, 2.0, 2.5])
        fam = random_gamma_family(rng, n, m, b)
        if not fam:
            continue
        p = Params.paper(k, m, c)
        p = Params(k, m, c, h, b, (h * k) ** 2, math.ceil(m / c),
                   (h * (h * k) ** 2) ** (-p.beta - 3))
        mach = Machinery(fam, p)
        M = set(mach.M_pairs())
        jstar = max(range(0, p.beta + 1), key=lambda j: len(mach.P_j(j)))
        for j in range(0, p.beta + 1):
            g = j if mach.f(j) else (jstar if j <= jstar else
                                     max([jj for jj in range(0, j) if mach.f(jj)], default=0))
            denom = len(mach.P_j(g))
            if denom == 0:
                continue
            num = len([pr for pr in mach._N if pr not in M and len(pr[0] & pr[1]) == j])
            checked += 1
            if num / denom >= p.gamma:
                if mach.f(j):
                    case1_violations += 1
                else:
                    case2_violations += 1
                if len(violations) < 8:
                    violations.append({"j": j, "g": g, "ratio": num / denom,
                                       "gamma": p.gamma, "case": 1 if mach.f(j) else 2,
                                       "n": len(fam), "m": m, "k": k})
    return {"inequalities_checked": checked,
            "violations": case1_violations + case2_violations,
            "case1_violations": case1_violations, "case2_violations": case2_violations,
            "examples": violations[:6]}


def shift_ij(fam: Sequence[Set_], i: int, j: int) -> List[Set_]:
    """The Frankl (i,j)-compression C_ij of a family, as defined in
    T. K. Mishra, 'Erdos Rado Sunflower Theorem for Shifted Families',
    arXiv:2606.02667v2, Definition 2."""
    s = set(fam)
    out: List[Set_] = []
    for F in fam:
        if i not in F and j in F and (F - {j}) | {i} not in s:
            out.append((F - {j}) | {i})
        else:
            out.append(F)
    return out


def sunflower_free(fam: Sequence[Set_], s: int) -> bool:
    """True iff no s members of fam form an s-sunflower."""
    for combo in itertools.combinations(fam, s):
        if is_sunflower(list(combo), s):
            return False
    return True


def shift_creates_sunflower_scan(n: int = 5, k: int = 3, s: int = 3) -> Dict:
    """E6 -- does a Frankl shift preserve sunflower-freeness?

    Mishra (arXiv:2606.02667v2) proves the sunflower conjecture for *shifted*
    families.  If shifting preserved s-sunflower-freeness, the shifted case would
    imply the general conjecture.  We search exhaustively for counterexamples:
    families F which are s-sunflower-free but whose (i,j)-compression contains an
    s-sunflower.
    """
    universe = list(range(n))
    all_sets = [frozenset(c) for c in itertools.combinations(universe, k)]
    counterexamples: List[Dict] = []
    checked = 0
    for mask in range(0, 1 << len(all_sets)):
        fam = [all_sets[i] for i in range(len(all_sets)) if mask >> i & 1]
        if len(fam) < s:
            continue
        checked += 1
        if not sunflower_free(fam, s):
            continue
        for i in range(0, n):
            for j in range(i + 1, n):
                shifted = shift_ij(fam, i, j)
                if not sunflower_free(shifted, s):
                    counterexamples.append({
                        "F": sorted(tuple(sorted(x)) for x in fam),
                        "shift": (i, j),
                        "shifted": sorted(tuple(sorted(x)) for x in shifted),
                    })
                    break
            else:
                continue
            break
    return {"families_checked": checked, "counterexamples": counterexamples[:5],
            "n_counterexamples": len(counterexamples)}


def main() -> None:
    print("=" * 78)
    print("E1  classical Erdos-Rado spread lemma (exhaustive on small cases)")
    print("=" * 78)
    print(" ", spread_lemma_exhaustive())

    print()
    print("=" * 78)
    print("E2  coverage analysis of the paper's case split")
    print("=" * 78)
    cov = coverage_scan()
    ps = parameter_scan()
    print(f"  parameter triples scanned                  : {cov['n_rows']}")
    print(f"  triples where ALL FOUR of the paper's conditions hold: {len(ps['feasible_rows'])}")
    print(f"  triples where branch I holds               : {sum(1 for r in cov['rows'] if r['I'])}")
    print(f"  triples where branch II holds              : {sum(1 for r in cov['rows'] if r['II'])}")
    print(f"  triples where the sunflower-lemma fallback holds: "
          f"{sum(1 for r in cov['rows'] if r['fallback'])}")
    print(f"  triples where I and II hold simultaneously : {len(cov['rows_with_I_and_II'])}")
    print(f"  triples NOT covered by any branch          : {len(cov['gap_rows'])}")
    if cov["gap_rows"]:
        r = cov["gap_rows"][0]
        print(f"    example gap: k={r['k']}, m={r['m']}, eps={r['eps']}, c={r['c']:.3e} "
              f"(I={r['I']}, II={r['II']}, fallback={r['fallback']})")

    print()
    print("=" * 78)
    print("E3  extraction obstruction (exhaustive on tiny instances)")
    print("=" * 78)
    print(" ", extraction_obstruction_exhaustive())

    print()
    print("=" * 78)
    print("E4  the paper's intermediate claims on random Gamma(b)-families")
    print("=" * 78)
    res = machinery_claims_scan()
    print(f"  families tested : {res['families_checked']}")
    for k, v in res["failures"].items():
        print(f"  {k:32s} violated in {v} families")
    for e in res["examples"]:
        print("   e.g.", e)

    print()
    print("=" * 78)
    print("E5  targeted check of the paper's displayed inequality (2.3)")
    print("=" * 78)
    e5 = lemma21_step23_scan()
    print(f"  inequalities (2.3) checked : {e5['inequalities_checked']}")
    print(f"  violations of (2.3)        : {e5['violations']}")
    print(f"    of which Case 1 (f(j) true) : {e5['case1_violations']}")
    print(f"    of which Case 2 (f(j) false): {e5['case2_violations']}")
    for e in e5["examples"]:
        print("   e.g.", e)

    print()
    print("=" * 78)
    print("E6  does a Frankl shift preserve s-sunflower-freeness?")
    print("=" * 78)
    e6 = shift_creates_sunflower_scan()
    print(f"  families checked : {e6['families_checked']}")
    print(f"  counterexamples  : {e6['n_counterexamples']}")
    for c in e6["counterexamples"][:3]:
        print("   e.g.", c)


if __name__ == "__main__":
    main()
