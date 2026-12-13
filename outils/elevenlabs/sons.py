"""Effets sonores et ambiances par ElevenLabs (DEC-065), lancés par le workflow `sons.yml` sur GitHub Actions.

Entrée : un fichier texte, un son par ligne « nom | description en anglais | durée en s | boucle (oui/non) ».
Chaque son est créé par l'interface « text to sound effects » d'ElevenLabs et rangé dans `sons/<nom>.mp3`, avec sa
provenance (`<nom>.txt` : service, modèle, description, date, licence de la formule). Une ambiance se demande en
boucle (« oui ») : elle se répète alors sans couture sous une page. La clé vient du secret `ELEVENLABS_API_KEY`
(variable d'environnement), jamais du dépôt. api.elevenlabs.io n'est pas joignable depuis l'environnement cloud de
Claude : d'où ce workflow.
"""
from __future__ import annotations

import datetime
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128"
MODELE = "eleven_text_to_sound_v2"


def creer(cle: str, texte: str, duree: float | None, boucle: bool) -> bytes:
    corps = {"text": texte, "model_id": MODELE, "prompt_influence": 0.5, "loop": boucle}
    if duree:
        corps["duration_seconds"] = max(0.5, min(30.0, duree))
    req = urllib.request.Request(API, data=json.dumps(corps).encode(), method="POST",
                                 headers={"xi-api-key": cle, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def lignes(fichier: str) -> list[tuple[str, str, float | None, bool]]:
    sortie = []
    for brut in Path(fichier).read_text(encoding="utf-8").splitlines():
        if not brut.strip():
            continue
        parts = [p.strip() for p in brut.split("|")]
        if len(parts) < 2 or not parts[0] or not parts[1]:
            raise SystemExit(f"ligne illisible : {brut!r} (attendu : nom | description | durée | boucle)")
        duree = float(parts[2].replace(",", ".")) if len(parts) > 2 and parts[2] else None
        boucle = len(parts) > 3 and parts[3].lower() in ("oui", "yes", "true", "1")
        sortie.append((parts[0], parts[1], duree, boucle))
    return sortie


def main(fichier: str, dossier: str) -> None:
    cle = os.environ.get("ELEVENLABS_API_KEY", "")
    if not cle:
        raise SystemExit("secret ELEVENLABS_API_KEY absent")
    out = Path(dossier)
    out.mkdir(parents=True, exist_ok=True)
    erreurs = 0
    for nom, texte, duree, boucle in lignes(fichier):
        try:
            audio = creer(cle, texte, duree, boucle)
        except urllib.error.HTTPError as e:
            print(f"{nom} : refus {e.code} {e.read()[:300]!r}")
            erreurs += 1
            continue
        (out / f"{nom}.mp3").write_bytes(audio)
        (out / f"{nom}.txt").write_text(
            f"Son « {nom} » créé par ElevenLabs (text to sound effects, modèle {MODELE}) le "
            f"{datetime.date.today().isoformat()}, via le workflow sons.yml.\n"
            f"Description : {texte}\nDurée demandée : {duree or 'automatique'} s ; boucle : {'oui' if boucle else 'non'}.\n"
            "Licence : usage commercial couvert par la formule payante de JG (Starter ou plus).\n", encoding="utf-8")
        print(f"{nom} : {len(audio)} octets")
    if erreurs:
        raise SystemExit(f"{erreurs} son(s) refusé(s)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
