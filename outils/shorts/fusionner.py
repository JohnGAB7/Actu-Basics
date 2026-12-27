"""Shorts longs (JG, 20/12/2026) : deux Shorts de moins de 3 min par leçon au lieu de quatre.

Chaque Short long réunit deux Shorts déjà rendus : le premier perd sa carte de fin (le silence final, où s'affiche
« Cours complet… lien dans la bio »), le second est gardé entier. Réencodage unique en H.264 / AAC 48 kHz.

Usage : python fusionner.py <dossier_sources> <dossier_sortie> <plan.yaml>
plan.yaml : liste de {sortie: nom.mp4, parties: [a.mp4, b.mp4, ...]}
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

DUREE_MAX = 179.0


def duree(f: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def fin_de_voix(f: Path) -> float:
    """Début du dernier silence qui va jusqu'à la fin (la carte de fin), sinon la durée complète."""
    d = duree(f)
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(f), "-af", "silencedetect=n=-35dB:d=1.0", "-f", "null", "-"],
                       capture_output=True, text=True)
    debuts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fins = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    if debuts and (len(fins) < len(debuts) or fins[-1] >= d - 0.3):
        return min(d, debuts[-1] + 0.4)
    return d


def fusionner(parties: list[Path], sortie: Path) -> float:
    coupes = [fin_de_voix(p) for p in parties[:-1]] + [duree(parties[-1])]
    entrees, filtres = [], []
    for i, (p, t) in enumerate(zip(parties, coupes)):
        entrees += ["-i", str(p)]
        filtres.append(f"[{i}:v]trim=0:{t:.3f},setpts=PTS-STARTPTS,scale=1080:1920,fps=30,format=yuv420p[v{i}];"
                       f"[{i}:a]atrim=0:{t:.3f},asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
    n = len(parties)
    graphe = ";".join(filtres) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *entrees, "-filter_complex", graphe, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return duree(sortie)


def main() -> int:
    src, out, plan = Path(sys.argv[1]), Path(sys.argv[2]), yaml.safe_load(open(sys.argv[3]))
    out.mkdir(parents=True, exist_ok=True)
    erreurs = 0
    for item in plan:
        d = fusionner([src / p for p in item["parties"]], out / item["sortie"])
        ok = d <= DUREE_MAX
        erreurs += not ok
        print(f"{item['sortie']} : {d:.1f} s {'OK' if ok else 'TROP LONG (> 179 s)'}")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
