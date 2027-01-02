"""Calibration model of Section 2, used by every script in this folder.

A female chooses births b. Each child survives with probability s, so the number of
surviving children k is binomial with mean m = b*s. Utility is CRRA in k and in
consumption c, with common risk aversion g and weight theta on c. Her budget is
1 = tau*k + c, where k is the actual number of survivors.

Equation (2), the first-order condition (second-order approximation around m):
    m^-g (1+B) = theta tau (1 - tau m)^-g (1+R)
    B = g^2 (1-s) / (2m)                                    buffer
    R = g tau (1-s) (1 + g tau m) / (2 (1 - tau m)^2)       consumption risk
Equation (3) solves (2) for theta. Foragers and farmers share g and theta, so g
equates theta across the two periods.
"""
import numpy as np
from scipy.optimize import brentq

# sF, sA: forager and farmer survival. gF, gA: population growth, percent a year.
# G: years per generation. tau: time cost per surviving child. sT: survival today.
BASELINE = dict(sF=.50, sA=.40, gF=.0005, gA=.0442, G=25, tau=.075, sT=.99)
RANGES = dict(sF=(.45, .57), sA=(.29, .54), gF=(0, .04), gA=(.032, .058),
              G=(20, 30), tau=(.05, .185), sT=(.95, .995))
_GRID = np.linspace(.002, 1, 500)


def survivors(growth, G):
    """Surviving children per woman implied by population growth."""
    return 2 * (1 + growth / 100) ** G


def log_theta(s, m, g, tau):
    """Log of equation (3)."""
    B = g * g * (1 - s) / (2 * m)
    R = g * tau * (1 - s) * (1 + g * tau * m) / (2 * (1 - tau * m) ** 2)
    return g * np.log((1 - tau * m) / m) + np.log1p(B) - np.log1p(R) - np.log(tau)


def solve(**inputs):
    """Fit g and theta to both periods and predict surviving children today.

    Returns a dict, or None if no g below 1 fits both periods.
    """
    p = {**BASELINE, **inputs}
    tau = p['tau']
    mF, mA = survivors(p['gF'], p['G']), survivors(p['gA'], p['G'])
    gap = lambda g: log_theta(p['sA'], mA, g, tau) - log_theta(p['sF'], mF, g, tau)
    v = gap(_GRID)
    i = np.where(v[:-1] * v[1:] < 0)[0]
    if len(i) == 0:
        return None
    g = brentq(gap, _GRID[i[0]], _GRID[i[0] + 1])
    lt = log_theta(p['sF'], mF, g, tau)
    k = brentq(lambda m: log_theta(p['sT'], m, g, tau) - lt, .5, min(3.5, .95 / tau))
    return dict(gamma=g, theta=float(np.exp(lt)), today=k)
