# Data Challenge IA Pau 2026 — Eloise Sibottier

## Découvrir les résultats

**[Analyse vibratoire et aide à la maintenance — outil interactif](02_Outil_aide_maintenance/Analyse_vibratoire.html)**

Télécharger et décompresser le livrable, puis ouvrir le fichier HTML dans un navigateur. Aucun logiciel supplémentaire ni connexion Internet nécessaires.

L’outil propose deux volets complémentaires :
- Étude statistique globale : 55 tronçons prioritaires pour la maintenance.
- Comparaison IA/statistiques : 36 tronçons retenus par au moins une méthode sur les 127 tronçons du test géographique.

**[Synthèse scientifique](Synthese.pdf)** : démarche, résultats, limites et recommandations.

## Reproduire les analyses

Les sept notebooks exécutés et les scripts sont dans `01_Analyse_et_modelisation`. Placer les sept CSV originaux dans un dossier `data` à la racine du livrable (ou dans le dossier des notebooks). Depuis `01_Analyse_et_modelisation` :

```bash
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3
python executer_tout.py
```

Les résultats et modèles entraînés sont regroupés dans `01_Analyse_et_modelisation/output/`. Le notebook 07 produit les modèles et les exports nécessaires à l’outil interactif. Les données brutes ne sont pas incluses.

## Actualiser la carte

Remplacer les fichiers `troncons.csv` et `troncons.geojson` dans `02_Outil_aide_maintenance/Code_Source` par les nouveaux exports du notebook 07 (`site_prive`), puis exécuter `python generer_site.py` depuis `Code_Source`. Le code de l’interface se trouve dans `modele_site.html`.

Les données et coordonnées doivent rester accessibles uniquement aux personnes autorisées. Les alertes orientent les inspections et ne constituent pas un diagnostic de défaut confirmé.
