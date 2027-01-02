"""Figure A1: change one input at a time. Writes figure_a1.png."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from model import BASELINE, RANGES, solve

PANELS = [('sF', 'Forager survival'), ('sA', 'Farmer survival'), ('gF', 'Forager growth, % a year'),
          ('gA', 'Farmer growth, % a year'), ('G', 'Generation, years'), ('tau', 'Time cost per child, τ')]
STYLE = {.05: ('#1baf7a', '--'), .075: ('#2a78d6', '-')}
ROWS = ('gamma', 'today')

fig, ax = plt.subplots(2, 6, figsize=(13, 5.6), dpi=150, sharey='row')
for j, (q, name) in enumerate(PANELS):
    xs = np.linspace(*RANGES[q], 161)
    for tau, (color, ls) in STYLE.items():
        base = solve(tau=tau)
        if not (q == 'tau' and tau == .05):
            fits = [solve(**{'tau': tau, q: x}) for x in xs]
            for i, r in enumerate(ROWS):
                ax[i, j].plot(xs, [f[r] if f else np.nan for f in fits], lw=2, label=f'τ = {tau}',
                              color='#444' if q == 'tau' else color, ls='-' if q == 'tau' else ls)
        for i, r in enumerate(ROWS):
            ax[i, j].plot(tau if q == 'tau' else BASELINE[q], base[r], 'o', color=color, ms=6.5,
                          mec='white', mew=1, zorder=3)
    ax[1, j].axhline(2, color='#888', lw=1)
    ax[1, j].set_xlabel(name)
    for a in ax[:, j]:
        a.set_xlim(*RANGES[q])
        a.locator_params(axis='x', nbins=4)
        a.spines[['top', 'right']].set_visible(False)
        a.grid(axis='y', color='#eee')
        a.set_axisbelow(True)
ax[0, 0].set(ylabel='Fitted γ', ylim=(0, 1.02))
ax[1, 0].set(ylabel='Surviving children today', ylim=(1.78, 2.04))
ax[1, 1].text(.292, 2.005, 'replacement', color='#666', fontsize=8.5)
ax[0, 0].legend(frameon=False, loc='lower left', fontsize=9)
fig.suptitle('Change one input at a time and refit. Dots mark the baseline. '
             'Lines stop where no γ below 1 fits both periods.', x=.01, ha='left', fontsize=11)
fig.tight_layout()
fig.savefig(Path(__file__).with_name('figure_a1.png'))
