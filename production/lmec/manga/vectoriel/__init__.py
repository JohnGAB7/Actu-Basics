"""Pages vectorielles du manga (DEC-059, DEC-061, DEC-062) : graphiques, formules et figures tracés trait par trait
avec Manim, à l'intérieur d'une page manga (bandeau, cases, personnages, bulles dessinés par le moteur).

Type de page `vecto` : champs `animation` (nom d'une animation de `animations.py`), `donnees` (textes {fr, en}
admis), `etapes` (instants [réplique, fraction] de chaque étape, facultatif : sinon une étape par réplique),
facultatifs : titre, sous_titre, perso, bulle + a_bulle, cartouche + a_cartouche, pleine (sans case latérale).

Manim tourne dans son propre environnement Python (dépendances incompatibles avec la voix) : variable
`LMEC_MANIM_PYTHON`, sinon l'interpréteur courant s'il sait importer manim. Le rendu se fait au moment où la page
est dessinée pour la première fois, quand les durées réelles de la voix sont connues : chaque étape de l'animation
démarre exactement sur son instant de voix. Les images (PNG transparentes) sont gardées dans un cache indexé par
l'empreinte de la demande et du code des animations.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image

from ..pages import G, M, PageInvalide, bulle, centre, clip, ref, tr, vivant
from ..pages_donnees import _titre
from ..scene import Case, Element, Plan, L, H, FPS
from .. import encre as E
from .catalogue import ANIMATIONS

ICI = Path(__file__).resolve().parent
CACHE = Path(os.environ.get("LMEC_VECTO_CACHE", ICI.parents[3] / ".cache-vectoriel"))


def traduire(v, lg: str):
    """Résout récursivement les textes {fr, en} des données."""
    if isinstance(v, dict):
        if set(v) <= {"fr", "en"} and lg in v:
            return v[lg]
        return {k: traduire(x, lg) for k, x in v.items()}
    if isinstance(v, list):
        return [traduire(x, lg) for x in v]
    return v


def python_manim() -> str | None:
    exe = os.environ.get("LMEC_MANIM_PYTHON")
    if exe:
        return exe
    try:
        import manim  # noqa: F401
        return sys.executable
    except Exception:
        return None


def empreinte_code() -> str:
    h = hashlib.sha256()
    for f in sorted(ICI.glob("*.py")):
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


class Clip:
    """Sprite animé : l'image de l'animation vectorielle à l'instant u de la page (rendue au premier appel)."""

    def __init__(self, plan: Plan, demande: dict, zone: tuple, refs: list[tuple]):
        self.plan, self.demande, self.zone, self.refs = plan, demande, zone, refs
        self.dossier: Path | None = None
        self.n = 0

    def instants(self) -> list[float]:
        return [self.plan.instant(r) for r in self.refs]

    def preparer(self) -> None:
        if self.dossier is not None:
            return
        demande = dict(self.demande, debuts=[round(t, 3) for t in self.instants()],
                       duree=round(self.plan.duree, 3), zone=list(self.zone), fps=FPS, largeur=L, hauteur=H)
        texte = json.dumps(demande, sort_keys=True, ensure_ascii=False)
        cle = hashlib.sha256((texte + empreinte_code()).encode()).hexdigest()[:20]
        dossier = CACHE / cle
        if not (dossier / "fini").exists():
            exe = python_manim()
            if not exe:
                raise RuntimeError("page vectorielle : Manim introuvable (installer manim ou définir LMEC_MANIM_PYTHON)")
            dossier.mkdir(parents=True, exist_ok=True)
            (dossier / "demande.json").write_text(texte, encoding="utf-8")
            r = subprocess.run([exe, str(ICI / "rendu_manim.py"), str(dossier / "demande.json"), str(dossier)],
                               capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(f"page vectorielle « {self.demande['animation']} » : rendu Manim impossible\n"
                                   + (r.stderr or r.stdout)[-3000:])
            (dossier / "fini").write_text("ok")
        self.dossier = dossier
        self.n = len(list(dossier.glob("f*.png")))
        if not self.n:
            raise RuntimeError("page vectorielle : aucune image produite")

    @lru_cache(maxsize=4)
    def _image(self, i: int) -> Image.Image:
        return Image.open(self.dossier / f"f{i:05d}.png").convert("RGBA")

    def __call__(self, u: float) -> Image.Image:
        self.preparer()
        return self._image(min(self.n - 1, max(0, int(round(u * FPS)))))


def page_vecto(d: dict, lg: str) -> Plan:
    nom = d.get("animation")
    if nom not in ANIMATIONS:
        raise PageInvalide(f"vecto : animation inconnue « {nom} » ({', '.join(sorted(ANIMATIONS))})")
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    pleine = bool(d.get("pleine"))
    A = (M, haut, L - M if pleine else 1440, H - M)
    B = (1440 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0))] + ([] if pleine else [Case(B, (-1, 0.2), trame=True)])
    donnees = traduire(d.get("donnees", {}), lg)
    n_etapes = ANIMATIONS[nom](donnees)          # contrôle des données ; nombre d'étapes de l'animation
    nr = len(p.repliques)
    refs = [ref(x, (0, 0.0)) for x in d["etapes"]] if "etapes" in d else \
        [(min(i, nr - 1), 0.05 if i < nr else 0.6) for i in range(n_etapes)]
    if len(refs) != n_etapes:
        raise PageInvalide(f"vecto « {nom} » : {n_etapes} étape(s) attendue(s), {len(refs)} instant(s) donné(s)")
    for r in refs:
        if r[0] >= nr:
            raise PageInvalide(f"vecto « {nom} » : instant {list(r)} au-delà des {nr} répliques")
    zone = clip(A)
    demande = {"animation": nom, "donnees": donnees, "langue": lg, "bas": 130 if d.get("cartouche") else 0}
    sprite = Clip(p, demande, zone, refs)
    p.elements.append(Element(sprite, (L / 2, H / 2), (-1, 0.0), "aucun", 0.0, clip=zone))
    if not pleine:
        p.elements.append(Element(vivant(d.get("perso", "cubo-montre"), 300), (centre(B)[0], B[3] - 165), (-1, 0.3),
                                  "glisse", clip=clip(B)))
        if d.get("bulle"):
            p.elements.append(Element(bulle(tr(d["bulle"], lg), 44, 300, queue=(0.5, 1.15)),
                                      (centre(B)[0], B[1] + 200), ref(d.get("a_bulle"), (nr - 1, 0.3)), "pop",
                                      son="pop"))
    if d.get("cartouche"):
        p.elements.append(Element(E.cartouche(tr(d["cartouche"], lg), 40, (A[2] - A[0]) - 120),
                                  ((A[0] + A[2]) / 2, A[3] - 60), ref(d.get("a_cartouche"), (nr - 1, 0.5)), "glisse"))
    return p


TYPES_VECTO = {"vecto": page_vecto}
