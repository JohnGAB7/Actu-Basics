"""Assemble les phrases de chaque voix en un extrait MP3 par voix et par langue, au même volume (-16 LUFS),
sans indiquer le modèle dans le nom (écoute à l'aveugle) ; la correspondance est dans CORRESPONDANCE.txt."""
import random
import subprocess
import sys
from pathlib import Path

entree, sortie = Path(sys.argv[1]), Path(sys.argv[2])
sortie.mkdir(parents=True, exist_ok=True)
voix = sorted({p.name.rsplit("-", 2)[0] for p in entree.rglob("*-??-??.wav")})
lettres = list("ABCDEFGH")[:len(voix)]
random.Random(12).shuffle(lettres)
lignes = []
for v, lettre in zip(voix, lettres):
    for lg in ("fr", "en"):
        phrases = sorted(entree.rglob(f"{v}-{lg}-??.wav"))
        if not phrases:
            continue
        liste = sortie / f"_{v}-{lg}.txt"
        silence = sortie / "_silence.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.45",
                        str(silence)], check=True)
        morceaux = []
        for p in phrases:
            n = sortie / f"_{p.stem}.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), "-ac", "1", "-ar", "48000", str(n)], check=True)
            morceaux += [n, silence]
        liste.write_text("".join(f"file '{m.resolve()}'\n" for m in morceaux), encoding="utf-8")
        mp3 = sortie / f"voix-{lettre}-{lg}.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(liste),
                        "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-b:a", "160k", str(mp3)], check=True)
        lignes.append(f"voix-{lettre}-{lg}.mp3 : {v}")
for f in sortie.glob("_*"):
    f.unlink()
(sortie / "CORRESPONDANCE.txt").write_text(
    "À ouvrir APRÈS l'écoute (écoute à l'aveugle).\n\n" + "\n".join(sorted(lignes)) + "\n", encoding="utf-8")
print("\n".join(sorted(lignes)))
