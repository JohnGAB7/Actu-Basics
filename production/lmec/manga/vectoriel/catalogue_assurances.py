"""Contrôle des animations d'assurances.py (capital différé, paiements d'une assurance décès, sensibilité au taux),
sans Manim. Même contrat que catalogue.py : PageInvalide si les données sont incohérentes, sinon le nombre d'étapes."""
from __future__ import annotations

from ..pages import PageInvalide
from .catalogue import _exiger


def _reel(d: dict, cle: str, quoi: str, mini: float, maxi: float) -> float:
    v = d[cle]
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not mini < v < maxi:
        raise PageInvalide(f"vecto {quoi} : {cle} doit être un nombre dans ]{mini} ; {maxi}[")
    return float(v)


def _entier(d: dict, cle: str, quoi: str, mini: int, maxi: int) -> int:
    v = d[cle]
    if isinstance(v, bool) or not isinstance(v, int) or not mini <= v <= maxi:
        raise PageInvalide(f"vecto {quoi} : {cle} doit être un entier de {mini} à {maxi}")
    return v


def capital_differe(d: dict) -> int:
    """`assures` (multiple de 100, 100 à 100 000), `survie` dans ]0 ; 1[, `taux` en % (0 à 15), `duree` (1 à 60),
    `age` (0 à 110), `montant` facultatif (> 0). Étapes : groupe ; survivants ; actualisation ; par assuré."""
    _exiger(d, "assures", "survie", "taux", "duree", "age")
    n = _entier(d, "assures", "capital_differe", 100, 100_000)
    if n % 100:
        raise PageInvalide("vecto capital_differe : assures multiple de 100 (un point pour assures ÷ 100)")
    _reel(d, "survie", "capital_differe", 0, 1)
    _reel(d, "taux", "capital_differe", -0.001, 15)
    _entier(d, "duree", "capital_differe", 1, 60)
    _entier(d, "age", "capital_differe", 0, 110)
    if "montant" in d:
        _reel(d, "montant", "capital_differe", 0, 10_000_000)
    return 4


def flux_deces(d: dict) -> int:
    """Petite table `l` (3 à 7 survivants décroissants, le premier positif), `taux` en % (0 à 15), `duree` facultative
    (1 à len(l) − 1, toute la table par défaut), `age` facultatif, `mixte` facultatif (booléen). Étapes : frise ;
    probabilités ; actualisation ; somme ; et mixte si demandé."""
    _exiger(d, "l", "taux")
    l = d["l"]
    if not isinstance(l, list) or not 3 <= len(l) <= 7 or any(isinstance(v, bool) or not isinstance(v, (int, float))
                                                              for v in l):
        raise PageInvalide("vecto flux_deces : l, 3 à 7 nombres")
    if l[0] <= 0 or any(b > a for a, b in zip(l, l[1:])) or l[-1] < 0:
        raise PageInvalide("vecto flux_deces : l décroissante, positive")
    _reel(d, "taux", "flux_deces", -0.001, 15)
    n = d.get("duree", len(l) - 1)
    if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= len(l) - 1:
        raise PageInvalide("vecto flux_deces : duree entière de 1 à len(l) − 1")
    if "age" in d and (isinstance(d["age"], bool) or not isinstance(d["age"], int) or d["age"] < 0):
        raise PageInvalide("vecto flux_deces : age entier positif")
    m = d.get("mixte", False)
    if not isinstance(m, bool):
        raise PageInvalide("vecto flux_deces : mixte vaut true ou false")
    return 5 if m else 4


def sensibilite_taux(d: dict) -> int:
    """Table de Makeham (`k`, `s`, `g`, `c`, `omega`), `age`, `taux` (1 à 3 taux en %, entre 0 et `tmax`), `tmax`
    facultatif (2 à 12, 6 par défaut). Étapes : axes ; courbe ; points ; carte."""
    _exiger(d, "k", "s", "g", "c", "omega", "age", "taux")
    _reel(d, "k", "sensibilite_taux", 0, 1e9)
    _reel(d, "s", "sensibilite_taux", 0, 1)
    _reel(d, "g", "sensibilite_taux", 0, 1)
    _reel(d, "c", "sensibilite_taux", 1, 2)
    om = _entier(d, "omega", "sensibilite_taux", 50, 130)
    a = d["age"]
    if isinstance(a, bool) or not isinstance(a, int) or not 0 <= a < om - 1:
        raise PageInvalide("vecto sensibilite_taux : age entier, inférieur à omega − 1")
    tmax = d.get("tmax", 6)
    if isinstance(tmax, bool) or not isinstance(tmax, int) or not 2 <= tmax <= 12:
        raise PageInvalide("vecto sensibilite_taux : tmax entier de 2 à 12")
    t = d["taux"]
    if not isinstance(t, list) or not 2 <= len(t) <= 3 or any(isinstance(v, bool) or not isinstance(v, (int, float))
                                                              or not 0 < v <= tmax for v in t):
        raise PageInvalide("vecto sensibilite_taux : taux, 2 ou 3 taux en % entre 0 et tmax")
    return 4


def rente_barres(d: dict) -> int:
    """Petite table `l` (3 à 7 survivants décroissants, le premier positif, au moins deux positifs), `taux` en % (0 à
    15), `age` facultatif, `differe` facultatif (entier de 1 au nombre de dates de paiement moins 1). Étapes : frise ;
    survies ; actualisation ; somme ; et découpage si `differe`."""
    _exiger(d, "l", "taux")
    l = d["l"]
    if not isinstance(l, list) or not 3 <= len(l) <= 7 or any(isinstance(v, bool) or not isinstance(v, (int, float))
                                                              for v in l):
        raise PageInvalide("vecto rente_barres : l, 3 à 7 nombres")
    if l[0] <= 0 or l[1] <= 0 or any(b > a for a, b in zip(l, l[1:])) or l[-1] < 0:
        raise PageInvalide("vecto rente_barres : l décroissante, positive, au moins deux survivants")
    _reel(d, "taux", "rente_barres", -0.001, 15)
    if "age" in d and (isinstance(d["age"], bool) or not isinstance(d["age"], int) or d["age"] < 0):
        raise PageInvalide("vecto rente_barres : age entier positif")
    m = next((k for k, v in enumerate(l) if v <= 0), len(l))
    if "differe" in d:
        n = d["differe"]
        if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= m - 1:
            raise PageInvalide("vecto rente_barres : differe entier de 1 au nombre de paiements moins 1")
        return 5
    return 4


def balance_duration(d: dict) -> int:
    """`flux` : 1 à 8 paires [date entière de 1 à 30, montant positif], dates croissantes et distinctes ; `taux` en %
    (0,5 à 20) ; `choc` facultatif, en points (0 à 5). Étapes : frise et flux ; actualisation et poids ; équilibre ;
    et choc si `choc`."""
    _exiger(d, "flux", "taux")
    fl = d["flux"]
    if not isinstance(fl, list) or not 1 <= len(fl) <= 8:
        raise PageInvalide("vecto balance_duration : flux, 1 à 8 paires [date, montant]")
    dates = []
    for f in fl:
        if (not isinstance(f, list) or len(f) != 2 or isinstance(f[0], bool) or not isinstance(f[0], int)
                or not 1 <= f[0] <= 30 or isinstance(f[1], bool) or not isinstance(f[1], (int, float)) or f[1] <= 0):
            raise PageInvalide("vecto balance_duration : chaque flux est [date entière de 1 à 30, montant positif]")
        dates.append(f[0])
    if dates != sorted(set(dates)):
        raise PageInvalide("vecto balance_duration : dates croissantes et distinctes")
    _reel(d, "taux", "balance_duration", 0.5, 20)
    if "choc" in d:
        _reel(d, "choc", "balance_duration", 0.001, 5)
        return 4
    return 3


def approx_convexite(d: dict) -> int:
    """`flux` : 1 à 8 paires [date entière de 1 à 30, montant positif], dates croissantes et distinctes ; `taux` en %
    (0,5 à 20) ; `choc` en points (0 à 5, au plus le taux). Étapes : courbe et point ; tangente ; parabole ; écarts."""
    _exiger(d, "flux", "taux", "choc")
    balance_duration({"flux": d["flux"], "taux": d["taux"]})
    _reel(d, "choc", "approx_convexite", 0.001, 5)
    if d["choc"] * 1.6 >= d["taux"]:
        raise PageInvalide("vecto approx_convexite : choc trop grand pour le taux (1,6 × choc < taux)")
    return 4


def surplus_redington(d: dict) -> int:
    """`actifs` et `passifs` : chacun 1 à 8 paires [date entière de 1 à 30, montant positif], dates croissantes ;
    `taux` en % (0,5 à 20) ; `ecart` en points (0 à 10, inférieur au taux). Étapes : actif et passif ; surplus ;
    minimum et valeurs."""
    _exiger(d, "actifs", "passifs", "taux", "ecart")
    for cle in ("actifs", "passifs"):
        balance_duration({"flux": d[cle], "taux": d["taux"]})
    _reel(d, "ecart", "surplus_redington", 0.001, 10)
    if d["ecart"] >= d["taux"]:
        raise PageInvalide("vecto surplus_redington : ecart inférieur au taux")
    return 3


def swap_jambes(d: dict) -> int:
    """`spots` : 2 à 6 taux spot en % (0 à 15), pour les années 1 à n. Étapes : spots ; taux à terme ; taux du swap ;
    écarts."""
    _exiger(d, "spots")
    sp = d["spots"]
    if (not isinstance(sp, list) or not 2 <= len(sp) <= 6
            or any(isinstance(x, bool) or not isinstance(x, (int, float)) or not 0 < x < 15 for x in sp)):
        raise PageInvalide("vecto swap_jambes : spots, 2 à 6 taux en % entre 0 et 15")
    return 4


def composantes_taux(d: dict) -> int:
    """`titres` : 1 à 4 titres {nom (texte ou {fr, en}), et des composantes en points de % parmi reel, inflation,
    defaut, liquidite, terme (positives ou nulles, au moins deux présentes en tout, total au plus 25)}. Une étape par
    composante présente."""
    _exiger(d, "titres")
    tit = d["titres"]
    cles = ("reel", "inflation", "defaut", "liquidite", "terme")
    if not isinstance(tit, list) or not 1 <= len(tit) <= 4:
        raise PageInvalide("vecto composantes_taux : titres, liste de 1 à 4 titres")
    for t in tit:
        if not isinstance(t, dict) or "nom" not in t or not set(t) <= {"nom", *cles}:
            raise PageInvalide("vecto composantes_taux : titre {nom, reel, inflation, defaut, liquidite, terme}")
        nm = t["nom"]
        if isinstance(nm, dict):
            if set(nm) != {"fr", "en"}:
                raise PageInvalide("vecto composantes_taux : nom {fr, en}")
        elif not isinstance(nm, str):
            raise PageInvalide("vecto composantes_taux : nom en texte")
        vals = [t.get(c, 0) for c in cles]
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0 for v in vals):
            raise PageInvalide("vecto composantes_taux : composantes en % positives ou nulles")
        if not 0 < sum(vals) <= 25:
            raise PageInvalide("vecto composantes_taux : taux total entre 0 et 25 %")
    n = sum(1 for c in cles if any(t.get(c, 0) > 0 for t in tit))
    if n < 2:
        raise PageInvalide("vecto composantes_taux : au moins deux composantes")
    return n


ASSURANCES = {f.__name__: f for f in (capital_differe, flux_deces, sensibilite_taux, rente_barres,
                                        balance_duration, approx_convexite, surplus_redington, swap_jambes,
                                        composantes_taux)}
