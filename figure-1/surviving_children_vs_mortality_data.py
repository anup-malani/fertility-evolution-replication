"""Build surviving_children_vs_mortality_2023.csv, the data behind the plot of
surviving children against child mortality (Figure 1).

Usage: python surviving_children_vs_mortality_data.py RAW_DIR
RAW_DIR must hold three files from UN World Population Prospects 2024, one-year
data, as released at https://github.com/PPgp/wpp2024 (folder data/):
tfr1dt.rda, mx1dt.rda, popAge1dt.rda. Needs pandas, pyreadr, pycountry.

surv5, surv30: chance of surviving from birth to exact age 5 and 30, both sexes,
from the 2023 death rates (a period life table, not the lives of actual cohorts).
Deaths in a year of age are assumed to fall mid-year, or at 0.1 for infants.
surviving = tfr * surv30. pop is in thousands. Sample: at least 1 million people.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import pycountry
import pyreadr

YEAR, MIN_POP = 2023, 1000
raw = Path(sys.argv[1])
iso = {int(c.numeric): (c.alpha_3, c.name) for c in pycountry.countries}

def read(name):
    d = pyreadr.read_r(str(raw / f"{name}.rda"))[name]
    d["country_code"], d["year"] = d.country_code.astype(int), d.year.astype(int)
    return d[(d.year == YEAR) & d.country_code.isin(list(iso))]

m = read("mx1dt")
m = m[m.age < 30].sort_values(["country_code", "age"]).copy()
a = np.where(m.age == 0, 0.1, 0.5)
m["logp"] = np.log(1 - m.mxB / (1 + (1 - a) * m.mxB))
m["l"] = np.exp(m.groupby("country_code").logp.cumsum())
s = m[m.age.isin([4, 29])].pivot(index="country_code", columns="age", values="l")
s.columns = ["surv5", "surv30"]

d = read("tfr1dt").set_index("country_code")[["tfr"]].join(s, how="inner")
d["pop"] = read("popAge1dt").groupby("country_code")["pop"].sum()
d = d[d["pop"] >= MIN_POP]
d["surviving"] = d.tfr * d.surv30
d["under5_deaths_per_1000"] = 1000 * (1 - d.surv5)
d["iso3"], d["country"] = [iso[c][0] for c in d.index], [iso[c][1] for c in d.index]
d["year"] = YEAR
cols = ["iso3", "country", "year", "pop", "tfr", "surv5", "surv30", "under5_deaths_per_1000", "surviving"]
out = Path(__file__).resolve().parent / "surviving_children_vs_mortality_2023.csv"
d.sort_values("iso3")[cols].to_csv(out, index=False, float_format="%.6g")
print(len(d), "countries written to", out)
