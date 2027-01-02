"""Table A1: change one input at a time, refit, and predict fertility today.
Also prints the other numbers quoted in Sections A.1 and A.2."""
import numpy as np
from scipy.optimize import brentq
from model import BASELINE, RANGES, solve

LABELS = dict(sF='Forager survival', sA='Farmer survival', gF='Forager growth, % a year',
              gA='Farmer growth, % a year', G='Generation, years', sT='Survival today',
              tau='Time cost tau')

for tau in (.075, .05):
    b = solve(tau=tau)
    print(f"\ntau = {tau}: baseline gamma {b['gamma']:.2f}, children today {b['today']:.2f}")
    for q, (lo, hi) in RANGES.items():
        if q == 'tau' and tau == .05:
            continue
        xs = np.linspace(lo, hi, 1001)
        fit = [(x, r) for x in xs if (r := solve(**{'tau': tau, q: x}))]
        (x0, r0), (x1, r1) = fit[0], fit[-1]
        print(f"  {LABELS[q]:25} baseline {BASELINE[q]:<7} range {lo}-{hi}  fits {x0:.4f}-{x1:.4f}"
              f"  gamma {r0['gamma']:.2f} to {r1['gamma']:.2f}"
              f"  today {r0['today']:.2f} to {r1['today']:.2f}")

print('\nForager growth at which the prediction reaches 2:')
for tau in (.05, .075):
    print(f"  tau {tau}: {brentq(lambda x: solve(tau=tau, gF=x)['today'] - 2, .01, .04):.4f} % a year")
print(f'Growth of 0.04% a year for 290,000 years multiplies a population by {1.0004 ** 290000:.1e}')
r = solve(tau=.05, G=28.3)
top = max(t for t in np.arange(.03, .12, .001) if solve(tau=t, G=28.3))
print(f"Generation of 28.3 years: gamma {r['gamma']:.2f}, today {r['today']:.2f} at tau .05; "
      f'some gamma < 1 fits up to tau {top:.3f}')
