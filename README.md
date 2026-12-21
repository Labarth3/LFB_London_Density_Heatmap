# Où vivent les Londoniens, et où sont leurs pompiers ?

**En bref :** une carte interactive de Londres qui colore chacun des 33 arrondissements selon le **nombre d'habitants au km²**, et y place les **113 casernes de pompiers** de la ville (la *London Fire Brigade*, ou LFB), dont les **10 fermées en 2014**. On voit d'un coup d'œil si les casernes se trouvent là où vivent les gens.

**[Ouvrir la carte](https://labarth3.github.io/LFB_London_Density_Heatmap/)**

## Comment lire la carte

- **Les couleurs** indiquent la densité de population : du jaune pâle (peu d'habitants au km²) au rouge foncé (quartiers très peuplés). La légende est en haut à droite.
- **Les points bleus** sont les casernes en service, **les points rouges** celles fermées en 2014.
- **Passez la souris sur un arrondissement** pour voir son nom, s'il est au centre ou en périphérie, sa population, sa densité en 2021 et en 1999, et son nombre de casernes.
- **Cliquez sur un point** pour voir le nom et l'adresse de la caserne.
- **Le panneau en haut à droite** permet d'afficher d'autres vues :

| Vue | Ce qu'elle montre |
| --- | --- |
| Densité 2021 (recensement) | La vue par défaut, avec les chiffres du dernier recensement britannique |
| Densité 1999 | Les mêmes couleurs avec les chiffres de 1999, pour voir comment Londres s'est densifiée |
| Heatmap de densité 2021 | Une « carte de chaleur » : plus c'est intense, plus le quartier est peuplé |
| Casernes en service / fermées en 2014 | Pour afficher ou masquer chaque groupe de casernes |

## Ce qu'on y voit

- **Le centre est à la fois très dense et bien équipé.** Tower Hamlets, l'arrondissement le plus dense (15 700 habitants au km²), compte 5 casernes.
- **Certains quartiers périphériques très peuplés ont peu de casernes.** Haringey et Harrow ont chacun plus de 260 000 habitants pour seulement 2 casernes sur leur territoire.
- **Les 10 casernes fermées en 2014 se trouvaient surtout au centre**, là où la densité est la plus forte.

Ces observations sont indicatives : une caserne intervient aussi dans les arrondissements voisins. Elles rejoignent cependant l'analyse principale, [LFB Intelligence](https://github.com/Labarth3/lfb-intelligence), qui montre que **la distance jusqu'à la caserne explique l'essentiel des retards** et que les camions mettent **48 secondes de plus** à arriver en périphérie qu'au centre.

La carte des casernes seule est dans [LFB-Map](https://github.com/Labarth3/LFB-Map).

## Partie technique

### Contenu du dépôt

```
├── index.html                         La carte (il suffit de l'ouvrir dans un navigateur)
├── src/build_map.py                   Le programme qui fabrique la carte
├── data/
│   ├── london_boroughs_density_1999.geojson   Contours des 33 arrondissements et densité 1999
│   ├── census_2021_boroughs.csv               Population et densité 2021
│   └── lfb_stations.csv                       Les 113 casernes (coordonnées, statut)
└── density_1999_original.html         Première version de la carte (densité 1999 seule)
```

### Refaire la carte

Il faut Python 3.10 ou plus récent.

```bash
pip install -r requirements.txt
python src/build_map.py      # recrée index.html à partir des fichiers de data/
```

### Sources

- Densité 2021 : ONS (l'institut statistique britannique), recensement 2021, tables TS001 (population) et TS006 (densité), via [Nomis](https://www.nomisweb.co.uk/sources/census_2021_ts)
- Contours et densité 1999 : London Datastore, *Land Area and Population Density, Ward and Borough*
- Casernes : liste et coordonnées reprises de [LFB-Map](https://github.com/Labarth3/LFB-Map)

### Pistes d'amélioration

- Afficher les temps d'intervention moyens par arrondissement calculés dans le projet principal.
- Calculer la zone réellement couverte par chaque caserne en moins de 6 minutes de trajet.

### Outils

Python et la bibliothèque folium, qui produit des cartes Leaflet (la technologie de carte interactive utilisée par de nombreux sites).

---

**Rayan Belharat** · Data Analyst
