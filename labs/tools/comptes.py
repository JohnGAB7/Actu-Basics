"""Comptes Actu-Basics (labs/contenus/site/comptes.yaml) : un seul endroit pour les noms TikTok et YouTube."""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

import yaml

FICHIER = Path(__file__).resolve().parents[1] / "contenus" / "site" / "comptes.yaml"


@lru_cache(maxsize=1)
def comptes() -> dict:
    return yaml.safe_load(FICHIER.read_text(encoding="utf-8"))


def _cle(nom: str) -> str:
    return re.sub(r"[._]", "", nom.lower())


def compte_tiktok(nom_dans_le_lien: str) -> str:
    """Nom actuel du compte TikTok désigné par un lien, quelle que soit l'écriture (points ou « _ »)."""
    for nom in comptes()["tiktok"].values():
        if _cle(nom) == _cle(nom_dans_le_lien):
            return nom
    return nom_dans_le_lien


def url_court(url: str) -> str:
    """Lien d'un Short TikTok réécrit avec le nom actuel du compte ; les autres liens sont rendus tels quels."""
    m = re.match(r"https://www\.tiktok\.com/@([A-Za-z0-9._]+)/video/(\d+)$", url)
    return f"https://www.tiktok.com/@{compte_tiktok(m.group(1))}/video/{m.group(2)}" if m else url


def url_tiktok(cle: str) -> str:
    return f"https://www.tiktok.com/@{comptes()['tiktok'][cle]}"


def url_youtube(cle: str) -> str:
    return f"https://www.youtube.com/@{comptes()['youtube'][cle]}"
