"""Relier un compte TikTok au robot (flux « TikTok : relier le compte … »).

1. `lien <compte>` : affiche l'adresse d'autorisation. JG l'ouvre, se connecte au compte TikTok
   voulu et accepte ; la page https://johngab7.github.io/Actu-Basics/tiktok/ affiche un code.
2. `echanger <compte> <code>` : échange le code (valable quelques minutes, une seule fois) contre le
   jeton du compte, rangé chiffré dans la version brouillon « robot-tiktok » (jamais affiché).
"""
from __future__ import annotations

import os
import sys
import urllib.parse

import requests

from . import tiktok as tk
from .github import depuis_environnement

COMPTES = ("tiktok_fr", "tiktok_en", "tiktok_excel", "tiktok_anglais", "tiktok_humankind")


def lien(compte: str) -> str:
    return "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
        "client_key": os.environ["TIKTOK_CLIENT_KEY"].strip(), "scope": tk.SCOPES, "response_type": "code",
        "redirect_uri": tk.REDIRECTION, "state": compte,
        "disable_auto_auth": "1"})  # toujours l'écran d'autorisation : on voit quel compte est connecté


def echanger(compte: str, code: str, coffre, session=None) -> str:
    s = session or requests.Session()
    r = s.post(f"{tk.API}/oauth/token/", timeout=60, data={
        "client_key": os.environ["TIKTOK_CLIENT_KEY"].strip(), "client_secret": os.environ["TIKTOK_CLIENT_SECRET"].strip(),
        "code": urllib.parse.unquote(code.strip()), "grant_type": "authorization_code",
        "redirect_uri": tk.REDIRECTION})
    d = r.json()
    if "refresh_token" not in d:
        raise SystemExit(f"Échec : {d.get('error_description') or d.get('error') or r.status_code}. "
                         "Le code ne sert qu'une fois et expire vite : refaire l'étape 1.")
    jetons = coffre.lire()
    jetons[compte] = d["refresh_token"]
    coffre.ecrire(jetons)
    u = s.get(f"{tk.API}/user/info/", params={"fields": "display_name"}, timeout=60,
              headers={"Authorization": f"Bearer {d['access_token']}"}).json()
    nom = u.get("data", {}).get("user", {}).get("display_name", "?")
    return f"Compte {compte} relié au robot : « {nom} » (scopes : {d.get('scope', '?')})."


def main(argv=None) -> int:
    args = argv or sys.argv[1:]
    if not args or args[0] not in ("lien", "echanger") or len(args) < 2 or args[1] not in COMPTES:
        raise SystemExit(f"usage : lien <compte> | echanger <compte> <code> ; comptes : {', '.join(COMPTES)}")
    if args[0] == "lien":
        texte = ("Ouvre ce lien, connecte-toi au compte TikTok voulu, accepte, puis copie le code affiché :\n\n"
                 + lien(args[1]))
    else:
        texte = echanger(args[1], args[2], tk.Coffre(depuis_environnement()))
    print(texte)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(texte + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
