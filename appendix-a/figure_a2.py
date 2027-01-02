"""Figure A2: risk aversion and the time cost of children. Writes figure_a2.png.
Shaded: gamma > 2 tau / (1 - 4 tau), which puts fertility below replacement today
when foragers had two surviving children."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from model import solve

tau = np.linspace(.03, 1 / 6, 300)
bound = 2 * tau / (1 - 4 * tau)
fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=160)
ax.fill_between(tau, bound, 1, color='#cfe0f5', lw=0)
ax.plot(tau, bound, color='#1f4e8c', lw=2)
xs = np.linspace(.03, .185, 120)
for sA, ls in ((.36, '-'), (.40, '--'), (.42, ':')):
    fits = [solve(tau=t, sA=sA) for t in xs]
    ax.plot(xs, [f['gamma'] if f else np.nan for f in fits], color='#222', lw=1.8, ls=ls,
            label=f'Farmer survival {sA:.2f}')
ax.text(.108, .66, 'Below replacement\ntoday', ha='center', color='#1f4e8c')
ax.text(.160, .42, 'Above replacement\ntoday', ha='center', color='#555')
ax.set(xlim=(.03, .185), ylim=(0, 1), xlabel='Time cost per surviving child, τ', ylabel='Risk aversion, γ')
ax.set_title('Shaded: preferences that put fertility below replacement\n'
             'Lines: γ that fits both foragers and farmers', loc='left', fontsize=10.5)
ax.legend(frameon=False, loc='lower right', fontsize=9)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
fig.savefig(Path(__file__).with_name('figure_a2.png'))
