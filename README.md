# An Evolutionary Explanation for Falling Global Fertility

Data and code for the paper by Anup Malani. The paper is in progress; files are added as its results are finalized.

## Figure 1: surviving children and child mortality, 2023

In `figure-1/`:

| File | Contents |
|---|---|
| `surviving_children_vs_mortality_2023.csv` | The plotted data: 160 countries with at least 1 million people |
| `surviving_children_vs_mortality_figure.py` | Draws the figure from the CSV |
| `surviving_children_vs_mortality_data.py` | Builds the CSV from the UN files |

To draw the figure:

```
pip install -r requirements.txt
python figure-1/surviving_children_vs_mortality_figure.py
```

To rebuild the data, download `tfr1dt.rda`, `mx1dt.rda` and `popAge1dt.rda` from the `data/` folder of https://github.com/PPgp/wpp2024 into a folder, then run:

```
python figure-1/surviving_children_vs_mortality_data.py FOLDER
```

Surviving children per woman is the total fertility rate times the chance of surviving from birth to age 30 at 2023 death rates. Each script's header gives the details.

## Source

United Nations, Department of Economic and Social Affairs, Population Division, *World Population Prospects 2024*. The CSV is computed from these data.
