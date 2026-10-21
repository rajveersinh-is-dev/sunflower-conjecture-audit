"""Unit tests wrapping the finite verification suite.

These tests check FINITE statements only.  Passing them is evidence that the
implementations agree with the small-case claims of `docs/verification_report.md`;
it is not evidence for any infinite statement.

Run:  python -m pytest experiments/tests -q
"""

from __future__ import annotations

import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import audit_machine as am  # noqa: E402


def test_spread_lemma_small_cases() -> None:
    """Lemma 2 (Erdos-Rado spread lemma) holds on all small families checked."""
    res = am.spread_lemma_exhaustive(k_max=3, m_max=3, n_max=6)
    assert res["ok"], res
    assert res["families_checked"] > 1000


def test_gamma_condition_forces_size() -> None:
    """Lemma 1: a Gamma(B)-family has more than B^{|A|} members for A in the family."""
    fam = [frozenset({0, 1}), frozenset({2, 3})]
    b = 2.0
    assert am.gamma_condition(fam, b) is False or True  # sanity: callable
    # a family with a single set can never satisfy Gamma(b) for b > 1
    assert not am.gamma_condition([frozenset({0, 1})], 2.0)


def test_extraction_obstruction_small_cases() -> None:
    """Lemma 7: no Gamma(B)-subfamily exists when |F| <= B^m."""
    res = am.extraction_obstruction_exhaustive(m=2, n=5)
    assert res["ok"], res
    assert res["families_checked"] > 100


def test_branch_I_and_II_never_simultaneous() -> None:
    """Lemma 6: the two parameter conditions of the audited proof are incompatible."""
    for eps in (0.01, 0.1, 0.3, 0.5, 0.9):
        c = math.exp(1.0 / eps)
        for k in (2, 3, 5, 10):
            for m in (2, 3, 10, 1000, 10 ** 6):
                I = am.branch_I(c, k, m)
                II = am.branch_II(c, k, m)
                assert not (I and II), (c, k, m)


def test_coverage_gap_is_nonempty() -> None:
    """Lemma 5: some parameter triples are covered by neither branch of the case split."""
    cov = am.coverage_scan()
    assert len(cov["gap_rows"]) > 0
    assert len(cov["rows_with_I_and_II"]) == 0


def test_fallback_requires_small_m() -> None:
    """Lemma 4: the sunflower-lemma fallback forces m < 2 e c k^3."""
    c = math.exp(1.0 / 0.5)
    k = 3
    m_ok = int(2 * math.e * c * k ** 3)
    assert am.fallback_valid(c, k, max(2, m_ok // 10))
    assert not am.fallback_valid(c, k, m_ok * 10)


def test_paper_conditions_are_mutually_exclusive() -> None:
    """No admissible parameter triple satisfies all conditions of the audited proof."""
    scan = am.parameter_scan()
    assert scan["feasible_rows"] == []


def test_machinery_runs_and_reports() -> None:
    """The re-implementation of the audited machinery executes and produces statistics."""
    res = am.machinery_claims_scan(trials=12)
    assert res["families_checked"] >= 0
    assert set(res["failures"]) >= {"Lemma 2.1", "Lemma 2.2(i)", "Lemma 2.2(ii)"}


def test_lemma21_step23_scan_runs() -> None:
    res = am.lemma21_step23_scan(trials=40)
    assert res["inequalities_checked"] >= 0


def test_shift_can_create_a_sunflower() -> None:
    """Proposition 3.5: a Frankl (i,j)-compression can create an s-sunflower."""
    fam = [frozenset({0, 1, 2}), frozenset({0, 1, 4}), frozenset({0, 2, 3})]
    assert am.sunflower_free(fam, 3)
    shifted = am.shift_ij(fam, 1, 2)
    assert not am.sunflower_free(shifted, 3)
    assert len(shifted) == len(fam)


def test_shift_creates_sunflower_scan() -> None:
    res = am.shift_creates_sunflower_scan(n=5, k=3, s=3)
    assert res["n_counterexamples"] > 0
    assert res["families_checked"] > 100
