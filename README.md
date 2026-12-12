# Toronto Auto Thefts: why did it rise and suddenly decline?

## Where I started (Summary of earlier work)

- Car Thefts in Toronto generally rose from 3,603 in 2014 to 11,260 in 2023 (212.5% increase). There was an early dip between 2014 to 2016 (10.2%) and a huge dip between 2023 and September 2026 (55.7%).
- Most neighborhoods in Toronto recorded less than 2,000 Auto thefts between 2014 and September 2026, with West Humber-Clairville recording the highest number of reported auto thefts (5,599).
- Thursday recorded the highest number of reported auto thefts in Toronto (11,464 incidents), approximately 21.4% higher than Saturday, which recorded the lowest number (9,446 incidents). The total number of reported auto thefts was generally higher on weekdays than weekends.

**Draft Story Question:** my a2 report found that car thefts in Toronto increased significantly between 2021 and 2023, before declining. What factors might explain this rise and subsequent decline, and how do reported auto theft patterns differ between weekdays and weekends?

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