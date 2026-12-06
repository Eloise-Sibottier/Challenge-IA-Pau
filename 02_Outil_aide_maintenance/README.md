# Analyse vibratoire et aide à la maintenance

## Consulter le site

Ouvrir **[Analyse_vibratoire.html](Analyse_vibratoire.html)** dans un navigateur après téléchargement et décompression du livrable. Aucun logiciel supplémentaire ni accès Internet nécessaire.

## Lire la carte

Deux modes complémentaires sont accessibles depuis les grandes zones de navigation :

- **Étude statistique globale** : triangle rouge pour les chocs prioritaires ; cercle turquoise pour les vibrations prioritaires supplémentaires, sans double comptage.
- **Comparaison IA/statistiques** : losange bleu pour l’accord des deux méthodes ; carré violet pour l’IA seule ; cercle orange pour les statistiques seules. Cette comparaison porte sur les tronçons du test géographique.

Les périmètres d’analyse diffèrent : les tronçons retenus ne sont donc pas nécessairement identiques. Les filtres et le tableau suivent le mode choisi. Les taux d’alertes Vrms affichés proviennent de l’étude globale.

## Modifier ou actualiser le site

Le dossier `Code_Source` contient :
- `modele_site.html` : code HTML, CSS et JavaScript de l’interface.
- `generer_site.py` : script de génération du site.
- `troncons.csv` et `troncons.geojson` : exports du notebook 07.

Après de nouveaux tests, remplacer les deux exports par les nouveaux fichiers de même structure issus du dossier `site_prive`. Pour modifier l’interface, éditer `modele_site.html`.

Dans un terminal ouvert dans `Code_Source`, exécuter :

```bash
python generer_site.py
```

Le fichier `Analyse_vibratoire.html` est régénéré dans le dossier parent `02_Outil_aide_maintenance` et remplace l’ancien. Python 3 suffit, sans bibliothèque supplémentaire. Le site ne réentraîne pas les modèles : les nouveaux calculs se font dans les notebooks.


