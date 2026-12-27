"""Accès GitHub du robot : lots (versions en brouillon), état, approbation de JG."""
from __future__ import annotations

import json
import os

import requests

API = "https://api.github.com"
UPLOADS = "https://uploads.github.com"
FLUX_VALIDATION = "publication-validation.yml"
ENVIRONNEMENT_VALIDATION = "validation-jg"
APPROBATEUR = "JohnGAB7"
PREFIXE = "lot-"


class GitHub:
    def __init__(self, depot: str, jeton: str, session=None):
        self.depot = depot
        self.s = session or requests.Session()
        self.s.headers.update({
            "Authorization": f"Bearer {jeton}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })

    def _get(self, chemin, **params):
        r = self.s.get(f"{API}/repos/{self.depot}{chemin}", params=params, timeout=60)
        r.raise_for_status()
        return r.json()

    # --- lots -------------------------------------------------------------
    def lots(self) -> list[dict]:
        """Versions brouillon « lot-… », toutes les pages (100 par page, 50 pages au plus)."""
        trouves, page = [], 1
        while True:
            lot = self._get("/releases", per_page=100, page=page)
            trouves += [r for r in lot if r.get("draft") and r.get("name", "").startswith(PREFIXE)]
            if len(lot) < 100 or page >= 50:
                return trouves
            page += 1

    def lot(self, lot_id: str) -> dict:
        for r in self.lots():
            if r["name"] == PREFIXE + lot_id:
                return r
        raise LookupError(f"aucune version brouillon « {PREFIXE}{lot_id} »")

    @staticmethod
    def actif(version: dict, nom: str) -> dict | None:
        return next((a for a in version.get("assets", []) if a["name"] == nom), None)

    def lire_actif(self, actif: dict) -> bytes:
        r = self.s.get(f"{API}/repos/{self.depot}/releases/assets/{actif['id']}",
                       headers={"Accept": "application/octet-stream"}, timeout=600)
        r.raise_for_status()
        return r.content

    def telecharger(self, actif: dict, chemin: str) -> None:
        with self.s.get(f"{API}/repos/{self.depot}/releases/assets/{actif['id']}",
                        headers={"Accept": "application/octet-stream"}, stream=True, timeout=600) as r:
            r.raise_for_status()
            with open(chemin, "wb") as f:
                for bloc in r.iter_content(1 << 20):
                    f.write(bloc)

    def deposer(self, version: dict, nom: str, contenu, type_mime="application/octet-stream") -> dict:
        ancien = self.actif(version, nom)
        if ancien:
            self.s.delete(f"{API}/repos/{self.depot}/releases/assets/{ancien['id']}", timeout=60).raise_for_status()
            version["assets"] = [a for a in version["assets"] if a["id"] != ancien["id"]]
        r = self.s.post(f"{UPLOADS}/repos/{self.depot}/releases/{version['id']}/assets",
                        params={"name": nom}, data=contenu,
                        headers={"Content-Type": type_mime}, timeout=3600)
        r.raise_for_status()
        version.setdefault("assets", []).append(r.json())
        return r.json()

    def creer_lot(self, lot_id: str, corps: str) -> dict:
        r = self.s.post(f"{API}/repos/{self.depot}/releases", json={
            "tag_name": PREFIXE + lot_id, "name": PREFIXE + lot_id,
            "body": corps, "draft": True, "prerelease": True}, timeout=60)
        r.raise_for_status()
        return r.json()

    def version_etat(self, nom: str) -> dict:
        """Version brouillon « nom » (hors lots) qui garde un état du robot ; créée au besoin."""
        page = 1
        while True:
            lot = self._get("/releases", per_page=100, page=page)
            for r in lot:
                if r.get("draft") and r.get("name") == nom:
                    return r
            if len(lot) < 100 or page >= 50:
                break
            page += 1
        r = self.s.post(f"{API}/repos/{self.depot}/releases", json={
            "tag_name": nom, "name": nom, "draft": True, "prerelease": True,
            "body": "État du robot de publication (ne pas supprimer ni publier)."}, timeout=60)
        r.raise_for_status()
        return r.json()

    def supprimer_lot(self, version: dict) -> None:
        self.s.delete(f"{API}/repos/{self.depot}/releases/{version['id']}", timeout=60).raise_for_status()

    def artefact(self, run_id: str, nom: str) -> bytes:
        """Archive zip d'un artefact d'un passage (rendu, Shorts) : il expire, d'où la copie dans le lot."""
        arts = self._get(f"/actions/runs/{run_id}/artifacts", per_page=100).get("artifacts", [])
        art = next((a for a in arts if a["name"] == nom), None)
        if not art or art.get("expired"):
            raise LookupError(f"artefact « {nom} » du passage {run_id} introuvable ou expiré")
        r = self.s.get(art["archive_download_url"], timeout=1800)
        r.raise_for_status()
        return r.content

    def declencher(self, flux: str, ref: str, entrees: dict) -> None:
        r = self.s.post(f"{API}/repos/{self.depot}/actions/workflows/{flux}/dispatches",
                        json={"ref": ref, "inputs": entrees}, timeout=60)
        r.raise_for_status()

    def commenter(self, issue: int, texte: str) -> None:
        r = self.s.post(f"{API}/repos/{self.depot}/issues/{issue}/comments", json={"body": texte}, timeout=60)
        r.raise_for_status()

    # --- état -------------------------------------------------------------
    def lire_etat(self, version: dict) -> dict:
        a = self.actif(version, "etat.json")
        return json.loads(self.lire_actif(a)) if a else {}

    def ecrire_etat(self, version: dict, etat: dict) -> None:
        self.deposer(version, "etat.json",
                     json.dumps(etat, ensure_ascii=False, indent=2).encode("utf-8"), "application/json")

    # --- approbation ------------------------------------------------------
    def approbation(self, lot_id: str, empreinte: str) -> str | None:
        """Adresse du passage de validation approuvé par JG pour ce lot et cette empreinte, sinon None.

        Le titre du passage porte le lot et l'empreinte (« Validation lot <id> · <empreinte> ») ;
        le passage doit avoir réussi. Si l'environnement « validation-jg » a demandé une
        approbation, elle doit venir du compte de JG. Depuis DEC-103 (JG, 18/12/2026), JG a retiré
        le relecteur obligatoire : un passage réussi sans aucune demande d'approbation vaut
        validation d'office (DEC-101), le contrôle du lot (premier travail) ayant réussi.
        """
        marque = f"lot {lot_id} · {empreinte}"
        # Toutes les pages (100 passages par page) : le 25/12/2026, avec plus de 100 validations réussies,
        # les lots validés les plus anciens n'étaient plus trouvés et le robot les croyait « pas approuvés ».
        runs = getattr(self, "_validations", None)
        if runs is None:
            runs, page = [], 1
            while True:
                # Sans le filtre « status=success » de l'API : son index a du retard et oubliait des passages
                # réussis (25/12/2026) ; on garde nous-mêmes ceux qui ont réussi.
                lot = self._get(f"/actions/workflows/{FLUX_VALIDATION}/runs",
                                per_page=100, page=page).get("workflow_runs", [])
                runs += [r for r in lot if r.get("conclusion", "success") == "success"]
                if len(lot) < 100 or page >= 50:
                    break
                page += 1
            self._validations = runs
        for run in runs:
            if marque not in run.get("display_title", ""):
                continue
            approbations = self._get(f"/actions/runs/{run['id']}/approvals")
            if not approbations:  # aucun relecteur demandé : validation d'office (DEC-103)
                return run["html_url"]
            for ap in approbations:
                envs = {e.get("name") for e in ap.get("environments", [])}
                if (ap.get("state") == "approved" and ap.get("user", {}).get("login") == APPROBATEUR
                        and ENVIRONNEMENT_VALIDATION in envs):
                    return run["html_url"]
        return None


def depuis_environnement() -> GitHub:
    return GitHub(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"])
