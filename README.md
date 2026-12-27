Americans worked about a quarter of their paid days from home in 2026: 26% on average from January to November, almost four times the 7% of 2019. The share peaked at 62% in May 2020, fell to about a third in 2021, and since 2022 the yearly average has slipped by about a point a year: 30% in 2022, 29% in 2023, 28% in 2024, 27% in 2025 and 26% in January to November 2026. Within 2026 it turned up, from 24.5% in January, the lowest month in the survey, to 28% in November.

This dataset gives the share of paid full workdays worked from home in the US each month since May 2020, from the Survey of Working Arrangements and Attitudes (SWAA) run by Jose Maria Barrero, Nicholas Bloom and Steven J. Davis, with the shares of full-time employees who are fully on site, hybrid or fully remote, the shares for women and men, and how many home-working days employers plan against how many workers want. A second file gives the long history: occasional time-use estimates from 1965 (1965, 1975, 1993, 1995, 1998) and annual ones from 2003 to 2019.

## What stands out

Before the pandemic, working from home was rare and growing slowly: 0.4% of workdays in 1965, 3% in 2003 and 7% in 2019. In May 2020 it was 62%.

Since then it has settled, not snapped back. The yearly average fell from 34% in 2021 to 30% in 2022, then to 29%, 28%, 27% and 26% (January to November 2026). Fully remote work is shrinking: 14% of full-time employees on average in 2022, 12% in January to November 2026, while the fully on-site share rose from 57% to 62% and hybrid slipped from 29% to 26%.

Workers still want more than they get. In the three months to November 2026 they wanted 2.4 days a week at home on average; employers planned 1.5 and workers actually had 1.4.

## Data

`data/wfh-monthly.csv`: one row per month, May 2020 to November 2026 (79 rows). All shares are percentages; day counts are days per week.

- `date`: the month of the survey wave (YYYY-MM-01).
- `wfh_share`: share of full paid working days worked from home, an equal-weighted average across workers. This is the authors' headline series.
- `wfh_share_workday_weighted`: the same, weighting each worker by days worked that week (equal-weighted before November 2020).
- `full_onsite`, `hybrid`, `full_remote`: shares of full-time wage and salary workers in each arrangement. From November 2021.
- `wfh_share_women`, `wfh_share_men`: the share of workdays from home for women and for men.
- `actual_days_per_week`, `employer_planned_days_per_week`, `worker_desired_days_per_week`: actual, employer-planned and desired home-working days per week, all workers, three-month moving averages.
- `note`: the authors' note for the month, else empty.

`data/wfh-history.csv` (101 rows): `date` (first day of the year for 1965 to 2019, of the month from May 2020), `wfh_share`, `source` (AHTUS for 1965 to 1998, ATUS for 2003 to 2019, SWAA from May 2020), `full_remote_share` (share of workers fully remote, American Community Survey, 2003 to 2019), `note`.

## Caveats

- The survey question changed in November 2020, and the authors introduced a daily-grid question in November 2021; they impute November 2020 to October 2021 headline values to the newer measure. The June 2020 and September 2023 shares are the authors' averages of neighbouring months (see `note`); the three days-per-week series are left blank for September 2023, as the authors suppress them.
- The SWAA is an online survey of US residents aged 20 to 64. Its earnings threshold was $20,000 in 2019 earnings at first, moved to $10,000 in 2019 earnings during April to September 2021, and to $10,000 in prior-year earnings during January to March 2022. The authors reweight responses to match Current Population Survey shares by age, sex, education and earnings.
- The pre-2020 values come from different surveys (time-use diaries, restricted by the authors to people earning $20,000 or more in 2019 dollars), so the jump in 2020 mixes a real change with a change of source. The American Community Survey's fully remote share counts people who report home as their usual place of work, not a count of remote workdays.
- Values are as published in the authors' December 2026 update; they revise past months occasionally.

## Source and licence

WFH Research, time series data (https://wfhresearch.com/data/), December 2026 update (workbook https://wfhresearch.com/wp-content/uploads/2026/12/WFHtimeseries_monthly.xlsx), retrieved 2026-12-13. The data come from the Survey of Working Arrangements and Attitudes; the history uses the American Heritage Time Use Study, the American Time Use Survey and the American Community Survey as compiled by the authors.

Licence: Creative Commons Attribution 4.0 (CC-BY-4.0, https://creativecommons.org/licenses/by/4.0/). "Copyright 2026 by Jose Maria Barrero, Nicholas Bloom, and Steven J. Davis. The data in this .xlsx file are made available under the CC-BY 4.0 license." The authors ask users to cite: Barrero, Jose Maria, Nicholas Bloom, and Steven J. Davis, 2026. "Why working from home will stick," National Bureau of Economic Research Working Paper 28731.

Background: Barrero, Bloom and Davis, "The Evolution of Work from Home", Journal of Economic Perspectives 37(4), Fall 2023, https://www.aeaweb.org/articles?id=10.1257/jep.37.4.23.

## Cite as

Barrero, Jose Maria, Nicholas Bloom, and Steven J. Davis, 2026. "Why working from home will stick," NBER Working Paper 28731; data from WFH Research (https://wfhresearch.com/data/), December 2026 update. Packaged as "Working from home in the US since 1965", DataHub, https://datahub.io/core/us-work-from-home.

## Upkeep

This is a frozen snapshot taken on 2026-12-13, with data to November 2026; it is not updated (the authors update monthly at https://wfhresearch.com/data/). `scripts/fetch.sh` downloads the workbook into `archive/` and `scripts/build.py` rebuilds both CSVs from it.
