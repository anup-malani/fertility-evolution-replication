"""Section A.3: draw all inputs at random, uniformly and independently, from the
ranges in Table A1. The seed is fixed."""
import numpy as np
from model import RANGES, solve

N = 20000
rng = np.random.default_rng(2027)
for label, tau in (('tau 0.05 to 0.085', (.05, .085)), ('tau 0.05 to 0.185', (.05, .185))):
    ranges = {**RANGES, 'tau': tau}
    draws = {q: rng.uniform(*ranges[q], N) for q in ranges}
    fits = [solve(**{q: draws[q][i] for q in draws}) for i in range(N)]
    ok = np.array([f is not None for f in fits])
    today = np.array([f['today'] if f else np.nan for f in fits])
    gap, slow = draws['sF'] - draws['sA'], draws['gF'] <= .02
    share = lambda m: f'{100 * np.mean(m):.1f}%'
    print(f'\n{label}')
    print('  some gamma < 1 fits:', share(ok))
    print('  of those, fewer than 2 children today:', share(today[ok] < 2))
    print('  5th and 95th percentiles of children today:', np.percentile(today[ok], [5, 95]).round(2))
    print('  fewer than 2, if forager growth is at most 0.02% a year:', share(today[ok & slow] < 2))
    print('  fits if the survival gap is 10 to 15 points:', share(ok[(gap > .10) & (gap <= .15)]))
    print('  fits if the survival gap is 0 to 5 points:', share(ok[(gap > 0) & (gap <= .05)]))
