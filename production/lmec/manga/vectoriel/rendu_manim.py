"""Rendu Manim d'une page vectorielle (lancé par __init__.Clip dans l'environnement Python de Manim).

    python rendu_manim.py demande.json dossier

Écrit dossier/f00000.png, f00001.png… : images 1920 × 1080 transparentes, une par image de la vidéo, sur toute la
durée de la page. Chaque étape de l'animation démarre à l'instant `debuts[i]` (secondes depuis le début de la page)
et dure jusqu'à l'étape suivante au plus. Ce fichier ne dépend que de Manim, numpy et matplotlib.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
POLICES = ICI.parents[2] / "polices"

ENCRE, OR, BLEU, ALERTE, GRIS, CASE, BLANC = "#0B1526", "#F2B134", "#3E7CB1", "#E66000", "#969EAA", "#FFFDF8", "#FFFFFF"
TEINTES = {"encre": ENCRE, "or": OR, "bleu": BLEU, "alerte": ALERTE, "gris": GRIS, "blanc": BLANC}


def main(chemin_demande: str, dossier: str) -> None:
    import manim as mn
    import manimpango
    demande = json.loads(Path(chemin_demande).read_text(encoding="utf-8"))
    for f in ("ComicNeue-Bold.ttf", "Bangers-Regular.ttf"):
        manimpango.register_font(str(POLICES / f))
    sortie = Path(dossier)
    travail = Path(tempfile.mkdtemp(prefix="vecto-"))
    cfg = mn.config
    cfg.pixel_width, cfg.pixel_height = demande["largeur"], demande["hauteur"]
    cfg.frame_rate = demande["fps"]
    cfg.transparent = True
    cfg.format = "mov"                     # vidéo transparente, découpée ensuite en images
    cfg.media_dir = str(travail)
    cfg.disable_caching = True
    cfg.verbosity = "WARNING"
    cfg.progress_bar = "none"

    sys.path.insert(0, str(ICI))
    import animations                      # noqa: E402  (même dossier)

    outils = Outils(mn, demande)

    class Page(mn.Scene):
        def construct(self):
            outils.scene = self
            etapes = animations.ANIMATIONS[demande["animation"]](outils, demande["donnees"])
            debuts, duree = demande["debuts"], demande["duree"]
            if len(etapes) != len(debuts):
                raise SystemExit(f"{len(etapes)} étapes, {len(debuts)} instants")
            t = 0.0
            for i, etape in enumerate(etapes):
                if debuts[i] - t > 1 / cfg.frame_rate:
                    self.wait(debuts[i] - t)
                    t = debuts[i]
                fin = debuts[i + 1] if i + 1 < len(debuts) else duree
                dispo = max(0.25, fin - t - 0.1)
                t += outils.jouer(etape, dispo)
            if duree - t > 1 / cfg.frame_rate:
                self.wait(duree - t)

    Page().render()
    films = [f for f in travail.rglob("*.mov") if "partial" not in str(f)]
    if not films:
        raise SystemExit("Manim n'a produit aucune vidéo")
    sortie.mkdir(parents=True, exist_ok=True)
    import subprocess
    # Manim livre des couleurs prémultipliées par l'opacité : sans la correction, tout fondu passait par du gris.
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(films[0]), "-vf", "format=gbrap,unpremultiply=inplace=1",
                    "-pix_fmt", "rgba", "-start_number", "0", str(sortie / "f%05d.png")], check=True)
    shutil.rmtree(travail, ignore_errors=True)


def nettoyer_svg(chemin: Path) -> None:
    """Retire les glyphes vides (espaces de \\text{…}) : un <path> sans tracé fait échouer la lecture du SVG."""
    import re
    t = chemin.read_text(encoding="utf-8")
    vides = re.findall(r'<path id="([^"]+)"(?![^>]*\bd=)[^>]*/>', t)
    for i in vides:
        t = re.sub(r'<path id="%s"[^>]*/>' % re.escape(i), "", t)
        t = re.sub(r'<use xlink:href="#%s"[^>]*/>' % re.escape(i), "", t)
    chemin.write_text(t, encoding="utf-8")


class Suite(list):
    """Étape faite de plusieurs temps joués à la suite (listes d'animations, ou nombre = pause de ce poids)."""


class Outils:
    Suite = Suite

    """Boîte à outils des animations : coordonnées en pixels, textes (police BD), formules (mathtext stix)."""

    def __init__(self, mn, demande: dict):
        self.mn, self.d, self.scene = mn, demande, None
        self.lg = demande["langue"]
        x0, y0, x1, y1 = demande["zone"]                 # intérieur de la case, en pixels
        self.zone = (x0, y0, x1, y1 - demande.get("bas", 0))   # moins la bande du cartouche
        self.u = mn.config.frame_width / demande["largeur"]
        self._svg = Path(tempfile.mkdtemp(prefix="formules-"))

    # -- coordonnées
    def px(self, x: float, y: float):
        import numpy as np
        W, H = self.d["largeur"], self.d["hauteur"]
        return np.array([(x - W / 2) * self.u, (H / 2 - y) * self.u, 0.0])

    def lg_px(self, n: float) -> float:
        return n * self.u

    # -- textes
    def texte(self, s: str, taille: float = 40, couleur: str = ENCRE, police: str = "Comic Neue"):
        return self.mn.Text(str(s), font=police, color=couleur, weight=self.mn.BOLD, font_size=taille * 0.84)

    def formule(self, tex: str, hauteur: float = 60, couleur: str = ENCRE, taille: float | None = None):
        """Formule mathtext. hauteur : la boîte entière mesure `hauteur` px ; taille : corps de police en px
        (même échelle pour tous les morceaux d'une ligne, signes « = » et « + » compris)."""
        if taille is not None:
            m = self._svg_mob(tex, couleur, None)
            return m.scale(self.lg_px(taille) / self._ref())
        return self._svg_mob(tex, couleur, None).scale_to_fit_height(self.lg_px(hauteur))

    def _ref(self) -> float:
        if not hasattr(self, "_h_ref"):
            self._h_ref = self._svg_mob(r"|", ENCRE, None).height
        return self._h_ref

    def _svg_mob(self, tex: str, couleur: str, _):
        import matplotlib
        matplotlib.use("svg")
        from matplotlib.figure import Figure
        matplotlib.rcParams["svg.fonttype"] = "path"
        matplotlib.rcParams["mathtext.fontset"] = "stix"
        nom = self._svg / (hashlib.md5((tex + couleur).encode()).hexdigest() + ".svg")
        if not nom.exists():
            fig = Figure(figsize=(0.01, 0.01))
            fig.text(0, 0, f"${tex}$", fontsize=48, color=couleur)
            fig.savefig(nom, transparent=True, bbox_inches="tight", pad_inches=0.02)
            nettoyer_svg(nom)
        m = self.mn.SVGMobject(str(nom), stroke_width=0, height=None)
        # Le premier tracé est le cadre invisible de matplotlib : Write et Transform le faisaient apparaître en gris.
        # Il est réduit à deux coins sans surface : la formule garde exactement ses dimensions, rien ne se dessine.
        cadre = m.submobjects[0]
        coins = [cadre.get_corner(self.mn.UL), cadre.get_corner(self.mn.DR)]
        cadre.set_points([c for c in coins for _ in range(4)])
        return m

    def carte(self, mob, fond: str = BLANC, marge: float = 26, bord: float = 6):
        r = self.mn.RoundedRectangle(corner_radius=self.lg_px(16), width=mob.width + self.lg_px(2 * marge),
                                     height=mob.height + self.lg_px(2 * marge), color=ENCRE, stroke_width=bord,
                                     fill_color=fond, fill_opacity=1).move_to(mob)
        return self.mn.VGroup(r, mob)

    def dans_zone(self, mob, marge: float = 16):
        """Ramène mob à l'intérieur de la zone (marge en pixels), sans changer sa taille."""
        x0, y0, x1, y1 = self.zone
        g, h = self.px(x0 + marge, y0 + marge), self.px(x1 - marge, y1 - marge)
        dx = max(0.0, g[0] - mob.get_left()[0]) - max(0.0, mob.get_right()[0] - h[0])
        dy = max(0.0, h[1] - mob.get_bottom()[1]) - max(0.0, mob.get_top()[1] - g[1])
        mob.shift(self.mn.RIGHT * dx + self.mn.UP * dy)
        return mob

    # -- lecture d'une étape
    def jouer(self, etape, dispo: float) -> float:
        """Une étape = liste d'animations jouées ensemble, ou liste de telles listes jouées à la suite
        (durées réparties) ; un élément float dans la suite = pause proportionnelle. Renvoie la durée écoulée."""
        mn = self.mn
        if callable(etape):
            etape = etape()
        if not etape:
            return 0.0
        suite = list(etape) if isinstance(etape, Suite) else [etape]
        poids = [(x if isinstance(x, (float, int)) else 1.0) for x in suite]
        total = sum(poids)
        ecoule = 0.0
        for x, w in zip(suite, poids):
            rt = max(1 / mn.config.frame_rate, dispo * w / total)
            if isinstance(x, (float, int)):
                self.scene.wait(rt)
            else:
                anims = [a for a in (x() if callable(x) else x) if a is not None]
                if anims:
                    self.scene.play(*anims, run_time=rt)
                else:
                    self.scene.wait(rt)
            ecoule += rt
        return ecoule


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
