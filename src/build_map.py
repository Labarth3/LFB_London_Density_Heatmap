"""
Génère index.html : densité de population des boroughs de Londres
croisée avec l'implantation des casernes de la London Fire Brigade.

Usage :
    pip install -r requirements.txt
    python src/build_map.py
"""

import csv
import json
import math
from pathlib import Path

import folium
from folium.plugins import Fullscreen, HeatMap

ROOT = Path(__file__).resolve().parent.parent
BOROUGHS = ROOT / "data" / "london_boroughs_density_1999.geojson"
STATIONS = ROOT / "data" / "lfb_stations.csv"
CENSUS_2021 = ROOT / "data" / "census_2021_boroughs.csv"
OUTPUT = ROOT / "index.html"

DENSITY_1999 = "Population_per_square_kilometre"
DENSITY_2021 = "density_2021"


def ring_centroid(ring):
    """Centroïde (formule du polygone) d'un anneau [[lon, lat], ...]."""
    area = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        cross = x0 * y1 - x1 * y0
        area += cross
        cx += (x0 + x1) * cross
        cy += (y0 + y1) * cross
    area *= 0.5
    if area == 0:
        xs, ys = zip(*ring)
        return sum(ys) / len(ys), sum(xs) / len(xs)
    return cy / (6 * area), cx / (6 * area)


def feature_centroid(geometry):
    """Centroïde de l'anneau extérieur le plus grand (lat, lon)."""
    polys = geometry["coordinates"]
    if geometry["type"] == "Polygon":
        polys = [polys]
    outer = max((p[0] for p in polys), key=len)
    return ring_centroid([tuple(pt[:2]) for pt in outer])


def load_stations():
    with STATIONS.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_census_2021():
    with CENSUS_2021.open(newline="", encoding="utf-8") as f:
        return {r["code"]: r for r in csv.DictReader(f)}


def add_choropleth(m, boroughs, field, label, show):
    """Couche de densité avec infobulle détaillée."""
    layer = folium.Choropleth(
        geo_data=boroughs,
        data={f["properties"]["NAME"]: f["properties"][field] for f in boroughs["features"]},
        key_on="feature.properties.NAME",
        fill_color="YlOrRd",
        bins=[0, 4000, 7000, 10000, 13000, 16000],
        fill_opacity=0.65,
        line_opacity=0.4,
        legend_name="Densité de population (hab./km²)",
        name=label,
        show=show,
    ).add_to(m)
    folium.GeoJsonTooltip(
        fields=["NAME", "zone", DENSITY_2021, DENSITY_1999, "population_2021", "stations_actives"],
        aliases=["Borough :", "Zone :", "Densité 2021 (hab./km²) :", "Densité 1999 (hab./km²) :",
                 "Population 2021 :", "Casernes actives :"],
        localize=True,
    ).add_to(layer.geojson)
    return layer


def main():
    boroughs = json.loads(BOROUGHS.read_text(encoding="utf-8"))
    stations = load_stations()
    census = load_census_2021()

    # Nombre de casernes actives par borough, ajouté aux propriétés pour l'infobulle
    active_by_borough = {}
    for s in stations:
        if s["status"] == "active":
            active_by_borough[s["borough"]] = active_by_borough.get(s["borough"], 0) + 1
    for feat in boroughs["features"]:
        props = feat["properties"]
        props["stations_actives"] = active_by_borough.get(props["NAME"], 0)
        props["zone"] = "Inner London" if props.get("ONS_INNER") == "T" else "Outer London"
        c2021 = census[props["GSS_CODE"]]
        props[DENSITY_2021] = float(c2021["density_2021_per_km2"])
        props["population_2021"] = int(c2021["population_2021"])

    m = folium.Map(location=[51.49, -0.10], zoom_start=10, tiles="cartodbpositron",
                   control_scale=True)

    # 1. Choroplèthes de densité (2021 affichée par défaut, 1999 pour comparer).
    #    Mêmes classes pour les deux années, une seule légende.
    add_choropleth(m, boroughs, DENSITY_2021, "Densité 2021 (recensement)", show=True)
    old = add_choropleth(m, boroughs, DENSITY_1999, "Densité 1999", show=False)
    for key in list(old._children):
        if key.startswith("color_map"):
            del old._children[key]

    # 2. Heatmap (log de la densité au centroïde de chaque borough)
    heat_points = []
    for feat in boroughs["features"]:
        lat, lon = feature_centroid(feat["geometry"])
        heat_points.append([lat, lon, math.log(feat["properties"][DENSITY_2021])])
    HeatMap(heat_points, name="Heatmap de densité 2021", radius=25, blur=25,
            min_opacity=0.2, show=False).add_to(m)

    # 3. Casernes LFB
    actives = folium.FeatureGroup(name="Casernes actives")
    fermees = folium.FeatureGroup(name="Casernes fermées en 2014")
    for s in stations:
        closed = s["status"] != "active"
        folium.CircleMarker(
            location=[float(s["latitude"]), float(s["longitude"])],
            radius=5 if closed else 3.5,
            color="#b00020" if closed else "#1f3b73",
            fill=True,
            fill_opacity=0.9,
            weight=1,
            popup=folium.Popup(
                f"<b>{s['station']}</b><br>{s['address']}<br>{s['borough']}"
                + ("<br><i>Fermée en 2014</i>" if closed else ""),
                max_width=260,
            ),
            tooltip=s["station"],
        ).add_to(fermees if closed else actives)
    actives.add_to(m)
    fermees.add_to(m)

    title = """
    <div style="position:fixed;top:12px;left:60px;z-index:9999;background:rgba(255,255,255,.92);
                padding:10px 14px;border-radius:8px;box-shadow:0 1px 4px rgba(0,0,0,.25);
                font-family:system-ui,sans-serif;max-width:340px">
      <div style="font-weight:700;font-size:15px">Densité de Londres et casernes LFB</div>
      <div style="font-size:12px;color:#555;margin-top:3px">
        Densité de population par borough (recensement 2021, comparaison avec 1999)
        et implantation des 113 casernes, dont les 10 fermées lors de la réforme de 2014.
      </div>
    </div>"""
    m.get_root().html.add_child(folium.Element(title))
    m.get_root().header.add_child(folium.Element(
        "<title>Densité de Londres et casernes LFB</title>"))

    Fullscreen().add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)
    m.save(OUTPUT)
    print(f"Carte générée : {OUTPUT}")


if __name__ == "__main__":
    main()
