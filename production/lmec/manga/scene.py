"""Moteur du style manga (intégré à lmec, DEC-039) : plans (pages de cases), éléments animés calés sur la voix, rendu image
par image, piste audio, sous-titres et planche de contrôle.

Un plan = une page de cases + des répliques de voix off. Chaque élément apparaît à un instant donné
EN RÉPLIQUES : (k, f) = début de la réplique k du plan + f × sa durée. L'image suit donc la voix quelle
que soit la durée réelle de la synthèse (Chatterbox sur GitHub Actions, ou voix de test en local).
"""
from __future__ import annotations

import math
import random
import subprocess
import wave
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image, ImageDraw

from . import encre as E

L, H, FPS = 1920, 1080, 30
AVANT, ECART, APRES = 0.55, 0.30, 0.45      # secondes : avant la 1re réplique, entre répliques, après la dernière
TRANSITION = 0.32


def ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def rebond(x: float) -> float:
    """0 → 1 avec léger dépassement (bulle qui « saute »)."""
    x = min(1.0, max(0.0, x))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


@dataclass
class Element:
    sprite: Image.Image | Callable[[float], Image.Image]
    pos: tuple[float, float] | Callable[[float], tuple[float, float]]   # centre, en pixels
    t: tuple[int, float] = (0, 0.0)
    anim: str = "pop"            # pop | fondu | balayage | tampon | glisse | aucun
    duree: float = 0.30
    clip: tuple[int, int, int, int] | None = None
    fin: tuple[int, float] | None = None
    tremble: float = 0.0         # amplitude (px) d'un tremblement continu
    son: str | None = None       # bruitage au moment de l'apparition : tampon | tadam | tic | pop


@dataclass
class Case:
    rect: tuple[int, int, int, int]
    t: tuple[int, float] = (0, 0.0)
    fond: tuple = E.CASE
    trame: bool = False
    trame_opacite: int = 60
    bord: int = 7


@dataclass
class Plan:
    repliques: list[str]
    cases: list[Case] = field(default_factory=list)
    elements: list[Element] = field(default_factory=list)
    pauses: dict[int, float] = field(default_factory=dict)    # pause (s) APRÈS la réplique k
    avant: float = AVANT          # silence avant la 1re réplique (allongé pour laisser passer un jingle)
    sons: list = field(default_factory=list)   # bruitages posés sur la page : (instant, nom, volume)
    ambiance: str | None = None   # son d'ambiance (assets/sons/manga/<nom>.wav|mp3|ogg), très bas sous la voix
    # calculé
    debuts: list[float] = field(default_factory=list)
    durees: list[float] = field(default_factory=list)
    duree: float = 0.0

    def caler(self, durees_voix: list[float]) -> None:
        t = self.avant
        self.debuts, self.durees = [], []
        for k, d in enumerate(durees_voix):
            self.debuts.append(t)
            self.durees.append(d)
            t += d + ECART + self.pauses.get(k, 0.0)
        self.duree = t - ECART + APRES

    def parle_a(self, t: float) -> bool:
        """Vrai si une réplique est en cours à l'instant t de la page."""
        return any(d <= t <= d + du for d, du in zip(self.debuts, self.durees))

    def instant(self, ref: tuple) -> float:
        """(k, f) : début de la réplique k + f × sa durée ; (k, f, s) : idem + s secondes ; k < 0 : f secondes."""
        k, f, *s = ref
        if k < 0:
            return max(0.0, f)
        return self.debuts[k] + f * self.durees[k] + (s[0] if s else 0.0)


def _case_sprite(c: Case) -> Image.Image:
    x0, y0, x1, y1 = c.rect
    w, h = x1 - x0, y1 - y0
    im = Image.new("RGBA", (w + 12, h + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w + 8, h + 8], fill=E.ENCRE + (60,))               # ombre légère de la case
    d.rectangle([0, 0, w, h], fill=E.ENCRE + (255,))
    d.rectangle([c.bord, c.bord, w - c.bord, h - c.bord], fill=tuple(c.fond) + (255,))
    if c.trame:
        t = E.trame(w - 2 * c.bord, h - 2 * c.bord, opacite=c.trame_opacite)
        im.alpha_composite(t, (c.bord, c.bord))
    return im


def _coller(base: Image.Image, sprite: Image.Image, cx: float, cy: float, clip=None, alpha: float = 1.0) -> None:
    if alpha <= 0.01:
        return
    if alpha < 0.999:
        sprite = sprite.copy()
        sprite.putalpha(sprite.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = int(round(cx - sprite.width / 2)), int(round(cy - sprite.height / 2))
    zx0, zy0, zx1, zy1 = clip if clip else (0, 0, base.width, base.height)
    sx0, sy0 = max(zx0 - x, 0), max(zy0 - y, 0)
    sx1, sy1 = min(zx1 - x, sprite.width), min(zy1 - y, sprite.height)
    if sx1 <= sx0 or sy1 <= sy0:
        return
    base.alpha_composite(sprite.crop((sx0, sy0, sx1, sy1)), (x + sx0, y + sy0))


def _fond_page() -> Image.Image:
    im = Image.new("RGBA", (L, H), E.PAPIER + (255,))
    rnd = random.Random(1)
    px = im.load()
    # grain de papier très léger
    for _ in range(9000):
        x, y = rnd.randrange(L), rnd.randrange(H)
        v = rnd.randrange(-10, 4)
        r, g, b, a = px[x, y]
        px[x, y] = (r + v, g + v, b + v, 255)
    return im


class Rendu:
    def __init__(self, plans: list[Plan]):
        self.plans = plans
        self.page = _fond_page()
        self._cases = {}

    def image(self, p: Plan, t: float) -> Image.Image:
        im = self.page.copy()
        for c in p.cases:
            t0 = p.instant(c.t)
            if t < t0:
                continue
            x = ease((t - t0) / 0.28)
            sp = self._cases.setdefault(id(c), _case_sprite(c))
            x0, y0, x1, y1 = c.rect
            dec = (1 - x) * 40
            _coller(im, sp, x0 + sp.width / 2 + dec * 0, y0 + sp.height / 2 + dec, alpha=x)
        for e in p.elements:
            t0 = p.instant(e.t)
            if t < t0:
                continue
            u = t - t0
            sp = e.sprite(u) if callable(e.sprite) else e.sprite
            cx, cy = e.pos(u) if callable(e.pos) else e.pos
            alpha, echelle = 1.0, 1.0
            k = u / e.duree if e.duree else 1.0
            if e.anim == "pop":
                echelle = 0.55 + 0.45 * rebond(k)
                alpha = min(1.0, k * 3)
            elif e.anim == "fondu":
                alpha = ease(k)
            elif e.anim == "glisse":
                cy += (1 - ease(k)) * 60
                alpha = ease(k)
            elif e.anim == "tampon":
                echelle = 1 + 1.2 * (1 - ease(k))
                alpha = min(1.0, k * 2.5)
                if 1 < k < 2.2:
                    cx += math.sin(u * 90) * 6 * (2.2 - k)
            elif e.anim == "balayage" and k < 1:
                w = max(1, int(sp.width * ease(k)))
                sp = sp.crop((0, 0, w, sp.height))
                cx -= (e.sprite(u) if callable(e.sprite) else e.sprite).width / 2 - w / 2
            if e.fin is not None:
                tf = p.instant(e.fin)
                if t >= tf:
                    alpha *= max(0.0, 1 - (t - tf) / 0.3)
            if e.tremble:
                cx += math.sin(u * 37) * e.tremble
                cy += math.cos(u * 29) * e.tremble
            if abs(echelle - 1) > 0.01:
                sp = sp.resize((max(1, int(sp.width * echelle)), max(1, int(sp.height * echelle))), Image.BILINEAR)
            _coller(im, sp, cx, cy, e.clip, alpha)
        return im

    def camera(self, im: Image.Image, p: Plan, t: float) -> Image.Image:
        z = 1 + 0.018 * (t / max(p.duree, 0.1))
        if z <= 1.001:
            return im
        w, h = L / z, H / z
        x0, y0 = (L - w) / 2, (H - h) / 2
        return im.resize((L, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))

    def video(self, sortie: Path, audio: Path | None) -> None:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{H}",
               "-r", str(FPS), "-i", "-"]
        if audio:
            cmd += ["-i", str(audio), "-c:a", "aac", "-b:a", "192k", "-shortest"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                str(sortie)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        precedente = None
        for p in self.plans:
            n = int(round(p.duree * FPS))
            for i in range(n):
                t = i / FPS
                im = self.camera(self.image(p, t), p, t).convert("RGB")
                if precedente is not None and t < TRANSITION:
                    im = _transition(precedente, im, t / TRANSITION)
                proc.stdin.write(im.tobytes())
            precedente = im
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("ffmpeg a échoué")


def _transition(avant: Image.Image, apres: Image.Image, x: float) -> Image.Image:
    """Coup de pinceau : une bande d'encre oblique balaie l'écran ; derrière elle, la nouvelle page."""
    x = ease(x)
    bord = -300 + x * (L + 700)
    masque = Image.new("L", (L, H), 0)
    d = ImageDraw.Draw(masque)
    d.polygon([(0, 0), (bord, 0), (bord - 260, H), (0, H)], fill=255)
    out = Image.composite(apres, avant, masque)
    d2 = ImageDraw.Draw(out)
    d2.polygon([(bord, 0), (bord + 90, 0), (bord - 170, H), (bord - 260, H)], fill=E.ENCRE)
    d2.polygon([(bord + 110, 0), (bord + 130, 0), (bord - 130, H), (bord - 150, H)], fill=E.OR)
    return out


# ---------------------------------------------------------------- audio
def lire_wav_48k(chemin: Path) -> np.ndarray:
    brut = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(chemin), "-f", "s16le", "-ac", "1", "-ar", "48000", "-"],
                          capture_output=True, check=True).stdout
    return np.frombuffer(brut, dtype=np.int16).astype(np.float32) / 32768


SONS = Path(__file__).resolve().parents[3] / "assets/sons/manga"


def _lire_son(chemin: Path, sr: int = 48000) -> np.ndarray:
    brut = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(chemin), "-ac", "1", "-ar", str(sr), "-f", "s16le",
                           "-"], check=True, capture_output=True).stdout
    return np.frombuffer(brut, dtype=np.int16).astype(np.float64) / 32768


def bruitage(nom: str) -> np.ndarray:
    sr = 48000
    for ext in ("wav", "mp3", "ogg"):              # un enregistrement libre de droits (assets/sons/manga) l'emporte
        if (SONS / f"{nom}.{ext}").exists():
            x = _lire_son(SONS / f"{nom}.{ext}")
            pic = float(np.abs(x).max()) or 1.0
            return 0.12 / pic * x
    rnd = np.random.default_rng(5)
    if nom == "souffle":
        n = int(0.35 * sr)
        x = rnd.normal(0, 1, n)
        x = np.convolve(x, np.ones(40) / 40, mode="same")
        env = np.sin(np.linspace(0, np.pi, n)) ** 2
        return 0.10 * x * env
    if nom == "tampon":
        n = int(0.25 * sr)
        t = np.arange(n) / sr
        return 0.35 * np.sin(2 * np.pi * 85 * t) * np.exp(-t * 22) + 0.05 * rnd.normal(0, 1, n) * np.exp(-t * 40)
    if nom == "tic":
        n = int(0.06 * sr)
        t = np.arange(n) / sr
        return 0.18 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90)
    if nom == "pop":
        n = int(0.08 * sr)
        t = np.arange(n) / sr
        return 0.08 * np.sin(2 * np.pi * (500 + 900 * t / 0.08) * t) * np.exp(-t * 40)
    if nom == "crayon":                      # crayon sur papier : bruit aigu, coups de trait irréguliers
        n = int(1.6 * sr)
        t = np.arange(n) / sr
        x = rnd.normal(0, 1, n)
        x = x - np.convolve(x, np.ones(6) / 6, mode="same")          # garde les aigus (frottement)
        traits = 0.5 + 0.5 * np.sin(2 * np.pi * 3.1 * t + 2 * np.sin(2 * np.pi * 0.7 * t))
        env = np.minimum(1, t / 0.08) * np.minimum(1, (1.6 - t) / 0.3)
        return 0.035 * x * traits ** 2 * env
    if nom == "craie":                       # craie sur ardoise : petits coups secs et un léger crissement
        n = int(1.4 * sr)
        t = np.arange(n) / sr
        x = rnd.normal(0, 1, n)
        x = x - np.convolve(x, np.ones(4) / 4, mode="same")
        coups = np.zeros(n)
        for debut in np.cumsum(rnd.uniform(0.06, 0.16, 14)):
            a = int(debut * sr)
            if a < n:
                m = min(n - a, int(0.07 * sr))
                coups[a:a + m] += np.exp(-np.arange(m) / (0.02 * sr))
        crisse = 0.25 * np.sin(2 * np.pi * 2600 * t) * (rnd.random(n) < 0.002).cumsum() % 2
        env = np.minimum(1, t / 0.05) * np.minimum(1, (1.4 - t) / 0.25)
        return 0.05 * (x * coups + 0.02 * crisse) * env
    if nom == "tadam":
        parts = []
        for f, d in ((659.3, 0.13), (987.8, 0.5)):
            t = np.arange(int(d * sr)) / sr
            parts.append(0.13 * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5))
        return np.concatenate(parts)
    return np.zeros(1)


def ambiance(nom: str, duree: float, sr: int = 48000) -> np.ndarray:
    """Ambiance libre de droits (provenance dans le .txt voisin), bouclée sur la durée de la page, en fondu à
    l'entrée et à la sortie, à un niveau très bas (la voix reste seule au premier plan)."""
    chemins = [SONS / f"{nom}.{ext}" for ext in ("wav", "mp3", "ogg")]
    chemin = next((c for c in chemins if c.exists()), None)
    if chemin is None:
        raise FileNotFoundError(f"ambiance introuvable : assets/sons/manga/{nom}")
    x = _lire_son(chemin, sr)
    n = int(duree * sr)
    if not len(x) or not n:
        return np.zeros(1)
    x = np.tile(x, n // len(x) + 1)[:n]
    rms = float(np.sqrt(np.mean(x ** 2))) or 1.0
    f = min(int(0.8 * sr), n // 2)
    env = np.ones(n)
    env[:f] = np.linspace(0, 1, f)
    env[n - f:] = np.linspace(1, 0, f)
    return min(0.018 / rms, 4.0) * x * env           # gain plafonné : une ambiance presque muette ne devient pas un souffle


def piste_audio(plans: list[Plan], voix: list[list[np.ndarray]], sortie: Path) -> None:
    sr = 48000
    total = sum(p.duree for p in plans)
    piste = np.zeros(int(total * sr) + sr)
    t_plan = 0.0
    for i, (p, lignes) in enumerate(zip(plans, voix)):
        if i:
            s = bruitage("souffle")
            a = int(t_plan * sr)
            piste[a:a + len(s)] += s
        for quand, nom, volume in p.sons:
            s = bruitage(nom) * volume
            a = int((t_plan + p.instant(quand)) * sr)
            piste[a:a + len(s)] += s[:max(0, len(piste) - a)]
        if p.ambiance:
            s = ambiance(p.ambiance, p.duree)
            a = int(t_plan * sr)
            piste[a:a + len(s)] += s
        for d, x in zip(p.debuts, lignes):
            a = int((t_plan + d) * sr)
            piste[a:a + len(x)] += x
        for e in p.elements:
            if e.son:
                s = bruitage(e.son)
                a = int((t_plan + p.instant(e.t)) * sr)
                piste[a:a + len(s)] += s
        t_plan += p.duree
    piste = np.clip(piste, -1, 1)
    with wave.open(str(sortie), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((piste * 32767).astype(np.int16).tobytes())


def srt(plans: list[Plan], sortie: Path) -> None:
    def ts(x):
        h, r = divmod(x, 3600)
        m, s = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
    lignes, n, t_plan = [], 1, 0.0
    for p in plans:
        for d, du, txt in zip(p.debuts, p.durees, p.repliques):
            lignes.append(f"{n}\n{ts(t_plan + d)} --> {ts(t_plan + d + du)}\n{txt}\n")
            n += 1
        t_plan += p.duree
    sortie.write_text("\n".join(lignes), encoding="utf-8")
