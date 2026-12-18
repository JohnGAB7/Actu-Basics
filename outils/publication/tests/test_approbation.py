"""Approbation d'un lot : clic de JG, ou validation d'office sans relecteur (DEC-103)."""
from outils.publication.github import GitHub

RUN = {"id": 7, "display_title": "Validation lot L1 · abc", "html_url": "https://x/7"}


def gh_avec(approbations):
    gh = GitHub("JohnGAB7/Actu-Basics", "jeton")

    def faux_get(chemin, **params):
        if chemin.endswith("/runs"):
            return {"workflow_runs": [RUN]}
        return approbations
    gh._get = faux_get
    return gh


def test_sans_relecteur_vaut_validation():
    assert gh_avec([]).approbation("L1", "abc") == "https://x/7"


def test_approbation_de_jg():
    ap = [{"state": "approved", "user": {"login": "JohnGAB7"}, "environments": [{"name": "validation-jg"}]}]
    assert gh_avec(ap).approbation("L1", "abc") == "https://x/7"


def test_approbation_d_un_autre_refusee():
    ap = [{"state": "approved", "user": {"login": "autre"}, "environments": [{"name": "validation-jg"}]}]
    assert gh_avec(ap).approbation("L1", "abc") is None


def test_autre_empreinte_refusee():
    assert gh_avec([]).approbation("L1", "zzz") is None
