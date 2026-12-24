"""Recolle les ZIP de transit/bibliotheque/ et les dépose dans la version brouillon
« bibliotheque-2026-12-24 ». Un ZIP déjà présent avec la bonne taille est laissé tel quel."""
import hashlib, json, os, sys, tempfile
import requests

NOM = "bibliotheque-2026-12-24"
API = "https://api.github.com"
UPLOADS = "https://uploads.github.com"
depot = os.environ["DEPOT"]
s = requests.Session()
s.headers.update({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                  "Accept": "application/vnd.github+json"})


def version():
    for page in range(1, 6):
        lot = s.get(f"{API}/repos/{depot}/releases", params={"per_page": 100, "page": page}, timeout=60).json()
        for r in lot:
            if r.get("draft") and r.get("name") == NOM:
                return r
        if len(lot) < 100:
            break
    r = s.post(f"{API}/repos/{depot}/releases", timeout=60, json={
        "tag_name": NOM, "name": NOM, "draft": True,
        "body": "Copie des vidéos de la bibliothèque du projet (un ZIP par dossier vidéo), autorisée par JG "
                "le 24/12/2026. Version brouillon, ignorée par le robot de publication."})
    r.raise_for_status()
    return r.json()


def actifs(v):
    tous, page = {}, 1
    while True:
        lot = s.get(f"{API}/repos/{depot}/releases/{v['id']}/assets",
                    params={"per_page": 100, "page": page}, timeout=60).json()
        tous.update({a["name"]: a for a in lot})
        if len(lot) < 100:
            return tous
        page += 1


def main(manifeste):
    racine = os.path.dirname(manifeste)
    v = version()
    deja = actifs(v)
    erreurs = 0
    for e in json.load(open(manifeste)):
        a = deja.get(e["nom"])
        if a and a["size"] == e["taille"] and a["state"] == "uploaded":
            print(f"déjà là  {e['nom']}")
            continue
        if a:
            s.delete(f"{API}/repos/{depot}/releases/assets/{a['id']}", timeout=60)
        h = hashlib.sha256()
        with tempfile.NamedTemporaryFile(delete=False) as f:
            for p in e["parts"]:
                with open(os.path.join(racine, p), "rb") as m:
                    while b := m.read(1 << 20):
                        h.update(b)
                        f.write(b)
            chemin = f.name
        if h.hexdigest() != e["sha256"] or os.path.getsize(chemin) != e["taille"]:
            print(f"ERREUR empreinte {e['nom']}")
            erreurs += 1
            os.unlink(chemin)
            continue
        with open(chemin, "rb") as f:
            r = s.post(f"{UPLOADS}/repos/{depot}/releases/{v['id']}/assets", params={"name": e["nom"]},
                       headers={"Content-Type": "application/zip"}, data=f, timeout=3600)
        os.unlink(chemin)
        if r.status_code >= 300 or r.json().get("size") != e["taille"]:
            print(f"ERREUR téléversement {e['nom']} {r.status_code} {r.text[:200]}")
            erreurs += 1
        else:
            print(f"déposé   {e['nom']} {e['taille']} octets sha256 {e['sha256']}")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main(sys.argv[1])
