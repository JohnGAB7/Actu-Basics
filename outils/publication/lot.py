"""Lot de publication : lecture, contrôle, empreinte et échéances (DEC-094).

Un lot est une version GitHub en brouillon nommée « lot-<id> » qui contient les fichiers
(vidéos, miniatures, sous-titres) et le manifeste « lot.yaml ». L'empreinte du lot est
calculée sur le manifeste, qui porte lui-même l'empreinte SHA-256 de chaque fichier :
changer un titre, une heure ou un octet d'une vidéo change l'empreinte, et l'approbation
de JG ne vaut plus.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
from dataclasses import dataclass
from zoneinfo import ZoneInfo

import yaml

PLATEFORMES = {"youtube", "facebook", "facebook_reel", "facebook_story", "instagram", "tiktok"}
CHAMPS_OBLIGATOIRES = {
    "youtube": ("titre", "description", "video"),
    "facebook": ("titre", "description", "video"),
    "facebook_reel": ("description", "video"),
    "facebook_story": ("video",),  # une story ne prend pas de texte
    "instagram": ("legende", "video"),
    "tiktok": ("legende", "video"),
}
# Plateformes qui savent programmer elles-mêmes une sortie : le robot y envoie la vidéo dès
# l'approbation, avec la date de sortie. Les autres sont publiées par le robot à l'heure dite.
PROGRAMMABLES = {"youtube", "facebook", "facebook_reel"}
RETARD_TOLERE = dt.timedelta(hours=2)
AVANCE_MIN_PROGRAMMATION = dt.timedelta(minutes=20)
LIMITE_PROGRAMMATION = {
    "youtube": dt.timedelta(days=180),
    "facebook": dt.timedelta(days=29),
    "facebook_reel": dt.timedelta(days=29),
}


class LotInvalide(ValueError):
    pass


@dataclass
class Publication:
    id: str
    plateforme: str
    compte: str
    quand: dt.datetime  # en UTC
    donnees: dict

    def fichiers(self) -> list[str]:
        noms = [self.donnees.get("video"), self.donnees.get("miniature")]
        st = self.donnees.get("sous_titres")
        if isinstance(st, dict):
            noms.append(st.get("fichier"))
        return [n for n in noms if n]


@dataclass
class Lot:
    id: str
    brut: dict
    publications: list[Publication]

    @property
    def fichiers(self) -> dict:
        return self.brut.get("fichiers", {})

    def empreinte(self) -> str:
        return empreinte(self.brut)


def empreinte(brut: dict) -> str:
    canon = json.dumps(brut, sort_keys=True, ensure_ascii=False, separators=(",", ":"), default=str)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def sha256_fichier(chemin) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def lire_heure(valeur, fuseau: str) -> dt.datetime:
    if isinstance(valeur, dt.datetime):
        moment = valeur
    else:
        try:
            moment = dt.datetime.strptime(str(valeur).strip(), "%Y-%m-%d %H:%M")
        except ValueError as e:
            raise LotInvalide(f"heure illisible « {valeur} » (format attendu : AAAA-MM-JJ HH:MM)") from e
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=ZoneInfo(fuseau))
    return moment.astimezone(dt.timezone.utc)


def charger(texte: str) -> Lot:
    brut = yaml.safe_load(texte)
    if not isinstance(brut, dict):
        raise LotInvalide("le manifeste doit être un dictionnaire YAML")
    lot_id = str(brut.get("lot") or "").strip()
    if not lot_id or any(c in lot_id for c in " /\\"):
        raise LotInvalide("champ « lot » manquant ou invalide (pas d'espace ni de barre)")
    fuseau = brut.get("fuseau", "Europe/Brussels")
    fichiers = brut.get("fichiers") or {}
    for nom, info in fichiers.items():
        if not isinstance(info, dict) or len(str(info.get("sha256", ""))) != 64:
            raise LotInvalide(f"fichier {nom} : empreinte sha256 manquante")
    pubs, vus = [], set()
    for i, p in enumerate(brut.get("publications") or []):
        pid = str(p.get("id") or "").strip()
        if not pid or pid in vus:
            raise LotInvalide(f"publication n° {i + 1} : identifiant manquant ou en double")
        vus.add(pid)
        plat = p.get("plateforme")
        if plat not in PLATEFORMES:
            raise LotInvalide(f"{pid} : plateforme inconnue « {plat} »")
        if not p.get("compte"):
            raise LotInvalide(f"{pid} : compte manquant")
        for champ in CHAMPS_OBLIGATOIRES[plat]:
            if not p.get(champ):
                raise LotInvalide(f"{pid} : champ « {champ} » manquant")
        quand = creneau_dec129(plat, str(p["compte"]), lire_heure(p.get("quand"), fuseau), fuseau)
        if f"{lot_id}:{pid}" in horaires():
            quand = lire_heure(horaires()[f"{lot_id}:{pid}"], fuseau)
        pub = Publication(pid, plat, str(p["compte"]), quand, p)
        for nom in pub.fichiers():
            if nom not in fichiers:
                raise LotInvalide(f"{pid} : le fichier {nom} n'est pas déclaré dans « fichiers »")
        if plat == "youtube":
            if len(p["titre"]) > 100:
                raise LotInvalide(f"{pid} : titre YouTube de plus de 100 caractères")
            if len(p["description"].encode("utf-8")) > 5000:
                raise LotInvalide(f"{pid} : description YouTube de plus de 5 000 octets")
            if "<" in p["titre"] + p["description"] or ">" in p["titre"] + p["description"]:
                raise LotInvalide(f"{pid} : YouTube refuse les caractères < et >")
        if plat in ("instagram", "tiktok") and len(p["legende"]) > 2200:
            raise LotInvalide(f"{pid} : légende de plus de 2 200 caractères")
        pubs.append(pub)
    if not pubs:
        raise LotInvalide("le lot ne contient aucune publication")
    return Lot(lot_id, brut, sorted(pubs, key=lambda x: x.quand))


def action(pub: Publication, maintenant: dt.datetime) -> str:
    """Ce que le robot doit faire maintenant pour cette publication non encore traitée.

    « programmer » : envoyer avec une date de sortie (YouTube, Facebook) ;
    « publier » : publier tout de suite (Instagram, TikTok à l'heure, ou retard toléré) ;
    « attendre » : trop tôt ; « manquee » : trop tard, à voir avec JG.
    """
    if pub.plateforme == "tiktok":
        # Brouillon TikTok bien avant l'heure (JG, 19/12/2026 ; heures du 26/12/2026, DEC-128) : ceux du
        # matin dès 6 h 30, ceux de l'après-midi et du soir dès 14 h 15 (heure de Bruxelles), jamais 30 min avant.
        if maintenant - pub.quand > RETARD_TOLERE:
            return "manquee"
        return "publier" if maintenant >= depot_tiktok(pub.quand) else "attendre"
    ecart = pub.quand - maintenant
    if ecart < -RETARD_TOLERE:
        return "manquee"
    if pub.plateforme in PROGRAMMABLES:
        if ecart > LIMITE_PROGRAMMATION[pub.plateforme]:
            return "attendre"
        if ecart >= AVANCE_MIN_PROGRAMMATION:
            return "programmer"
        return "publier" if ecart <= dt.timedelta(0) else "attendre"
    return "publier" if ecart <= dt.timedelta(0) else "attendre"


def depot_tiktok(quand: dt.datetime, fuseau: str = "Europe/Brussels") -> dt.datetime:
    """Heure de dépôt du brouillon TikTok : 6 h 30 (heure locale, même jour), jamais après l'heure prévue.
    JG, 30/12/2026 : il veut tous ses brouillons du jour dès le matin, avec leur heure de publication."""
    local = quand.astimezone(ZoneInfo(fuseau))
    # JG, 30/12/2026 : tous les brouillons du jour arrivent le matin, à 6 h 30.
    return min(quand, local.replace(hour=6, minute=30, second=0, microsecond=0))


# Créneaux de 8 h et 16 h (DEC-129, JG, 26/12/2026) : à partir du 28/12, les vidéos longues YouTube et
# Facebook sortent à la même heure que les Shorts (8 h et 16 h, heure de Bruxelles), en français et en
# anglais, jamais après leur premier Short. Les lots écrits avant cette décision gardent leurs anciennes
# heures dans leur manifeste (et donc leur empreinte) ; le robot les lit ici aux nouvelles heures.
DEBUT_DEC129 = dt.date(2026, 12, 28)
CRENEAUX_DEC129 = {  # JG, 26/12 18 h : surtout pour les prochaines vidéos ; celles déjà programmées gardent leur heure
    ("youtube_fr", "10:00"): (8, 0), ("youtube_fr", "15:00"): (16, 0),
    ("youtube_en", "16:00"): (8, 0), ("youtube_en", "21:00"): (16, 0),
}


def creneau_dec129(plateforme: str, compte: str, quand: dt.datetime, fuseau: str = "Europe/Brussels") -> dt.datetime:
    """Nouvelle heure d'une vidéo longue YouTube ou Facebook à partir du 28/12/2026 (DEC-129)."""
    if plateforme not in ("youtube", "facebook"):
        return quand
    local = quand.astimezone(ZoneInfo(fuseau))
    if local.date() < DEBUT_DEC129:
        return quand
    hm = CRENEAUX_DEC129.get((compte, local.strftime("%H:%M")))
    if not hm:
        return quand
    return local.replace(hour=hm[0], minute=hm[1], second=0, microsecond=0).astimezone(dt.timezone.utc)


# Nouvelles heures d'envois pas encore partis (JG, 28/12/2026 : une publication par chaîne et par jour à 8 h,
# deux à 8 h et 16 h, trois à 8 h, 12 h et 16 h). « <lot>:<publication> » -> « AAAA-MM-JJ HH:MM » (Bruxelles).
# Le manifeste et son empreinte ne changent pas ; les envois déjà programmés se déplacent par une liste
# de publication/suppressions/ (clé « reprogrammer »).
HORAIRES = "publication/horaires.yaml"
_horaires: dict | None = None


def horaires() -> dict:
    global _horaires
    if _horaires is None:
        try:
            with open(HORAIRES, encoding="utf-8") as f:
                _horaires = {str(k): str(v) for k, v in ((yaml.safe_load(f) or {}).get("horaires") or {}).items()}
        except FileNotFoundError:
            _horaires = {}
    return _horaires


def publication_tiktok(quand: dt.datetime, fuseau: str = "Europe/Brussels") -> dt.datetime:
    """Heure où JG publie le brouillon (DEC-128) : 8 h pour un brouillon du matin, 16 h pour celui de
    l'après-midi ; une sortie prévue à 18 h ou plus tard (Short après une vidéo longue du soir) garde son heure."""
    local = quand.astimezone(ZoneInfo(fuseau))
    if (local.hour, local.minute) >= (18, 0):
        return quand  # rattrapage de 19 h ou Short après une vidéo longue du soir (anglais 18 h)
    # JG, 30/12/2026 : 8 h et 16 h, carrousel du jour à 12 h.
    if (12, 0) <= (local.hour, local.minute) < (14, 15):
        return local.replace(hour=12, minute=0, second=0, microsecond=0)
    h = 8 if (local.hour, local.minute) < (14, 15) else 16
    return local.replace(hour=h, minute=0, second=0, microsecond=0)


def heure_locale(moment: dt.datetime, fuseau: str = "Europe/Brussels") -> str:
    return moment.astimezone(ZoneInfo(fuseau)).strftime("%a %d/%m/%Y %H:%M")
