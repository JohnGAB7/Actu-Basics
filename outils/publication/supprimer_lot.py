"""Supprimer la version brouillon d'un lot jamais commencé (lot d'essai ou remplacé)."""
import sys

import yaml

from .github import depuis_environnement


def main(chemin: str) -> int:
    with open(chemin, encoding="utf-8") as f:
        lot_id = yaml.safe_load(f)["lot"]
    gh = depuis_environnement()
    version = gh.lot(lot_id)
    if gh.actif(version, "etat.json"):
        print("Lot déjà commencé : suppression refusée.", file=sys.stderr)
        return 1
    gh.supprimer_lot(version)
    print(f"Lot {lot_id} supprimé.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
