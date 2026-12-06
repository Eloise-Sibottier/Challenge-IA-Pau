# Analyse et modélisation

Les sept notebooks présentent les étapes de l’étude, de la préparation des données à l’industrialisation. Les résultats enregistrés dans les notebooks peuvent être consultés sans relancer les calculs.

## Reproduire les analyses

Placer les sept CSV originaux dans un dossier `data` à la racine du livrable, au même niveau que `01_Analyse_et_modelisation` (ou dans le dossier des notebooks).

Dans un terminal ouvert dans `01_Analyse_et_modelisation`, exécuter :

```bash
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3
python executer_tout.py
```

Il est également possible d’ouvrir les sept notebooks dans Jupyter et d’exécuter toutes les cellules dans l’ordre, du notebook 01 au notebook 07.

## Résultats et modèles

Le notebook 01 crée un dossier d’exécution horodaté dans `output`. Les notebooks suivants reprennent automatiquement cette exécution. Les résultats des anciennes exécutions restent intacts. En cas d’interruption, une relance complète crée un nouveau dossier. Le lanceur sauvegarde les notebooks exécutés, même en cas d’erreur.

Le notebook 07 génère les modèles entraînés et les exports cartographiques dans le dossier de l’exécution. Les fichiers `troncons.csv` et `troncons.geojson` du sous-dossier `site_prive` permettent d’actualiser l’outil interactif.

Les CSV originaux ne sont jamais modifiés. Les résultats et coordonnées doivent rester privés. Les modèles nécessitent une validation indépendante avant une utilisation opérationnelle.
