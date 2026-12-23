# Where do Londoners live, and where are their fire stations?

> **Part of a larger project.** This map is one piece of [LFB Intelligence](https://github.com/Labarth3/lfb-intelligence), an analysis of 17 years of London Fire Brigade response times (data warehouse, reports and all the maps: [project website](https://labarth3.github.io/lfb-intelligence/)). It is kept here as a standalone repository so you can reuse it on its own.

**In short:** an interactive map of London that colours each of the 33 boroughs by **number of residents per km²**, and shows the city's **113 fire stations** (London Fire Brigade, or LFB), including the **10 closed in 2014**. At a glance, you can see whether fire stations are where people live.

**[Open the map](https://labarth3.github.io/LFB_London_Density_Heatmap/)**

## How to read the map

- **Colours** show population density: from pale yellow (few residents per km²) to dark red (very crowded boroughs). The legend is at the top right.
- **Blue dots** are active fire stations, **red dots** are the stations closed in 2014.
- **Hover over a borough** to see its name, whether it is in central or outer London, its population, its density in 2021 and 1999, and its number of fire stations.
- **Click on a dot** to see the station's name and address.
- **The panel at the top right** switches between views:

| View | What it shows |
| --- | --- |
| Density 2021 (census) | The default view, using the latest UK census |
| Density 1999 | Same colours with 1999 figures, to see how London has become denser |
| Density heatmap 2021 | A "heat" view: the more intense, the more crowded the borough |
| Active fire stations / Stations closed in 2014 | Show or hide each group of stations |

## What the map shows

- **Central London is both very dense and well covered.** Tower Hamlets, the densest borough (15,700 residents per km²), has 5 fire stations.
- **Some crowded outer boroughs have few stations.** Haringey and Harrow each have more than 260,000 residents and only 2 fire stations within their borders.
- **Most of the 10 stations closed in 2014 were in central London**, where density is highest.

These observations are indicative: a station also covers neighbouring boroughs. They match the main analysis, [LFB Intelligence](https://github.com/Labarth3/lfb-intelligence), which shows that **the distance to the nearest station explains most delays**, and that fire engines take **48 seconds longer** to arrive in outer London than in central London.

The stations-only map is in [LFB-Map](https://github.com/Labarth3/LFB-Map).

## Technical section

### Repository contents

```
├── index.html                         The map (just open it in a browser)
├── src/build_map.py                   The program that builds the map
├── data/
│   ├── london_boroughs_density_1999.geojson   Boundaries of the 33 boroughs and 1999 density
│   ├── census_2021_boroughs.csv               2021 population and density
│   └── lfb_stations.csv                       The 113 fire stations (coordinates, status)
└── density_1999_original.html         First version of the map (1999 density only)
```

### Rebuilding the map

Requires Python 3.10 or later.

```bash
pip install -r requirements.txt
python src/build_map.py      # rebuilds index.html from the files in data/
```

### Sources

- 2021 density: ONS (the UK statistics office), Census 2021, tables TS001 (population) and TS006 (density), via [Nomis](https://www.nomisweb.co.uk/sources/census_2021_ts)
- Boundaries and 1999 density: London Datastore, *Land Area and Population Density, Ward and Borough*
- Fire stations: list and coordinates from [LFB-Map](https://github.com/Labarth3/LFB-Map)
- Background map: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors

### Ideas for improvement

- Show the average response time per borough computed in the main project.
- Compute the area each station can actually reach within 6 minutes.

### Tools

Python and the folium library, which produces Leaflet maps (the interactive map technology used by many websites).

---

**Rayan Belharat** · Data Analyst
