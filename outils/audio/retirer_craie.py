"""Retire les sons de craie et de crayon d'une vidéo manga déjà rendue (DEC-123, JG, 25/12/2026).

Ni la voix ni les images ne sont refaites : le moteur posait toujours les deux mêmes enregistrements
(`empreintes/craie.mp3`, `empreintes/crayon.mp3`). L'outil les retrouve dans la piste (corrélation), estime comment
chacun a été transformé (volume, normalisation), le soustrait, et recopie l'image telle quelle. Durée, chapitres et
sous-titres ne changent pas.

    python outils/audio/retirer_craie.py video.mp4 sortie.mp4 [--narration narration.wav]
    python outils/audio/retirer_craie.py video.mp4 --compter        # ne fait que compter

`--narration` : piste d'origine du rendu (avant compression), meilleure source si elle existe encore ; elle est
nettoyée sur place. Dépendances : numpy, scipy, ffmpeg.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from scipy.linalg import solve_toeplitz
from scipy.signal import butter, find_peaks, lfilter, oaconvolve, sosfiltfilt

SR = 48000
EMPREINTES = Path(__file__).resolve().parent / "empreintes"
NOMS = ("craie", "crayon")
SEUIL = 0.10            # vraie occurrence : 0,3 à 0,7 ; hasard : écart-type 0,003
RETARDS = 24            # filtre estimé : ± 24 échantillons
NOEUD = SR // 5         # volume estimé tous les 0,2 s (la normalisation peut varier)


def lire(chemin: Path) -> np.ndarray:
    brut = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(chemin), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le",
                           "-"], capture_output=True, check=True).stdout
    return np.frombuffer(brut, np.float32).astype(np.float64)


def empreinte(nom: str) -> np.ndarray:
    x = lire(EMPREINTES / f"{nom}.mp3")
    return 0.12 * x / np.abs(x).max()          # même niveau que l'ancien moteur


_BANDE = butter(4, [1500, 14000], "bandpass", fs=SR, output="sos")


def _egaliser(x: np.ndarray) -> np.ndarray:
    """Bande où la voix est faible, à volume local constant."""
    f = sosfiltfilt(_BANDE, x)
    c = np.concatenate([[0.0], np.cumsum(f ** 2)])
    n = np.arange(len(f))
    a, b = np.maximum(n - 1200, 0), np.minimum(n + 1200, len(f))
    return f / (np.sqrt(np.maximum((c[b] - c[a]) / (b - a), 0)) + 1e-4)


def reperer(x: np.ndarray, seuil: float = SEUIL) -> list[tuple[int, str, float]]:
    """(échantillon, nom, ressemblance) de chaque son, dans l'ordre. Par tranches d'une minute (mémoire bornée)."""
    trouves = []
    if len(x) < SR // 10:
        return trouves
    modeles = {nom: _egaliser(empreinte(nom)) for nom in NOMS}
    marge, bord, tranche = 2 * SR, SR // 5, 60 * SR     # marge : un son coupé au début ou à la fin est aussi repéré
    portee = max(len(h) for h in modeles.values())
    for debut in range(-marge, len(x), tranche):
        a, b = max(0, debut - bord), min(len(x), debut + tranche + portee + bord)
        seg = _egaliser(x[a:b]) if b - a > SR // 10 else np.zeros(max(0, b - a))
        plein = np.zeros(tranche + portee + 2 * bord)       # plein[0] correspond à l'échantillon debut - bord
        plein[a - (debut - bord):b - (debut - bord)] = seg
        for nom, h in modeles.items():
            c = oaconvolve(plein, h[::-1], "valid") / len(h)
            pics, _ = find_peaks(c, height=seuil, distance=2000)
            trouves += [(int(p) + debut - bord, nom, float(c[p])) for p in pics if bord <= p < bord + tranche]
    return sorted(trouves)


def _blanchir(seg: np.ndarray, ordre: int = 32) -> np.ndarray:
    """Coefficients d'un filtre qui aplatit le spectre du passage : la voix pèse alors peu dans l'estimation."""
    r = np.array([seg[: len(seg) - k] @ seg[k:] for k in range(ordre + 1)]) / len(seg)
    r[0] = r[0] * 1.001 + 1e-10
    return np.concatenate([[1.0], -solve_toeplitz(r[:-1], r[1:])])


def _estimer(seg: np.ndarray, h: np.ndarray) -> np.ndarray:
    """Le son `h` tel qu'il est dans `seg` (même longueur) : filtre court, puis volume qui varie lentement."""
    b = _blanchir(seg)
    cible = lfilter(b, 1, seg)

    def resoudre(colonnes: np.ndarray) -> np.ndarray:
        w = lfilter(b, 1, colonnes, axis=1)
        g = w @ w.T
        g[np.diag_indices_from(g)] += 1e-4 * np.trace(g) / len(g) + 1e-15
        return np.linalg.solve(g, w @ cible)

    decales = np.stack([np.roll(h, k) for k in range(-RETARDS, RETARDS + 1)])
    y = resoudre(decales) @ decales
    n = max(2, len(h) // NOEUD + 1)
    noeuds = np.linspace(0, len(h) - 1, n)
    t = np.arange(len(h))
    tentes = np.stack([np.interp(t, noeuds, np.eye(n)[i]) for i in range(n)])
    volume = np.clip(resoudre(tentes * y) @ tentes, 0, 3)
    return volume * y


def retirer(x: np.ndarray, passes: int = 3) -> tuple[np.ndarray, list]:
    """Soustrait chaque son ; plusieurs passes, car deux lignes proches ont des sons qui se chevauchent."""
    sons = reperer(x)
    marge = 3 * SR
    y = np.concatenate([np.zeros(marge), x, np.zeros(marge)])
    # 0,1 s de silence de part et d'autre : le filtre estimé peut avancer ou retarder le son
    modeles = {nom: np.pad(empreinte(nom), SR // 10) for nom in {s[1] for s in sons}}
    parts: dict[int, np.ndarray] = {}
    portee = 2.4 * SR
    seuls = {i for i, s in enumerate(sons) if all(abs(s[0] - v[0]) > portee for v in sons[max(0, i - 1):i] + sons[i + 1:i + 2])}
    for passe in range(passes):
        for i, (debut, nom, _r) in enumerate(sons):
            if passe and i in seuls:
                continue                        # rien ne le chevauche : une passe suffit
            h = modeles[nom]
            a = debut + marge - SR // 10
            seg = y[a:a + len(h)]
            if i in parts:
                seg += parts[i]                 # vue sur y : on remet le son avant de le réestimer
            dedans = np.zeros(len(h))
            dedans[max(0, marge - a):max(0, min(len(h), marge + len(x) - a))] = 1.0
            parts[i] = _estimer(seg, h * dedans) * dedans
            seg -= parts[i]
    return y[marge:marge + len(x)], sons


def ecrire(x: np.ndarray, chemin: Path) -> None:
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def nettoyer(video: Path, sortie: Path, narration: Path | None = None) -> dict:
    source = narration or video
    x = lire(source)
    propre, sons = retirer(x)
    # Il peut rester une trace infime (vers -50 dB, ou sous le jingle) : échec seulement si un son garde plus de la
    # moitié de sa ressemblance d'origine, ou s'il n'avait pas été vu.
    traces = reperer(propre) if sons else []
    restants = [t for t in traces if not any(abs(t[0] - s[0]) < SR // 100 and t[1] == s[1] and t[2] < s[2] / 2
                                             for s in sons)]
    bilan = {"video": str(video), "craie": sum(s[1] == "craie" for s in sons),
             "crayon": sum(s[1] == "crayon" for s in sons), "restants": len(restants), "traces": len(traces)}
    if not sons:
        return bilan
    wav = narration or sortie.with_suffix(".nettoye.wav")
    ecrire(propre, wav)
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(video), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(sortie)], check=True)
    if narration is None:
        wav.unlink()
    return bilan


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("video", type=Path)
    p.add_argument("sortie", type=Path, nargs="?")
    p.add_argument("--narration", type=Path)
    p.add_argument("--compter", action="store_true")
    a = p.parse_args()
    if a.compter:
        sons = reperer(lire(a.video))
        print(json.dumps({"video": str(a.video), **{n: sum(s[1] == n for s in sons) for n in NOMS},
                          "instants": [round(s[0] / SR, 1) for s in sons]}, ensure_ascii=False))
        return 0
    if not a.sortie or a.sortie.resolve() == a.video.resolve():
        p.error("une sortie différente de l'entrée est nécessaire")
    bilan = nettoyer(a.video, a.sortie, a.narration)
    print(json.dumps(bilan, ensure_ascii=False))
    return 1 if bilan["restants"] else 0


if __name__ == "__main__":
    sys.exit(main())
