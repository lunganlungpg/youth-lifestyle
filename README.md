# Youth lifestyle 2026–2027

[![tests](https://github.com/lunganlungpg/youth-lifestyle/actions/workflows/tests.yml/badge.svg)](https://github.com/lunganlungpg/youth-lifestyle/actions/workflows/tests.yml)

How young people meet, rest and look after themselves in 2026–2027, in India and the world: clubs, alcohol, screens, stress and health.

![Left: drinking among US adults aged 18 to 34 fell from 72% to 58% and 50%. Right: stress fell from 40% to 34% for Gen Z and from 34% to 30% for Millennials](figures/two_changes.svg)

*Young Americans drink less (Gallup), and young workers in 44 countries feel stressed less often than a year before (Deloitte). The first point on the left is an average of 2001 to 2003.*

## In short

| figure | check |
| --- | --- |
| 34% of Gen Z feel stressed or anxious all or most of the time, down from 40% in 2025 | corrected |
| 50% of US adults aged 18 to 34 drink alcohol, 72% did in 2001–2003 | confirmed |
| 55% of Gen Z on Strava join a fitness group mainly to meet people | confirmed |
| 51% of US Gen Z spend nothing on dating | confirmed |
| 83–86% of people with a mental disorder in India get no treatment | not checked |

Of the 17 figures in [`data/claims.csv`](data/claims.csv), 7 were confirmed, 1 was corrected and 9 were not checked.

## Read

- **[Text](docs/survey.md)**: the full text with 23 sources
- **[Methods](docs/methods.md)**: the mathematics, step by step
- **[Corrections](docs/corrections.md)**: what was changed and why
- **[Interactive page](docs/index.html)**: search the figures and try the two calculators (download the file and open it in a browser)

## Use the code

Python 3.11 or later, no other packages needed.

```bash
git clone https://github.com/lunganlungpg/youth-lifestyle.git
cd youth-lifestyle
pip install -e .
```

```python
import youthlifestyle as ys

points, percent = ys.change(0.72, 0.50)
print(f"{100 * points:.0f} points, {percent:.0%}")

low, high = ys.difference(0.34, 14384, 0.30, 8211)
print(f"Gen Z minus Millennials: {100 * low:.1f} to {100 * high:.1f} points")

print(f"{ys.people(0.75, 1.474e9):,.0f} psychiatrists in India at most")
```

```text
-22 points, -31%
Gen Z minus Millennials: 2.7 to 5.3 points
11,055 psychiatrists in India at most
```

| file | contents |
| --- | --- |
| [`change.py`](src/youthlifestyle/change.py) | points and percent, rates and people |
| [`proportions.py`](src/youthlifestyle/proportions.py) | intervals, sample size, difference of two groups |
| [`claims.py`](src/youthlifestyle/claims.py) | reads the table of figures |

The same functions exist in [R](R/functions.R) and [Kotlin](kotlin/src/main/kotlin/youthlifestyle). All are tested against [the same values](results/reference.csv).

```mermaid
flowchart LR
    T[Text] --> C[data/claims.csv]
    C --> P[Python package]
    P --> K[results/checks.csv]
    P --> F[figures]
    P --> W[docs/index.html]
    P --> V[results/reference.csv]
    V --> R[R]
    V --> J[Kotlin]
```

## Reproduce

```bash
pip install -r requirements.txt && pip install -e ".[dev]"
python scripts/make_results.py    # results and page data
python scripts/make_figures.py
pytest
Rscript R/check.R                 # base R only
cd kotlin && ./gradlew test run   # Java 17 or later
```

To add a figure, add a line to `data/claims.csv` and run the first two scripts again.

## Good to know

This is a desk survey: nobody was interviewed for it. Many figures come from companies with something to sell, and 9 key figures were not checked. Nothing here is financial or medical advice.

## Citation and licence

Cite with [`CITATION.cff`](CITATION.cff). Released under the [MIT licence](LICENSE). The figures quoted belong to the sources named next to them.
