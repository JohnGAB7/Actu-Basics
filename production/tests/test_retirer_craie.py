"""Outil qui retire les sons de craie et de crayon des vidéos déjà rendues (DEC-123)."""
import sys
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("scipy")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "outils/audio"))
import retirer_craie as rc  # noqa: E402


def test_les_sons_sont_retires_et_la_voix_reste():
    rnd = np.random.default_rng(1)
    n = 14 * rc.SR
    t = np.arange(n) / rc.SR
    # voix de synthèse : harmoniques modulées et un peu de souffle, coupées de silences
    voix = sum(np.sin(2 * np.pi * 140 * k * t + k) / k for k in range(1, 30)) * 0.08
    voix = (voix + rnd.normal(0, 0.004, n)) * (np.sin(2 * np.pi * 0.35 * t) > -0.3)
    piste = voix.copy()
    poses = [(1.0, "craie"), (3.2, "craie"), (3.9, "craie"), (7.5, "crayon"), (13.2, "craie")]   # la dernière est coupée
    for quand, nom in poses:
        a = int(quand * rc.SR)
        h = 2.1 * rc.empreinte(nom)[: n - a]
        piste[a:a + len(h)] += h
    propre, sons = rc.retirer(piste)
    assert [(round(a / rc.SR, 1), nom) for a, nom, _ in sons] == poses
    assert not rc.reperer(propre)
    assert np.sum((propre - voix) ** 2) < 0.02 * np.sum((piste - voix) ** 2)       # au moins 17 dB retirés


def test_une_piste_sans_craie_ne_change_pas():
    x = np.random.default_rng(2).normal(0, 0.05, 5 * rc.SR)
    propre, sons = rc.retirer(x)
    assert not sons and np.array_equal(propre, x)
