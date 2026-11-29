"""Assemble la fiche de production de l'épisode long EP-M01 à partir des trois fiches de chapitre validées
(M0.01 à M0.03, JG, 08/11/2026), du nouveau chapitre M1.01 et de la fiche de conception
contenus/conception/EP-M01.yaml (PR #65, fusionnée sur l'accord de JG le 29/11/2026). Même méthode
qu'EP-S2A et EP-S1A ; ouverture sur le modèle de la démo validée le 28/11/2026 (cartes mystère).

    python contenus/assemblage/assembler_ep_m01.py .
"""
import copy
import sys
from pathlib import Path

import yaml

R = Path(sys.argv[1])
F = R / "contenus/fiches"
CHAP = [F / "2026-11-n1-m0-01-fractions-ratios-regle-de-trois.yaml",
        F / "2026-11-n1-m0-02-ordres-de-grandeur-notation-scientifique.yaml",
        F / "2026-11-n1-m0-03-lire-un-graphique-et-un-repere.yaml"]
IDS = ["M0.01", "M0.02", "M0.03", "M1.01"]
conc = yaml.safe_load(open(R / "contenus/conception/EP-M01.yaml", encoding="utf-8"))
blocs = {b.get("id", b["bloc"]): b for b in conc["deroule_episode"]}
chap = [yaml.safe_load(open(f, encoding="utf-8")) for f in CHAP]
FICTIF = {"fr": "Actu-Basics Insurance est un assureur fictif.", "en": "Actu-Basics Insurance is a fictional insurer."}


def S(type_, texte, voix, **extra):
    s = {"type": type_, "texte": texte}
    s.update(extra)
    s["voix_off"] = voix
    return s


def V(expression, attendu, libelle):
    return {"expression": expression, "attendu": attendu, "libelle": libelle}


def chapitre(k, d, l):
    """Scènes du chapitre k : l'accroche devient le titre numéroté ; « À retenir » et fin passent dans la
    synthèse de l'épisode."""
    sc = copy.deepcopy(d["editions"][l]["scenes"])
    titre_chap = blocs[IDS[k - 1]]["titre"][l]
    out, j = [], 0
    for i, s in enumerate(sc):
        t = s["type"]
        if t == "fin" or (t == "etapes" and i == len(sc) - 2):
            continue
        if t == "accroche":
            titre = {"type": "titre", "numero": str(k), "texte": titre_chap.split(". ", 1)[1], "voix_off": s["voix_off"]}
            if s.get("verifier"):
                titre["verifier"] = s["verifier"]
            out.append(titre)
            continue
        if t == "titre":
            j += 1
            s["numero"] = f"{k}.{j}"
        out.append(s)
    return out


def _index(scenes, pred):
    return next(i for i, s in enumerate(scenes) if pred(s))


def _remplacer(s, avant, apres):
    assert avant in s["voix_off"], (avant, s["voix_off"])
    s["voix_off"] = s["voix_off"].replace(avant, apres)


def modifier(k, sc, l):
    fr = l == "fr"
    if k == 1:   # l'équipe de douze devient celle d'Actu-Basics Insurance ; retour au premier piège
        _remplacer(sc[0], "Dans une équipe de douze personnes, trois viennent au travail à vélo." if fr
                   else "In a team of twelve people, three cycle to work.",
                   "Chez Actu-Basics Insurance, un assureur fictif, l'équipe compte douze personnes ; trois viennent au travail à vélo." if fr
                   else "At Actu-Basics Insurance, a fictional insurer, the team has twelve people; three cycle to work.")
        sc[0]["note"] = FICTIF[l]
        i = _index(sc, lambda s: s["type"] == "texte" and s.get("verifier")
                   and any(v["expression"] == "3 / (3 + 9) * 100" for v in s["verifier"]))
        sc[i]["voix_off"] += (" Premier piège de l'ouverture déjoué : un cycliste pour trois collègues, ce n'est pas trente-trois pour cent, c'est vingt-cinq."
                              if fr else " First trap from the opening, defused: one cyclist for every three colleagues isn't thirty-three percent, it's twenty-five.")
    if k == 2:   # le faux ami « billion » revient à l'ouverture
        i = _index(sc, lambda s: s["type"] == "texte" and "billion" in s["texte"].lower())
        sc[i]["voix_off"] += (" Le journal anglais parlait donc de trois milliards, pas de trois billions : deuxième piège déjoué."
                              if fr else " So the French paper's « trois billions » meant three trillion, not three billion: second trap defused.")
    if k == 3:   # le réflexe « où commence l'axe » annonce le laboratoire
        i = _index(sc, lambda s: s["type"] == "texte" and ("commence" in s["texte"] or "starts" in s["texte"]))
        _remplacer(sc[i], "Nous y reviendrons dans la leçon sur les graphiques trompeurs." if fr
                   else "We'll come back to this in the lesson on misleading charts.",
                   "Voyons tout de suite ce que ça change." if fr else "Let's see right now what difference it makes.")
        sc[i].pop("note", None)
    return sc


ECRAN_TRANSITION = {
    1: {"fr": "Proportionnel *ou pas* ?", "en": "Proportional *or not*?"},
    2: {"fr": "Les grands nombres, *sur un graphique*", "en": "Big numbers, *on a chart*"},
    3: {"fr": "Où commence *l'axe* ?", "en": "Where does *the axis* start?"},
    4: {"fr": "Quatre outils, *trois pièges* déjoués", "en": "Four tools, *three traps* defused"},
}


def transition(k, l):
    return S("texte", ECRAN_TRANSITION[k][l], blocs[IDS[k - 1]]["transition"][l])


def lab1(l):
    fr = l == "fr"
    return [
        S("titre", "Laboratoire : proportionnel ou pas ?" if fr else "Lab: proportional or not?",
          "Laboratoire. Reprenons la recette, et faisons varier le nombre de convives." if fr
          else "Lab time. Let's take the recipe and change the number of guests.", numero="1.5", univers="immersif"),
        S("etapes", "Farine et préchauffage, *de 2 à 12* convives" if fr else "Flour and preheating, *from 2 to 12* guests",
          blocs["LAB-1"]["deroulement_" + l],
          etapes=(["2 convives : *150 g* · 10 min", "4 convives : *300 g* · 10 min", "6 convives : *450 g* · 10 min",
                   "12 convives : *900 g* · 10 min"] if fr else
                  ["2 guests: *150 g* · 10 min", "4 guests: *300 g* · 10 min", "6 guests: *450 g* · 10 min",
                   "12 guests: *900 g* · 10 min"]),
          univers="immersif",
          verifier=[V("300 / 4 * 2", 150, "Farine pour 2"), V("300 / 4 * 6", 450, "Farine pour 6"),
                    V("300 / 4 * 12", 900, "Farine pour 12")]),
        S("chiffre", "par convive : la farine *suit*, le four *non*" if fr else "per guest: the flour *keeps pace*, the oven *doesn't*",
          "Si je double l'un, l'autre double-t-il ? Pour la farine, oui : la règle de trois marche. Pour le four, non : elle ne marche pas."
          if fr else "If I double one, does the other double? For the flour, yes: scaling works. For the oven, no: it doesn't.",
          valeur=75, suffixe={"fr": " g", "en": " g"}, univers="immersif",
          verifier=[V("300 / 4", 75, "Farine par convive")]),
    ]


def lab2(l):
    fr = l == "fr"
    jan, fev = ("Janvier", "Février") if fr else ("January", "February")
    return [
        S("titre", "Laboratoire : où commence l'axe ?" if fr else "Lab: where does the axis start?",
          "Deuxième laboratoire. Les mêmes chiffres, deux graphiques." if fr else "Second lab. The same numbers, two charts.",
          numero="3.4", univers="immersif"),
        {"type": "animation", "texte": "Axe à partir de *zéro*" if fr else "Axis from *zero*",
         "animation": {"modele": "barre_cachee", "barres": [{"valeur": 10, "libelle": jan}, {"valeur": 12, "libelle": fev}],
                       "unite": "dossiers" if fr else "claims", "decimales": 0},
         "note": FICTIF[l],
         "voix_off": ("Actu-Basics Insurance a reçu dix dossiers en janvier et douze en février. Axe à partir de zéro : deux barres presque égales. Douze divisé par dix : février a un virgule deux fois plus de dossiers, vingt pour cent de plus."
                      if fr else "Actu-Basics Insurance received ten claims in January and twelve in February. Axis from zero: two bars almost the same. Twelve divided by ten: February has one point two times as many claims, twenty percent more."),
         "verifier": [V("12 / 10", 1.2, "Vrai rapport")]},
        {"type": "animation", "texte": "Même chiffres, axe à partir de *9*" if fr else "Same numbers, axis from *9*",
         "animation": {"modele": "barre_cachee", "barres": [{"valeur": 10, "libelle": jan}, {"valeur": 12, "libelle": fev}],
                       "unite": "dossiers" if fr else "claims", "decimales": 0, "depart": 9},
         "univers": "immersif",
         "voix_off": ("Coupons l'axe : il commence maintenant à neuf. Les mêmes barres mesurent un et trois : février paraît trois fois plus haut. Le vrai rapport, lui, n'a pas bougé : un virgule deux."
                      if fr else "Now cut the axis: it starts at nine. The same bars now measure one and three: February looks three times as tall. The real ratio hasn't moved: one point two."),
         "verifier": [V("(12 - 9) / (10 - 9)", 3, "Rapport des hauteurs, axe à 9"), V("12 / 10", 1.2, "Vrai rapport")]},
        S("texte", "Avant de comparer des hauteurs, *lisez l'axe*" if fr else "Before comparing heights, *read the axis*",
          "Les chiffres n'ont pas bougé, seul l'axe a changé. Troisième piège déjoué : avant de comparer des hauteurs, lisez où commence l'axe."
          if fr else "The numbers haven't moved, only the axis has. Third trap defused: before comparing heights, check where the axis starts.",
          univers="immersif"),
    ]


def chapitre_sigma(l):
    fr = l == "fr"
    b = blocs["M1.01"]
    p = b["scenes_proposees"]
    vo = lambda i: p[i]["voix_" + l]
    euros = (lambda x: f"{x:,} €".replace(",", " ")) if fr else (lambda x: f"€{x:,}")
    return [
        S("titre", "Lire une formule : indices et Σ" if fr else "Reading a formula: subscripts and Σ", vo(0), numero="4"),
        S("etapes", "Quatre dossiers de sinistre chez *Actu-Basics Insurance*" if fr else "Four claims at *Actu-Basics Insurance*", vo(1),
          etapes=[f"x₁ = *{euros(1200)}*", f"x₂ = *{euros(800)}*", f"x₃ = *{euros(2500)}*", f"x₄ = *{euros(500)}*"],
          note=FICTIF[l]),
        S("formule", "Σ veut dire *« additionnez »*" if fr else "Σ means *“add up”*", vo(2),
          formule=[r"\sum_{i=1}^{4} x_i = x_1 + x_2 + x_3 + x_4"]),
        S("chiffre", "au total pour les *quatre dossiers*" if fr else "in total for the *four claims*", vo(3),
          valeur=5000, suffixe={"fr": " €", "en": " €"},
          verifier=[V("1200 + 800 + 2500 + 500", 5000, "Somme des 4 dossiers")]),
        S("formule", "La moyenne, écrite avec *Σ*" if fr else "The mean, written with *Σ*", vo(4),
          formule=[r"\bar{x} = \dfrac{1}{n}\sum_{i=1}^{n} x_i = \dfrac{5\,000}{4} = 1\,250" if fr
                   else r"\bar{x} = \dfrac{1}{n}\sum_{i=1}^{n} x_i = \dfrac{5{,}000}{4} = 1{,}250"],
          verifier=[V("(1200 + 800 + 2500 + 500) / 4", 1250, "Moyenne des 4 dossiers")]),
        S("texte", "Lisez *les bornes* : où Σ commence, où il s'arrête" if fr else "Read *the limits*: where Σ starts and stops", vo(5)),
        S("exercice", "x₁ = 3, x₂ = 5, x₃ = 10." if fr else "x₁ = 3, x₂ = 5, x₃ = 10.", vo(6), pause=6,
          questions=(["Que vaut la somme de i = 1 à 3 ?", "Que vaut la somme de i = 2 à 3 ?"] if fr
                     else ["What is the sum from i = 1 to 3?", "What is the sum from i = 2 to 3?"])),
        {"type": "correction", "etapes": (["De 1 à 3 : 3 + 5 + 10 = *18*", "De 2 à 3 : 5 + 10 = *15* (on saute x₁)"] if fr
                                          else ["From 1 to 3: 3 + 5 + 10 = *18*", "From 2 to 3: 5 + 10 = *15* (x₁ is skipped)"]),
         "reponse": "18 et 15" if fr else "18 and 15", "voix_off": vo(7),
         "verifier": [V("3 + 5 + 10", 18, "Σ de 1 à 3"), V("5 + 10", 15, "Σ de 2 à 3")]},
    ]


def enonces(sc, l):
    """Exercices lisibles à l'arrêt sur image (LMEC-DEC-017) : chaque question écrite à l'écran."""
    fr = l == "fr"
    for s in sc:
        if s["type"] != "exercice" or s.get("questions"):
            continue
        t = s["texte"]
        if "20 %" in t or "20%" in t:
            s["questions"] = ["Quel pourcentage ?"] if fr else ["What percentage?"]
        elif "40" in t:
            s["questions"] = ["Quel pourcentage, sans calculatrice ?"] if fr else ["What percentage, without a calculator?"]
        elif "32" in t:
            s["questions"] = ["Combien de temps dure un milliard de secondes ?"] if fr else ["How long is a billion seconds?"]
        elif "52" in t:
            s["questions"] = ["Comment l'écrire en notation scientifique ?"] if fr else ["How do you write it in scientific notation?"]
        elif "50" in t:
            s["questions"] = ["Que vaut une graduation ?"] if fr else ["What is one mark worth?"]
    return sc


def ouverture(l):
    fr = l == "fr"
    b = blocs["ouverture"]
    vo = b[l]
    coupe1 = vo.index("Dans une équipe" if fr else "In a team")
    coupe2 = vo.index("Les trois fois" if fr else "All three times")
    cartes = ([{"valeur": "33 % ?", "libelle": "1 cycliste pour *3 collègues*"},
               {"valeur": "3 billions ?", "libelle": "« *three billion* », dans un journal anglais"},
               {"valeur": "× 3 ?", "libelle": "Une barre *3 fois* plus haute"}] if fr else
              [{"valeur": "33%?", "libelle": "1 cyclist for every *3 colleagues*"},
               {"valeur": "3 billion?", "libelle": "« *trois billions* », in a French paper"},
               {"valeur": "× 3?", "libelle": "A bar *3 times* taller"}])
    return [
        S("accroche", "Trois chiffres, *trois pièges*" if fr else "Three numbers, *three traps*", vo[:coupe1].strip()),
        {"type": "animation", "texte": "Vrai *ou faux* ?" if fr else "True *or false*?",
         "animation": {"modele": "mystere", "cartes": cartes}, "voix_off": vo[coupe1:coupe2].strip(),
         "verifier": [V("1 / (1 + 3) * 100", 25, "1 pour 3 = 25 %"), V("1e12 / 1e9", 1000, "Billion français / billion anglais"),
                      V("12 / 10", 1.2, "Barre 3 fois plus haute : ×1,2")]},
        S("exercice", "Trois chiffres, *trois pièges*." if fr else "Three numbers, *three traps*.",
          ("Faites une hypothèse avant la suite. Lesquels sont justes ?" if fr
           else "Make a guess before we go on. Which ones are right?"),
          questions=["Lesquels de ces trois chiffres sont justes ?"] if fr else ["Which of these three numbers are right?"], pause=3),
        {"type": "correction", "etapes": (["1 pour 3 : *25 %*, pas 33 %", "« three billion » : *3 milliards*", "Une barre 3 fois plus haute : peut-être *× 1,2*"]
                                          if fr else ["1 for every 3: *25%*, not 33%", "« trois billions »: *3 trillion*", "A bar 3 times taller: maybe *× 1.2*"]),
         "reponse": "Aucun : réponses dans l'épisode" if fr else "None of them: answers in this episode", "univers": "immersif",
         "voix_off": vo[coupe2:].strip() + (" Les trois réponses, avec leur raison, arrivent dans cet épisode." if fr
                                            else " All three answers, with the reasons, are coming up in this episode.")},
    ]


def episode(l):
    fr = l == "fr"
    b = blocs
    o = ouverture(l)
    # Accueil en 2e scène (contrôle qualité : parmi les 3 premières), comme dans la démo validée.
    sc = [o[0], S("accueil", "Bonjour, et *bienvenue* !" if fr else "Hi, and *welcome*!", b["accueil"][l])] + o[1:]
    sc += [S("etapes", "Au programme" if fr else "Coming up", b["plan"][l], disposition="cartes",
             etapes=(["Fractions et *pourcentages*", "Puissances de *10*", "Lire un *graphique*", "Le symbole *Σ*"] if fr else
                     ["Fractions and *percentages*", "Powers of *10*", "Reading a *chart*", "The *Σ* symbol"]))]
    for k, d in enumerate(chap, 1):
        sc += modifier(k, chapitre(k, d, l), l)
        sc.append(transition(k, l))
        if k == 1:
            sc += lab1(l)
        if k == 3:
            sc += lab2(l)
    sc += chapitre_sigma(l)
    sc.append(transition(4, l))
    sc.append(S("etapes", "À retenir" if fr else "Key takeaways", b["synthese"][l],
                etapes=(["Fraction, décimal, % : *la même part* ; un ratio compare *deux parties*",
                         "Règle de trois : *seulement si c'est proportionnel*",
                         "Mille, million, milliard : *× 1 000* à chaque palier ; *billion* est un faux ami",
                         "Un point : *deux axes*, dans l'ordre ; vérifiez *où commence l'axe*",
                         "*Σ* : additionnez, de la borne du bas à celle du haut"] if fr else
                        ["Fraction, decimal, %: *the same share*; a ratio compares *two parts*",
                         "Scaling: *only when it's proportional*",
                         "Thousand, million, billion: *× 1,000* at each step; *billion* is a false friend",
                         "A point: *two axes*, in order; check *where the axis starts*",
                         "*Σ*: add up, from the bottom limit to the top one"])))
    ex = b["exercice_de_synthese"]
    vo = ex[l]
    pause = "Mettez la vidéo en pause." if fr else "Pause the video."
    vo = vo.replace(" " + pause, "").replace("À vous, avec", "À vous, et mettez la vidéo en pause pour répondre. Avec").replace(
        "Your turn, with", "Your turn, and pause the video to answer. With")
    sc.append(S("exercice", ("*Actu-Basics Insurance*, assureur fictif : ses dossiers, son budget, son graphique, ses frais."
                             if fr else "*Actu-Basics Insurance*, a fictional insurer: its claims, its budget, its chart, its fees."),
                vo, pause=ex["pause_secondes"],
                questions=(["72 dossiers, dont 18 vélos : quel *pourcentage* ? Quel *ratio* vélos contre autres ?",
                            "Budget de 4,8 millions € en *notation scientifique* ? Combien d'*ordres de grandeur* jusqu'à 6 milliards ?",
                            "Axe de 0 à 200, 4 intervalles : que vaut *une graduation* ? Et la *troisième* ?",
                            "x₁ = 200, x₂ = 350, x₃ = 450 € : que vaut la *somme de i = 1 à 3* ?"] if fr else
                           ["72 claims, 18 involving bikes: what *percentage*? What *ratio* of bike claims to others?",
                            "A €4.8 million budget in *scientific notation*? How many *orders of magnitude* to 6 billion?",
                            "Axis from 0 to 200, 4 intervals: what is *one step* worth? And the *third* mark?",
                            "x₁ = 200, x₂ = 350, x₃ = 450 €: what is the *sum from i = 1 to 3*?"]),
                verifier=[V("18 / 72 * 100", 25, "Synthèse 1, %"), V("(72 - 18) / 18", 3, "Synthèse 1, ratio"),
                          V("6e9 / 4.8e6", 1250, "Synthèse 2, rapport"), V("(200 - 0) / 4", 50, "Synthèse 3, pas"),
                          V("3 * 50", 150, "Synthèse 3, 3e graduation"), V("200 + 350 + 450", 1000, "Synthèse 4, Σ")]))
    corr = ex["correction_" + l]
    coupe = corr.index("Trois :" if fr else "Three:")
    sc.append({"type": "correction", "voix_off": corr[:coupe].strip(),
               "etapes": (["18 sur 72 = 1 sur 4 = *25 %* ; ratio 18 pour 54 = *1 pour 3*",
                           "*4,8 × 10⁶* € ; 6 × 10⁹ : *trois ordres de grandeur* (rapport exact 1 250)"] if fr else
                          ["18 out of 72 = 1 in 4 = *25%*; ratio 18 to 54 = *1 to 3*",
                           "*4.8 × 10⁶* €; 6 × 10⁹: *three orders of magnitude* (exact ratio 1,250)"])})
    sc.append(S("etapes", "Correction (suite)" if fr else "Answer (continued)", corr[coupe:].strip(),
                etapes=(["200 ÷ 4 : une graduation vaut *50* ; la troisième, *150*", "200 + 350 + 450 = *1 000 €*"] if fr else
                        ["200 ÷ 4: one step is worth *50*; the third mark, *150*", "200 + 350 + 450 = *€1,000*"])))
    sc = enonces(sc, l)
    # Le résumé de la vidéo vient à la fin, juste avant la clôture (JG, 29/11/2026).
    sc.append(sc.pop(_index(sc, lambda s: s["type"] == "etapes" and s["texte"] in ("À retenir", "Key takeaways"))))
    sc[-1]["texte"] = "En résumé" if fr else "To sum up"
    sc[-1]["voix_off"] = sc[-1]["voix_off"].replace("Ce qu'il faut retenir.", "Pour résumer cette vidéo.").replace(
        "What to remember.", "To sum up this video.")
    sc.append(S("cloture", ("Prochain épisode : *d'où vient un chiffre*. Une question ? *En commentaire*" if fr
                            else "Next episode: *where a number comes from*. A question? *Ask in the comments*"), b["cloture"][l]))
    sc.append(S("fin", "Éveiller par les chiffres." if fr else "Enlightening through numbers.",
                "ACTU-BASICS. Éveiller par les chiffres." if fr else "ACTU-BASICS. Enlightening through numbers."))
    return sc


fiche = {
    "id": "2026-12-ep-m01-calculer-de-tete",
    "type_fiche": "pedagogique",
    "famille": "apprendre_les_statistiques",
    "format": "youtube_lesson",
    "habillage_sonore": True,
    "theme": "EP-M01 · Calculer de tête",
    "pedagogie": {
        "niveau": "decouverte",
        "objectifs": conc["objectifs"],
        "prerequis": {"fr": ["Aucun : premier épisode de la playlist", "Les quatre opérations et les nombres décimaux"],
                      "en": ["None: first episode of the playlist", "The four operations and decimal numbers"]},
        "hypotheses": {"fr": "Exemples fictifs, annoncés comme tels (Actu-Basics Insurance, recette, budgets, plante). Aucun chiffre extérieur.",
                       "en": "Made-up examples, labelled as such (Actu-Basics Insurance, recipe, budgets, plant). No outside figures."},
    },
    "validation": {"statut": "valide", "valide_par": "JG", "date": "2026-11-29"},   # validé par JG le 29/11
    "sources": [],
    "editions": {},
}
for l in ("fr", "en"):
    fiche["editions"][l] = {
        "titre": conc["titres"]["youtube_" + l],
        "legende": ("« 1 pour 3 », ce n'est pas 33 %. « Three billion », ce n'est pas trois billions. Et une barre trois fois plus haute ne veut pas dire trois fois plus. Quatre outils de calcul, à faire de tête, pour ne plus se faire avoir par un chiffre : fractions et pourcentages, puissances de 10, lecture d'un graphique, symbole Σ. Deux laboratoires, un exercice de synthèse corrigé. Exemples fictifs, dont Actu-Basics Insurance, assureur fictif. Un exercice vous bloque ? Posez votre question en commentaire.\n"
                    if l == "fr" else
                    "\"1 in 3\" isn't 33%. A French \"billion\" isn't an English billion. And a bar three times taller doesn't mean three times as much. Four calculation tools you can do in your head, so a number can't fool you: fractions and percentages, powers of 10, reading a chart, the Σ symbol. Two labs, a worked summary exercise. Made-up examples, including Actu-Basics Insurance, a fictional insurer. Stuck on an exercise? Ask in the comments.\n"),
        "hashtags": ["maths", "pourcentages", "chiffres"] if l == "fr" else ["maths", "percentages", "numbers"],
        "scenes": episode(l),
    }

entete = ("# Épisode long EP-M01 « Calculer de tête : fractions, puissances de 10, graphiques et Σ » (YOUTUBE_LESSON).\n"
          "# Assemblé le 29/11/2026 à partir des fiches de chapitre validées par JG le 08/11/2026 (M0.01 à M0.03),\n"
          "# du nouveau chapitre M1.01 et de la fiche de conception contenus/conception/EP-M01.yaml (PR #65, fusionnée le 29/11/2026).\n"
          "# Généré par contenus/assemblage/assembler_ep_m01.py : modifier ce script, pas ce fichier.\n"
          "# Statut : aperçu FR et EN à valider par JG.\n")
out = R / "contenus/fiches/2026-12-ep-m01-calculer-de-tete.yaml"
out.write_text(entete + yaml.safe_dump(fiche, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
print(out, len(fiche["editions"]["fr"]["scenes"]), "scènes FR")
