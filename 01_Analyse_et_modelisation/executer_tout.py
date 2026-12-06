from pathlib import Path
import nbformat
from nbclient import NotebookClient
from configuration import POINTEUR, DATA, RACINE

if not DATA.is_dir():
    raise SystemExit(f"Dossier des CSV introuvable : {DATA}")
for fichier in sorted(RACINE.glob("0[1-7]_*.ipynb")):
    print(f"\nExécution : {fichier.name}", flush=True)
    notebook = nbformat.read(fichier, as_version=4)
    try:
        NotebookClient(notebook, timeout=None, kernel_name="python3", resources={"metadata":{"path":str(RACINE)}}).execute()
    finally:
        if POINTEUR.exists():
            dossier = POINTEUR.parent / POINTEUR.read_text(encoding="utf-8").strip() / "notebooks_executes"
            dossier.mkdir(parents=True, exist_ok=True)
            nbformat.write(notebook, dossier / fichier.name)
print("Traitement terminé.")
