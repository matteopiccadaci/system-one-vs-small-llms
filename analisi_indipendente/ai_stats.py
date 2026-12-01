"""Statistica di supporto: bootstrap sulle query, permutazioni tra modelli, McNemar esatto."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pandas as pd
from scipy import stats

B = 4000
RNG_SEED = 20261125


def macro_rate(df: pd.DataFrame, col: str = "passed", unit: str = "query") -> tuple[float, np.ndarray]:
    """Media sulle unità (ogni query pesa uguale) e i tassi per unità."""
    r = df.groupby(unit)[col].mean().to_numpy(dtype=float)
    return (float(r.mean()) if len(r) else float("nan")), r


def boot_ci(values: np.ndarray, fn=np.mean, b: int = B, seed: int = RNG_SEED) -> tuple[float, float]:
    """IC 95% percentile, ricampionando le unità (righe di `values`)."""
    values = np.asarray(values, dtype=float)
    n = len(values)
    if n < 2:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(b, n))
    est = np.array([fn(values[i]) for i in idx]) if fn is not np.mean else values[idx].mean(axis=1)
    return (float(np.nanpercentile(est, 2.5)), float(np.nanpercentile(est, 97.5)))


def boot_ci_paired(a: np.ndarray, b_: np.ndarray, b: int = B, seed: int = RNG_SEED) -> tuple[float, float]:
    d = np.asarray(a, float) - np.asarray(b_, float)
    return boot_ci(d, b=b, seed=seed)


def perm_test_groups(x: np.ndarray, y: np.ndarray) -> float:
    """Test di permutazione esatto (bilaterale) sulla differenza delle medie di due gruppi piccoli."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    allv = np.concatenate([x, y])
    obs = abs(x.mean() - y.mean())
    n = len(allv)
    k = len(x)
    count = total = 0
    for comb in itertools.combinations(range(n), k):
        mask = np.zeros(n, bool)
        mask[list(comb)] = True
        d = abs(allv[mask].mean() - allv[~mask].mean())
        count += d >= obs - 1e-12
        total += 1
    return count / total


def mcnemar_exact(b: int, c: int) -> float:
    """p bilaterale del test esatto di McNemar (b, c = coppie discordanti)."""
    n = b + c
    if n == 0:
        return 1.0
    return float(min(1.0, 2 * stats.binom.cdf(min(b, c), n, 0.5)))


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def fmt_ci(p: float, lo: float, hi: float, pct: bool = True, digits: int = 0) -> str:
    if pct:
        return f"{100 * p:.{digits}f}% [{100 * lo:.{digits}f}, {100 * hi:.{digits}f}]"
    return f"{p:.2f} [{lo:.2f}, {hi:.2f}]"


def gmean(x) -> float:
    x = np.asarray(x, float)
    x = x[np.isfinite(x) & (x > 0)]
    return float(np.exp(np.log(x).mean())) if len(x) else float("nan")
