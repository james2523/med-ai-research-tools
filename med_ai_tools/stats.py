"""Descriptive statistics and Welch's t-test using only the standard library."""
from __future__ import annotations
import math
import statistics
from collections.abc import Sequence

def describe(values: Sequence[float]) -> dict:
    data = [float(v) for v in values]
    if not data:
        raise ValueError("values must not be empty")
    return {
        "n": len(data),
        "mean": statistics.fmean(data),
        "sd": statistics.stdev(data) if len(data) > 1 else 0.0,
        "median": statistics.median(data),
        "min": min(data),
        "max": max(data),
    }

def _betacf(a: float, b: float, x: float) -> float:
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < 1e-30: d = 1e-30
    d = 1.0 / d; h = d
    for m in range(1, 201):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30: d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30: c = 1e-30
        d = 1.0 / d; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30: d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30: c = 1e-30
        d = 1.0 / d; delta = d * c; h *= delta
        if abs(delta - 1.0) < 3e-7:
            break
    return h

def _regularized_beta(x: float, a: float, b: float) -> float:
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    bt = math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))
    if x < (a+1)/(a+b+2):
        return bt * _betacf(a, b, x) / a
    return 1 - bt * _betacf(b, a, 1-x) / b

def welch_t_test(a: Sequence[float], b: Sequence[float]) -> dict:
    """Two-sided Welch's t-test; returns t, degrees of freedom and p-value."""
    x, y = [float(v) for v in a], [float(v) for v in b]
    if len(x) < 2 or len(y) < 2:
        raise ValueError("each group needs at least two values")
    mx, my = statistics.fmean(x), statistics.fmean(y)
    vx, vy = statistics.variance(x), statistics.variance(y)
    se2 = vx/len(x) + vy/len(y)
    if se2 == 0:
        raise ValueError("both groups have zero variance")
    t = (mx-my)/math.sqrt(se2)
    df = se2**2 / ((vx/len(x))**2/(len(x)-1) + (vy/len(y))**2/(len(y)-1))
    p = _regularized_beta(df/(df+t*t), df/2, 0.5)
    return {"t": t, "df": df, "p_value": p, "mean_a": mx, "mean_b": my}
