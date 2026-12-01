# Most Challenging Walking, Running and Cycling Routes in Vilnius

## Summary

**Question:** Which routes in Vilnius are the most physically challenging for walking, running and cycling?

The project has two parts:

1. **Route tool** (`src/freehand.py`): a Streamlit app where I draw a route on a map, or find one between places. It computes distance, elevation profile, total climb, estimated time and energy (kcal) per activity, and exports everything as GeoJSON.
2. **Analysis** (`notebooks/analysis.ipynb`): loads the exported routes from `data/`, compares them, and ranks them by difficulty for each activity.

## Data

The data is created by the app itself, not downloaded from a single source. Each route is exported as a GeoJSON file (`Download GeoJSON` in the Save panel) and stored in `data/`.

Each file contains the route geometry (`LineString`) and these properties:

| Property | Meaning |
|---|---|
| `route_name`, `category` | Name and type (Park / Forest, Urban, Riverside, Hilly / Trail) |
| `activity` | `walk`, `run` or `bike` |
| `distance_km` | Route length |
| `estimated_time_min`, `avg_speed_kmh` | Estimated from a default speed per activity, or from the user's own time |
| `calories_kcal`, `weight_kg` | Energy estimate based on MET values, speed and body weight |
| `elevation_max_m`, `elevation_min_m`, `elevation_gain_m` | Elevation summary (gain counts only uphill steps) |
| `elevation_profile` | List of `{km, elevation_m}` points along the route |

External services used by the app (internet connection required):

* Map tiles and geocoding: OpenStreetMap, Photon (Komoot), Nominatim
* Routing along footpaths and bike routes: routing.openstreetmap.de
* Elevation: Open-Meteo Elevation API (fallback: OpenTopoData SRTM 30 m)
* Front-end libraries and fonts loaded from CDNs: Leaflet, Chart.js, Google Fonts

No API keys or credentials are needed.

## How to run

```
git clone https://github.com/<your-username>/2026_FF_Student_Projects.git
cd 2026_FF_Student_Projects/Egle_Indicianskyte
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Step 1: collect routes (optional, the routes I used are already in `data/`)**

```
streamlit run src/freehand.py
```

Draw or find a route, choose the activity and your weight in the Statistics view, then save it from the Route view. Put the downloaded `.geojson` files into `data/`.

**Step 2: run the analysis**

Open `notebooks/analysis.ipynb` and use *Restart & Run All*. It reads the files from `data/` with relative paths and writes figures and tables to `results/`.

## Results

*To be completed after the analysis.* Planned content:

* A ranking of the most challenging routes for walking, running and cycling
* The difficulty measure used (for example total climb, climb per km, kcal, or a combined score) and why
* Figures: elevation profiles of the top routes, comparison chart per activity
* Links to the key files in `results/`

## Limitations

* Elevation is sampled at up to about 60 points per route, so total climb is an approximation and small ups and downs can be missed.
* Energy (kcal) is estimated from speed and body weight using MET tables and does not directly account for slope, so uphill effort is measured separately through elevation gain.
* Elevation data resolution (about 30 m for SRTM-based sources) limits accuracy on short, steep sections.
* Routes depend on OpenStreetMap data and on the public routing and elevation services being available.