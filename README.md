# Toronto Auto Thefts: why did it rise and suddenly decline?

## Project overview
This project explores auto theft patterns in Toronto by building on top Assignment 2 findings (/earlier_work/A2). It examines how reported auto theft have changed over time, how patterns differ across neighbourhoods, and how incidents are distributed among weekdays and weekends.

## Where I started (Summary of earlier work)

- Car Thefts in Toronto generally rose from 3,603 in 2014 to 11,260 in 2023 (212.5% increase). There was an early dip between 2014 to 2016 (10.2%) and a huge dip between 2023 and September 2026 (55.7%).
- Most neighborhoods in Toronto recorded less than 2,000 Auto thefts between 2014 and September 2026, with West Humber-Clairville recording the highest number of reported auto thefts (5,599).
- Thursday recorded the highest number of reported auto thefts in Toronto (11,464 incidents), approximately 21.4% higher than Saturday, which recorded the lowest number (9,446 incidents). The total number of reported auto thefts was generally higher on weekdays than weekends.

**Story Question:** My A2 report found that auto thefts in Toronto increased significantly between 2021 ans 2023 before declining, with West Humber-Clairville recording the highest number of reported incidents and thefts generally being more frequent on weekdays than weekends. `What factors might explain this rise and subsequent decline, why did West Humber-Clairville record the highest number of auto thefts, and what might explain the differences between weekday and weekend theft patterns?`

**Chapters:** (1) The Rise and Decline of Toronto Auto Thefts (2) Understanding West Humber-Clairville (3) Understanding Weekday and Weekend Differences

Earlier work: `earlier-work/ (Assignment 2)`, as it was.

## Data

- **auto_theft_clean.csv.gz:** It contains data about every car theft and related offences reported in Toronto since year **2014** and was last updated on **October 8, 2026**. This dataset was downloaded on: **(September 29, 2026)**
    - Link: (https://data.tps.ca/datasets/TorontoPS::auto-theft-open-data/about)

- **toronto_vehicle_registrations_2021_Q1_2026_Q2.csv:** It contains data about vehicle registrations in Toronto from **Q1 2021** till **Q2 2026** 
    - Link: (https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2010002501): Released on **2026-09-08**, and downloaded on **2026-12-05**

- **Passenger Vehicle CPI.csv:** It contains data about Passenger Vehicle Consumer Price index from january 2014 till September 2026.
    - Link: (https://www150.statcan.gc.ca/t1/tbl1/en/cv!recreate.action?pid=1810000401&selectedNodeIds=1D14,2D180&checkedLevels=&refPeriods=20140101,20260901&dimensionLayouts=layout2,layout3,layout2&vectorDisplay=false): Released on **2026-11-16**, and downloaded on **2026-12-11**

- **neighbourhood-profiles-2021-158-model.xlsx** This dataset contains the profiles of Toronto's 158 neighbourhoods collected during **2021** population census.
    - Link: (https://open.toronto.ca/dataset/neighbourhood-profiles/): Released in **2021 April**, and Refreshed on **Nov 24, 2026**

## Split data

- **auto_thefts_clean_2014_2025.csv:** contains Toronto auto thefts and related offences reported since **2014** to **2025**. This dataset is a split of `auto_theft_clean.csv.gz`, with the latest year **2026** kept outside this repository to reappear later.
    - The **2026** Toronto auto theft data has been stored outside of this repository and will reappear after concluding the story, to show new changes.


## How to run it

Needs Python 3, pandas, Matplotlib, and Jupyter. Install the packages with:

```bash
pip install pandas matplotlib jupyter
```

From `notebooks/`, restart the kernel and run the notebooks from top to bottom:

1. **`02-clean.ipynb`** – loads and prepares the auto-theft, neighbourhood, and CPI data; writes the cleaned files and summary tables to `data/clean/`.
2. **`03-story.ipynb`** – reads the prepared data and runs the three story chapters, visualizations, and `key_numbers()` summary.

Keep `auto_theft_tools.py` where the notebooks can import it with `import auto_theft_tools as tools`. The notebooks use relative paths, so keep the repository folders in place.

## A fresh-data rerun

The original analysis uses 2014–2025 records. The refreshed 2026-only auto-theft file is included in the repository at `data/raw/auto_theft_2026.csv` and is loaded separately in the **02-clean** notebook.

To repeat the update:

1. Place the latest 2026-only auto-theft CSV in `data/raw/` using the filename `auto_theft_2026.csv`.
2. In the **02-clean** notebook, load the original 2014–2025 data and the 2026 file. Convert both `occ_date` columns to datetime before appending the rows.
3. Combine the data for the refreshed analysis, while keeping the original 2014–2025 data and original summary outputs available for comparison.
4. Rerun the summary calculations and then rerun `03-story.ipynb`.
5. Compare the updated `key_numbers()` output with the original output and review any story statements affected by changes.

The 2026 extract used for this project contains 4,983 records dated January 1 to September 29, 2026. It is partial-year data. Do not compare its raw total directly with complete calendar-year totals; use equivalent date windows when comparing annual counts, or clearly label 2026 as year-to-date. Keeping the CSV in `data/raw/` makes the rerun reproducible for anyone who has the repository. If a newer 2026 extract is used, replace the file in that folder and rerun the same notebook steps.

## Code that runs more than once (`auto_theft_tools.py`)

| Function | Why it is a function |
|---|---|
| `count_repeats` | Checks whether selected columns contain duplicate records. |
| `unmatched` | Finds values in one dataset that do not appear in another before or after a join. |
| `load_releases` | Loads multiple CSV releases, combines them, and checks for duplicate keys. |
| `weekday_weekend_summary` | Calculates weekday and weekend incident totals and average incidents per calendar day, including days with no incidents. |
| `line_plot` | Creates a labelled line chart that can be reused for different comparisons. |
| `plot_percentage_comparison` | Compares two variables as percentage changes from their first-year values and returns the calculated data. |
| `key_numbers` | Collects the main figures quoted in the story into one labelled Series, so the original and refreshed results can be compared. |

## Limitations

- The CPI comparison shows how the two series changed; it does not establish that vehicle prices caused changes in auto theft.
- Neighbourhood population figures come from the 2021 Census and may not reflect current populations.
- The hourly chart shows the percentage distribution of recorded thefts within weekdays and weekends; it does not explain why the pattern occurs.
- The 2026 auto-theft extract is incomplete and should not be treated as a full-year total.