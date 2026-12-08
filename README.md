# Earthquake Data Pipeline

A Python project that collects a month of worldwide earthquake data from the USGS, cleans and validates it, saves it to CSV, analyses it with charts, and shows the results in a simple web dashboard.

**Data source:** [USGS Earthquake Feed (last 30 days)](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson)

## Features

- Fetches live earthquake data from the USGS API
- Cleans the data with **pandas** (removes duplicates and missing values, fixes timestamps)
- Validates every record with **Pydantic**
- Saves the clean data to **CSV**
- Creates 5 charts with **matplotlib** and **seaborn**
- Includes a web dashboard with charts, a world map and a table of the strongest earthquakes

## How it works

```
USGS API --> extract.py --> transform.py --> load.py --> eda.py
              raw JSON      clean + validate   CSV + JSON    charts
                                                  |
                                                  +--> web/ (dashboard)
```

| File | Purpose |
|---|---|
| `config.py` | API URL and file paths |
| `extract.py` | Downloads the data and saves the raw JSON |
| `models.py` | Pydantic model with the validation rules |
| `transform.py` | Cleans the data and validates each row |
| `load.py` | Saves the clean CSV and the JSON used by the dashboard |
| `eda.py` | Prints a summary and saves the charts |
| `main.py` | Runs the whole pipeline |
| `web/` | The dashboard (HTML, CSS, JavaScript, Chart.js) |

## Installation

Requires Python 3.10 or newer.

```bash
git clone <your-repo-url>
cd earthquake-data-pipeline

python -m venv .venv
# Windows:   .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

Run the full pipeline:

```bash
python main.py
```

This creates:
- `data/earthquakes_clean.csv` – the cleaned data
- `charts/` – 5 PNG charts
- `web/data/earthquakes.json` – data for the dashboard

## Data cleaning and validation

**Cleaning (pandas)**
- Removes duplicate earthquakes
- Drops rows missing place, magnitude, depth or time
- Converts time to a UTC datetime
- Adds `date` and `region` columns

**Validation (Pydantic)**

| Field | Rule |
|---|---|
| `magnitude` | between -2 and 10 |
| `depth_km` | between -5 and 800 |
| `latitude` | between -90 and 90 |
| `longitude` | between -180 and 180 |
| `tsunami` | 0 or 1 |

Rows that fail validation are skipped and counted in the console output.

## Analysis

The charts answer five questions:

1. How big are most earthquakes?
2. Where do they happen the most?
3. Is the daily count steady?
4. Do deeper earthquakes hit harder?
5. How many came with a tsunami warning?

![Magnitude distribution](charts/1_magnitude_distribution.png)
![Top regions](charts/2_top_regions.png)
![Earthquakes per day](charts/3_earthquakes_per_day.png)
![Depth vs magnitude](charts/4_depth_vs_magnitude.png)
![Tsunami events](charts/5_tsunami_events.png)

**Example findings** (one run, data from 20 Nov 2026; results change as the feed updates):
- 9,711 earthquakes after cleaning
- About 86% were below magnitude 3
- The strongest was magnitude 7.0, near Nagqu, China
- 6 earthquakes had a tsunami warning

## Web dashboard

```bash
cd web
python -m http.server 8000
```

Open http://localhost:8000. The dashboard shows the magnitude distribution, top regions, earthquakes per day, depth vs magnitude, a world map, and a table of the strongest earthquakes with a tsunami filter. The **Reload live data** button fetches fresh data from USGS.

## Deploy on Vercel

1. Push the repository to GitHub.
2. In Vercel, choose **Add New > Project** and import the repo.
3. Keep the framework as "Other". No build step is needed; `vercel.json` already points to the `web/` folder.

## Tech stack

Python, Requests, Pandas, Pydantic, Matplotlib, Seaborn, HTML, CSS, JavaScript, Chart.js

## Authors

Ihab Ali.
Muhammad Ahmed.
Zain fiaz.
Muhammad Abdullah  Shoukat.

## Acknowledgements

Earthquake data provided by the [U.S. Geological Survey (USGS)](https://earthquake.usgs.gov/).
