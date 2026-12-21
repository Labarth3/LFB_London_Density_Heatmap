# Densité de Londres et casernes de la London Fire Brigade

Carte interactive qui croise la **densité de population des 33 boroughs de Londres** avec l'implantation des **113 casernes de la London Fire Brigade**, dont les **10 fermées lors de la réforme de 2014**.

**[Ouvrir la carte](https://labarth3.github.io/LFB_London_Density_Heatmap/)**

Ce dépôt fait partie de mon projet [LFB Intelligence](https://github.com/Labarth3/lfb-intelligence) sur les temps de réponse de la LFB (bootcamp Data Analyst DataScientest, 2026). Il illustre l'axe géographique de l'analyse : la carte des casernes seule est dans [LFB-Map](https://github.com/Labarth3/LFB-Map).

## Ce que montre la carte

| Couche | Contenu |
| --- | --- |
| Densité par borough | Choroplèthe en hab./km², infobulle avec la zone (Inner/Outer London) et le nombre de casernes actives |
| Heatmap de densité | Intensité (log de la densité) au centroïde de chaque borough, désactivée par défaut |
| Casernes actives | 103 casernes, avec adresse et borough |
| Casernes fermées en 2014 | Belsize, Bow, Clerkenwell, Downham, Kingsland, Knightsbridge, Silvertown, Southwark, Westminster, Woolwich |

## Pourquoi c'est intéressant

L'analyse principale montre que **le temps de trajet représente environ 78 % du temps de réponse** et que l'écart entre Inner et Outer London atteint **48 secondes**. Les casernes fermées en 2014 étaient surtout situées dans Inner London, et elles avaient pourtant de bons résultats (5,2 min en moyenne, contre 5,9 min pour celles restées ouvertes). La carte permet de visualiser ce maillage.

## Reproduire la carte

```bash
pip install -r requirements.txt
python src/build_map.py      # régénère index.html
```

## Structure

```
├── index.html                         Carte publiée (générée)
├── src/build_map.py                   Script de génération (folium)
├── data/
│   ├── london_boroughs_density_1999.geojson   Contours des boroughs + densité
│   └── lfb_stations.csv                       113 casernes (coordonnées, statut)
└── density_1999_original.html         Première version de la carte (densité seule)
```

## Sources

- Contours et densité : London Datastore, *Land Area and Population Density, Ward and Borough* (série 1999, la première année disponible)
- Casernes : liste et coordonnées reprises de la carte [LFB-Map](https://github.com/Labarth3/LFB-Map)

## Pistes d'amélioration

- Mettre à jour la densité avec le recensement 2021 (ONS).
- Ajouter les temps de réponse moyens par borough calculés dans le projet principal.

## Stack

Python · folium (Leaflet) · GeoJSON

---

**Rayan Belharat** · Data Analyst
