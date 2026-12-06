from pathlib import Path
from datetime import datetime
import os

RACINE = Path(__file__).resolve().parent
# Les CSV restent dans le dossier data, à côté du livrable.
DATA = RACINE.parent / "data"
if not DATA.is_dir():
    DATA = RACINE / "data"
SORTIES = RACINE / "output"
POINTEUR = SORTIES / "execution_active.txt"

def nouvelle_execution():
    SORTIES.mkdir(exist_ok=True)
    dossier = SORTIES / datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    dossier.mkdir(exist_ok=False)
    POINTEUR.write_text(dossier.name, encoding="utf-8")
    return dossier

def execution(numero):
    if numero == 1:
        return nouvelle_execution()
    if not POINTEUR.exists():
        raise RuntimeError("Exécuter le notebook 01 avant les suivants.")
    dossier = SORTIES / POINTEUR.read_text(encoding="utf-8").strip()
    if not dossier.is_dir():
        raise RuntimeError("Dossier de sortie introuvable : " + str(dossier))
    if (dossier / f"etape_{numero:02d}.terminee").exists():
        raise RuntimeError("Étape déjà terminée. Pour recalculer sans écraser, relancer le notebook 01.")
    if not (dossier / f"etape_{numero-1:02d}.terminee").exists():
        raise RuntimeError(f"Terminer le notebook {numero-1:02d} avant celui-ci.")
    return dossier
