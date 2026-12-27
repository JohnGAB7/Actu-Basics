"""Sauvegarde durable des vidéos : copie les rendus GitHub Actions, qui expirent, dans des versions
brouillon du dépôt (une par parcours), qui n'expirent pas et que le public ne voit pas.

Règles :
- pour chaque fiche et chaque langue, le rendu le plus récent ; s'il est nettement plus petit que
  les autres (essai, extrait), le dernier rendu complet est gardé aussi ;
- rien n'est jamais effacé ni remplacé : une nouvelle version s'ajoute à côté de l'ancienne ;
- chaque ZIP est contrôlé avant l'envoi (CRC), puis son empreinte est comparée à celle de GitHub.

Usage : python -m outils.sauvegarde.sauvegarder [--liste]
Variables : DEPOT (dépôt d'arrivée), SOURCE (dépôt des rendus, par défaut DEPOT), GITHUB_TOKEN.
"""
import argparse
import hashlib
import os
import re
import sys
import tempfile
import time
import zipfile

API = "https://api.github.com"
UPLOADS = "https://uploads.github.com"
TAILLE_MAX = 1_900_000_000  # GitHub refuse les fichiers de 2 Gio ; au-delà, le ZIP est coupé en .001, .002…
TAILLE_MIN = 5_000_000  # en dessous : contrôle de fiche sans vidéo
SEUIL_COMPLET = 0.7

PARCOURS = [
    ("statistique", re.compile(r"^2026-12-manga-stat-(.+)$")),
    ("probabilites", re.compile(r"^2026-12-manga-proba-(\d.+)$")),
    ("actuariel", re.compile(r"^2026-12-manga-act-(.+)$")),
    ("mathematiques", re.compile(r"^2026-12-manga-math-(.+)$")),
]
APERCU = re.compile(r"^apercu-\d+-(.+)-(fr|en)$")
SHORTS = re.compile(r"^shorts-(.+)$")
FINAL = re.compile(r"^final-(\d+)-(fr|en)$")
EXCEL = re.compile(r"^n(\d+)-livrables-(fr|en)$")
LOT = re.compile(r"^sans-craie-(lot.*)$")


def classer(nom):
    """Nom d'artefact -> (parcours, titre lisible), ou None s'il n'est pas à sauvegarder."""
    if m := EXCEL.match(nom):
        return "excel", f"excel-niveau-{m[1]}-{m[2]}"
    if m := FINAL.match(nom):
        return "autres", f"ancienne-video-finale-{m[1]}-{m[2]}"
    if m := LOT.match(nom):
        return "autres", f"sans-craie-{m[1]}"
    if m := APERCU.match(nom):
        fiche, suffixe = m[1], m[2]
    elif m := SHORTS.match(nom):
        fiche, suffixe = m[1], "shorts-fr-en"
    else:
        return None
    if fiche.startswith("extrait-"):
        return None
    for parcours, motif in PARCOURS:
        if m := motif.match(fiche):
            return parcours, f"{parcours}-{m[1]}-{suffixe}"
    return "autres", f"{fiche}-{suffixe}"


def choisir(artefacts):
    """Artefacts à sauvegarder : [(parcours, nom du fichier, artefact)], du plus proche de sa fin au plus loin."""
    groupes = {}
    for a in artefacts:
        cle = None if a["expired"] or a["size_in_bytes"] < TAILLE_MIN else classer(a["name"])
        if cle:
            groupes.setdefault(cle, []).append(a)
    choix = []
    for (parcours, titre), lot in groupes.items():
        lot.sort(key=lambda a: (a["created_at"], a["id"]), reverse=True)
        seuil = SEUIL_COMPLET * max(a["size_in_bytes"] for a in lot)
        retenus = [lot[0]]
        if lot[0]["size_in_bytes"] < seuil:
            retenus.append(next(a for a in lot if a["size_in_bytes"] >= seuil))
        for a in retenus:
            date = re.sub(r"\D", "", a["created_at"])[:12]
            choix.append((parcours, f"{titre}-{date[:8]}-{date[8:]}.zip", a))
    return sorted(choix, key=lambda c: (c[2]["expires_at"], c[1]))


def noms_deposes(nom, taille):
    """Noms des fichiers déposés pour un ZIP : lui-même, ou ses morceaux s'il est trop gros."""
    if taille <= TAILLE_MAX:
        return [nom]
    return [f"{nom}.{i + 1:03d}" for i in range(-(-taille // TAILLE_MAX))]


def morceau(chemin, rang):
    """Copie le morceau de rang donné (à partir de 0) dans un fichier temporaire : (chemin, empreinte)."""
    h, reste = hashlib.sha256(), TAILLE_MAX
    with open(chemin, "rb") as source, tempfile.NamedTemporaryFile(delete=False) as f:
        source.seek(rang * TAILLE_MAX)
        while reste and (bloc := source.read(min(1 << 20, reste))):
            h.update(bloc)
            f.write(bloc)
            reste -= len(bloc)
    return f.name, h.hexdigest()


class GitHub:
    def __init__(self, jeton, depot, source):
        import requests
        self.s = requests.Session()
        self.s.headers.update({"Authorization": f"Bearer {jeton}", "Accept": "application/vnd.github+json"})
        self.depot, self.source = depot, source

    def pages(self, chemin, cle=None):
        page = 1
        while True:
            r = self.s.get(f"{API}/repos/{chemin}", params={"per_page": 100, "page": page}, timeout=60)
            r.raise_for_status()
            lot = r.json()[cle] if cle else r.json()
            yield from lot
            if len(lot) < 100:
                return
            page += 1

    def artefacts(self):
        return list(self.pages(f"{self.source}/actions/artifacts", "artifacts"))

    def version(self, nom, versions):
        for v in versions:
            if v["draft"] and v["name"] == nom:
                return v
        r = self.s.post(f"{API}/repos/{self.depot}/releases", timeout=60, json={
            "tag_name": nom, "name": nom, "draft": True,
            "body": "Sauvegarde des vidéos (outils/sauvegarde/). Version brouillon : invisible du public, "
                    "ignorée par le robot de publication. Ne pas publier, ne pas supprimer."})
        r.raise_for_status()
        versions.append(r.json())
        return r.json()

    def fichiers(self, version):
        return {f["name"]: f for f in self.pages(f"{self.depot}/releases/{version['id']}/assets")}

    def telecharger(self, artefact, chemin):
        h = hashlib.sha256()
        with self.s.get(artefact["archive_download_url"], stream=True, timeout=300) as r, open(chemin, "wb") as f:
            r.raise_for_status()
            for bloc in r.iter_content(1 << 20):
                h.update(bloc)
                f.write(bloc)
        return h.hexdigest()

    def deposer(self, version, nom, chemin, empreinte):
        with open(chemin, "rb") as f:
            r = self.s.post(f"{UPLOADS}/repos/{self.depot}/releases/{version['id']}/assets", params={"name": nom},
                            headers={"Content-Type": "application/zip"}, data=f, timeout=3600)
        r.raise_for_status()
        d = r.json()
        if d["size"] != os.path.getsize(chemin) or d.get("digest") not in (None, f"sha256:{empreinte}"):
            self.s.delete(d["url"], timeout=60)
            raise RuntimeError("copie différente de l'original, retirée")


def controler(chemin):
    with zipfile.ZipFile(chemin) as z:
        if abime := z.testzip():
            raise RuntimeError(f"ZIP abîmé : {abime}")
        if not any(n.endswith(".mp4") for n in z.namelist()):
            raise RuntimeError("aucune vidéo dans le ZIP")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--liste", action="store_true", help="montrer ce qui serait copié, sans rien écrire")
    args = p.parse_args()
    depot = os.environ["DEPOT"]
    g = GitHub(os.environ["GITHUB_TOKEN"], depot, os.environ.get("SOURCE") or depot)
    choix = choisir(g.artefacts())
    if args.liste:
        for parcours, nom, a in choix:
            print(f"{parcours:14} {a['size_in_bytes'] / 1e6:7.0f} Mo  expire {a['expires_at'][:10]}  {nom}")
        print(f"{len(choix)} fichiers, {sum(c[2]['size_in_bytes'] for c in choix) / 1e9:.1f} Go")
        return 0
    versions = list(g.pages(f"{depot}/releases"))
    deja, bilan, erreurs = {}, {"déposés": 0, "déjà là": 0}, []
    for parcours, nom, a in choix:
        for essai in range(3):
            chemin = None
            try:
                v = g.version(f"sauvegarde-{parcours}", versions)
                if parcours not in deja:
                    deja[parcours] = g.fichiers(v)
                noms = noms_deposes(nom, a["size_in_bytes"])
                presents = [deja[parcours].get(n) for n in noms]
                if all(f and f["state"] == "uploaded" for f in presents):
                    bilan["déjà là"] += 1
                    break
                with tempfile.NamedTemporaryFile(delete=False) as t:
                    chemin = t.name
                empreinte = g.telecharger(a, chemin)
                controler(chemin)
                for rang, (n, present) in enumerate(zip(noms, presents)):
                    if present and present["state"] == "uploaded":
                        continue
                    if present:  # envoi interrompu : reste inutilisable, à refaire
                        g.s.delete(present["url"], timeout=60)
                    if len(noms) == 1:
                        g.deposer(v, n, chemin, empreinte)
                    else:
                        bout, h = morceau(chemin, rang)
                        try:
                            g.deposer(v, n, bout, h)
                        finally:
                            os.unlink(bout)
                print(f"déposé  {nom}  sha256 {empreinte}", flush=True)
                bilan["déposés"] += 1
                break
            except Exception as e:  # une vidéo en échec ne bloque pas les autres
                print(f"échec {essai + 1}/3  {nom} : {e}", flush=True)
                deja.pop(parcours, None)
                if essai == 2:
                    erreurs.append(nom)
                else:
                    time.sleep(20 * (essai + 1))
            finally:
                if chemin:
                    os.unlink(chemin)
    print(bilan, "échecs :", erreurs or "aucun")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
