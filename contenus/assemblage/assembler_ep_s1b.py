"""Assemble la fiche de production de l'épisode long EP-S1B « Pourquoi un échantillon peut mentir » à partir des
quatre fiches de chapitre validées (S1.05, S1.06, S1.07, S1.12) et de la fiche de conception
contenus/conception/EP-S1B.yaml (validée par JG le 02/12/2026, deux laboratoires gardés). Même méthode qu'EP-S1A.

Standard : ouverture en cartes mystère ; Actu-Basics Insurance, assureur fictif, comme fil rouge ; définition
formelle d'abord, puis explication simple ; animations ; résumé juste avant la clôture ; question au public et
appel à liker, partager, s'abonner ; aucun sigle prononcé par la voix (JG, 02/12/2026).

    python contenus/assemblage/assembler_ep_s1b.py .
"""
import copy
import sys
from pathlib import Path

import yaml

R = Path(sys.argv[1])
F = R / "contenus/fiches"
CHAP = [F / "2026-11-n1-s1-05-echantillon-et-biais-de-selection.yaml",
        F / "2026-11-n1-s1-06-observer-ou-experimenter.yaml",
        F / "2026-11-n1-s1-07-donnees-manquantes-erreurs-definitions.yaml",
        F / "2026-11-n1-s1-12-mesurer-juste.yaml"]
IDS = ["S1.05", "S1.06", "S1.07", "S1.12"]
conc = yaml.safe_load(open(R / "contenus/conception/EP-S1B.yaml", encoding="utf-8"))
blocs = {b.get("id", b["bloc"]): b for b in conc["deroule_episode"]}
chap = [yaml.safe_load(open(f, encoding="utf-8")) for f in CHAP]
DON = conc["donnees_ou_simulation"]["donnees"]
TRAJETS = DON["temps_trajet_min"]
REPONDANTS = DON["repondants_lab1"]
BADGE = DON["badgeuse_lab2"]["mesures_affichees"]
FICTIF = {"fr": "Actu-Basics Insurance est un assureur fictif.", "en": "Actu-Basics Insurance is a fictional insurer."}


def V(expression, attendu, libelle):
    return {"expression": expression, "attendu": attendu, "libelle": libelle}


def S(type_, texte, voix, **extra):
    s = {"type": type_, "texte": texte}
    s.update(extra)
    s["voix_off"] = voix
    return s


def _index(scenes, pred):
    return next(i for i, s in enumerate(scenes) if pred(s))


def chapitre(k, d, l):
    """Scènes du chapitre k : l'accroche devient le titre numéroté ; « À retenir » et fin passent dans le résumé."""
    sc = copy.deepcopy(d["editions"][l]["scenes"])
    titre_chap = blocs[IDS[k - 1]]["titre"][l]
    out, j = [], 0
    for i, s in enumerate(sc):
        t = s["type"]
        if t == "fin" or (t == "etapes" and i == len(sc) - 2):
            continue
        if t == "accroche":
            out.append({"type": "titre", "numero": str(k), "texte": titre_chap.split(". ", 1)[1],
                        "voix_off": s["voix_off"]})
            continue
        if t == "titre":
            j += 1
            s["numero"] = f"{k}.{j}"
        out.append(s)
    return out


def formaliser(k, sc, l):
    """D'abord la définition formelle, ensuite l'explication simple (JG, 29/11/2026)."""
    fr = l == "fr"
    if k == 1:
        # L'ouverture a déjà donné les chiffres du sondage : le titre du chapitre ne les répète pas.
        sc[0]["voix_off"] = ("Remontons en mille neuf cent trente-six, aux États-Unis." if fr
                             else "Let's go back to nineteen thirty-six, in the United States.")
        i = _index(sc, lambda s: s["type"] == "etapes" and ("Trois mots" in s["texte"] or "Three words" in s["texte"]))
        sc[i]["texte"] = "Trois *définitions*" if fr else "Three *definitions*"
        sc[i]["etapes"] = (["*Population* : l'ensemble des individus sur lesquels porte l'étude",
                            "*Échantillon* : la partie de la population sur laquelle on mesure *effectivement* la variable",
                            "*Représentatif* : dont la composition reproduit celle de la population, pour ce qu'on mesure"]
                           if fr else
                           ["*Population*: the set of units the study is about",
                            "*Sample*: the part of the population on which the variable is *actually* measured",
                            "*Representative*: whose make-up mirrors the population's, for what is measured"])
        sc[i]["voix_off"] = (
            "Trois définitions. La population est l'ensemble des individus sur lesquels porte l'étude. L'échantillon est la partie de la population sur laquelle on mesure effectivement la variable. Un échantillon est représentatif quand sa composition reproduit celle de la population, pour ce que l'on veut mesurer. En clair : ici, la population, ce sont tous les électeurs ; l'échantillon, ceux qui ont renvoyé leur bulletin ; et il aurait fallu qu'ils votent comme l'ensemble des électeurs."
            if fr else
            "Three definitions. The population is the set of units the study is about. The sample is the part of the population on which the variable is actually measured. A sample is representative when its make-up mirrors the population's, for what you want to measure. In plain words: here, the population is all voters; the sample is those who mailed their ballot back; and they would have needed to vote like voters as a whole.")
        b = _index(sc, lambda s: s["type"] == "texte" and ("biais de sélection" in s["texte"] or "selection bias" in s["texte"]))
        sc[b]["voix_off"] = (
            "Définition : un biais de sélection est un écart systématique entre l'échantillon et la population, dû à la façon de choisir ou de recueillir l'échantillon. Autrement dit, ce n'est pas le hasard : c'est la méthode qui a écarté certains électeurs."
            if fr else
            "Definition: selection bias is a systematic gap between the sample and the population, caused by the way the sample is chosen or collected. In other words, it isn't chance: it's the method that left some voters out.")
        e = _index(sc, lambda s: s["type"] == "etapes" and ("Literary Digest" in s["texte"]))
        sc.insert(e + 1, {
            "type": "animation", "texte": "Prévision contre *résultat*" if fr else "Forecast versus *result*",
            "animation": {"modele": "barre_cachee", "unite": "%", "decimales": 0,
                          "barres": [{"valeur": 54, "libelle": "Landon, prévision" if fr else "Landon, forecast"},
                                     {"valeur": 61, "libelle": "Roosevelt, résultat" if fr else "Roosevelt, result"}]},
            "univers": "immersif",
            "note": "Chiffres rapportés par D. Lusinchi, Social Science History, 2012." if fr
                    else "Figures reported by D. Lusinchi, Social Science History, 2012.",
            "voix_off": ("Côte à côte : cinquante-quatre pour cent promis à Landon, et soixante et un pour cent obtenus par Roosevelt. Le sondage ne s'est pas trompé de peu : il s'est trompé de vainqueur."
                         if fr else "Side by side: fifty-four percent promised to Landon, and sixty-one percent won by Roosevelt. The poll wasn't slightly off: it picked the wrong winner.")})
    if k == 2:
        i = _index(sc, lambda s: s["type"] == "etapes" and ("observationnelle" in s["texte"] or "observational" in s["texte"]))
        sc.insert(i, S("texte", ("*Étude observationnelle* : on mesure *sans intervenir* sur ce que les individus reçoivent ou choisissent"
                                 if fr else "*Observational study*: you measure *without intervening* in what units receive or choose"),
                       ("D'abord, la définition. Une étude observationnelle est une étude où le chercheur mesure sans intervenir sur ce que les individus reçoivent ou choisissent. Il regarde, il ne décide rien. Par exemple :"
                        if fr else "First, the definition. An observational study is one where the researcher measures without intervening in what units receive or choose. They watch; they decide nothing. For example:")))
        j = _index(sc, lambda s: s["type"] == "etapes" and ("randomisé" in s["texte"] or "randomised" in s["texte"]))
        sc.insert(j, S("etapes", "Deux *définitions*" if fr else "Two *definitions*",
                       ("Deux définitions. Une expérience randomisée est une étude où le chercheur attribue le traitement par tirage au sort. Un groupe témoin est un groupe qui ne reçoit pas le traitement étudié et qui sert de comparaison. Concrètement, dans un essai de médicament :"
                        if fr else "Two definitions. A randomised experiment is a study where the researcher assigns the treatment by drawing lots. A control group is a group that doesn't receive the treatment being studied and serves as a comparison. In practice, in a drug trial:"),
                       etapes=(["*Expérience randomisée* : le traitement est attribué *par tirage au sort*",
                                "*Groupe témoin* : ne reçoit pas le traitement étudié, sert de *comparaison*"]
                               if fr else
                               ["*Randomised experiment*: treatment is assigned *by drawing lots*",
                                "*Control group*: doesn't get the treatment studied, serves as a *comparison*"])))
    if k == 3:
        i = _index(sc, lambda s: s["type"] == "texte" and ("rupture de série" in s["texte"] or "break in the series" in s["texte"]))
        sc[i]["voix_off"] = (
            "Définition : une rupture de série est un changement de définition ou de méthode de comptage qui rend les valeurs d'avant et d'après non directement comparables. Plus simplement : on ne mesure plus tout à fait la même chose. Les instituts statistiques le signalent dans leurs notes de méthode. Un saut brutal, l'année d'une réforme, doit toujours éveiller les soupçons."
            if fr else
            "Definition: a break in a series is a change of definition or counting method that makes the values before and after not directly comparable. Put simply: you're no longer quite measuring the same thing. Statistics offices flag it in their methodology notes. A sudden jump, in the year of a reform, should always raise suspicion.")
        j = _index(sc, lambda s: s["type"] == "etapes" and ("revenus" in s["texte"] or "income" in s["texte"]))
        sc.insert(j, S("texte", ("*Non-réponse* : l'absence de réponse d'un individu de l'échantillon, à toute l'enquête ou à une question"
                                 if fr else "*Non-response*: a unit in the sample giving no answer, to the whole survey or to one question"),
                       ("D'abord, la définition. On parle de non-réponse quand un individu de l'échantillon ne répond pas, à toute l'enquête ou seulement à une question. Le problème, c'est quand ceux qui ne répondent pas sont différents des autres. Exemple :"
                        if fr else "First, the definition. Non-response is when a unit in the sample doesn't answer, to the whole survey or just to one question. The trouble starts when those who don't answer differ from the others. Example:")))
        f_ = _index(sc, lambda s: s["type"] == "formule")
        sc.insert(f_ + 1, {
            "type": "animation", "texte": "Les répondants *contre* les 100 ménages" if fr else "Respondents *versus* all 100 households",
            "animation": {"modele": "barre_cachee", "unite": "€", "decimales": 0,
                          "barres": [{"valeur": 2500, "libelle": "80 répondants" if fr else "80 respondents"},
                                     {"valeur": 3000, "libelle": "Les 100 ménages" if fr else "All 100 households"}]},
            "univers": "immersif", "note": "Enquête fictive." if fr else "Fictional survey.",
            "voix_off": ("Voici l'écart en image : deux mille cinq cents euros chez ceux qui répondent, trois mille euros pour tous les ménages. Le trou dans les données a fait baisser la moyenne."
                         if fr else "Here's the gap as a picture: two thousand five hundred euros among those who answer, three thousand euros for all households. The gap in the data pulled the average down."),
            "verifier": [V("(80 * 2500 + 20 * 5000) / 100", 3000, "Moyenne des 100 ménages")]})
    if k == 4:
        i = _index(sc, lambda s: s["type"] == "etapes" and ("Deux sortes" in s["texte"] or "Two kinds" in s["texte"]))
        sc[i]["etapes"] = (["*Bruit* (erreur aléatoire) : écart qui change *au hasard* d'une mesure à l'autre",
                            "*Biais* (erreur systématique) : écart qui va *toujours dans le même sens*"]
                           if fr else
                           ["*Noise* (random error): a gap that changes *at random* from one measurement to the next",
                            "*Bias* (systematic error): a gap that always goes *the same way*"])
        sc[i]["voix_off"] = (
            "Deux définitions. Le bruit, ou erreur aléatoire, est un écart entre la mesure et la vraie valeur qui change au hasard d'une mesure à l'autre. Le biais, ou erreur systématique, est un écart qui va toujours dans le même sens. En clair : le bruit, c'est tantôt un peu trop, tantôt pas assez ; le biais, c'est toujours trop, ou toujours pas assez."
            if fr else
            "Two definitions. Noise, or random error, is a gap between the measurement and the true value that changes at random from one measurement to the next. Bias, or systematic error, is a gap that always goes the same way. In plain words: noise is sometimes a bit too much, sometimes not enough; bias is always too much, or always too little.")
        j = _index(sc, lambda s: s["type"] == "etapes" and ("Fiable" in s["texte"] or "Reliable" in s["texte"]))
        sc[j]["etapes"] = (["*Fiable* : donne la même mesure quand on mesure deux fois la même chose",
                            "*Valide* : mesure vraiment ce qu'il prétend mesurer"]
                           if fr else
                           ["*Reliable*: gives the same reading when you measure the same thing twice",
                            "*Valid*: really measures what it claims to measure"])
        sc[j]["voix_off"] = (
            "Deux autres définitions. Un instrument est fiable s'il donne la même mesure quand on mesure deux fois la même chose. Il est valide s'il mesure vraiment ce qu'il prétend mesurer. Notre balance est très fiable : toujours soixante-douze. Mais elle n'est pas valide : la personne pèse soixante-dix."
            if fr else
            "Two more definitions. An instrument is reliable if it gives the same reading when you measure the same thing twice. It is valid if it really measures what it claims to measure. Our scale is very reliable: always seventy-two. But it isn't valid: the person weighs seventy.")
        for s in sc:   # aucun sigle dans la voix (JG, 02/12/2026)
            s["voix_off"] = s["voix_off"].replace("the US health authorities", "the American health authorities")
            if s["type"] == "etapes" and s["texte"] == "Google Flu Trends":
                s["voix_off"] = s["voix_off"].replace(
                    "Google Flu Trends voulait estimer", "Google Flu Trends, un outil de Google, voulait estimer").replace(
                    "Google Flu Trends set out to estimate", "Google Flu Trends, a Google tool, set out to estimate")
    return sc


def modifier(k, sc, l):
    """Le fil rouge : Actu-Basics Insurance, assureur fictif."""
    fr = l == "fr"
    if k == 2:
        i = _index(sc, lambda s: s["type"] == "texte" and ("favorise personne" in s["texte"] or "favours no one" in s["texte"]))
        sc.insert(i + 1, S(
            "etapes", "Chez *Actu-Basics Insurance* : une lettre de prévention" if fr else "At *Actu-Basics Insurance*: a prevention letter",
            ("Notre assureur fictif, Actu-Basics Insurance, envoie une lettre de conseils de prévention et veut savoir si elle réduit les sinistres. S'il compare les clients qui l'ont lue aux autres, il observe : ceux qui lisent ce genre de lettre sont peut-être déjà plus prudents. S'il tire au sort les clients qui la reçoivent, il expérimente : le hasard répartit les prudents des deux côtés, et l'écart de sinistres pourra être attribué à la lettre."
             if fr else
             "Our fictional insurer, Actu-Basics Insurance, sends a letter with prevention tips and wants to know if it reduces claims. If it compares the customers who read it with the others, it is observing: people who read that kind of letter may already be more careful. If it draws lots to decide who receives it, it is experimenting: chance spreads the careful customers across both sides, and the gap in claims can then be put down to the letter."),
            etapes=(["Comparer ceux qui l'ont *lue* : on *observe*, ils sont peut-être déjà prudents",
                     "*Tirer au sort* qui la reçoit : on *expérimente*"]
                    if fr else
                    ["Compare those who *read* it: *observing*, they may already be careful",
                     "*Draw lots* for who receives it: *experimenting*"]),
            note=FICTIF[l]))
    if k == 3:
        i = _index(sc, lambda s: s["type"] == "etapes" and ("Trois erreurs" in s["texte"] or "Three" in s["texte"]))
        sc.insert(i + 1, S(
            "etapes", "Dans le fichier des sinistres d'*Actu-Basics Insurance*" if fr else "In *Actu-Basics Insurance*'s claims file",
            ("Chez Actu-Basics Insurance, quatre sinistres de deux mille cinq cents euros chacun. Mais l'un d'eux a été saisi deux virgule cinq, en milliers d'euros. La moyenne affichée tombe à environ mille huit cent soixante-seize euros au lieu de deux mille cinq cents : un quart de moins, à cause d'une seule saisie."
             if fr else
             "At Actu-Basics Insurance, four claims of two thousand five hundred euros each. But one of them was typed in as two point five, in thousands of euros. The average shown drops to about one thousand eight hundred and seventy-six euros instead of two thousand five hundred: a quarter less, because of a single entry."),
            etapes=(["4 sinistres de *2 500 €*, dont un saisi « *2,5* »", "Moyenne affichée : *≈ 1 876 €*", "Vraie moyenne : *2 500 €*"]
                    if fr else
                    ["4 claims of *€2,500*, one typed in as \"*2.5*\"", "Average shown: *≈ €1,876*", "True average: *€2,500*"]),
            note=FICTIF[l],
            verifier=[V("(2500 * 3 + 2.5) / 4", 1876, "Moyenne avec l'erreur de saisie")]))
    return sc


ECRAN_TRANSITION = {
    1: {"fr": "Et si notre assureur faisait *son propre sondage* ?", "en": "What if our insurer ran *its own survey*?"},
    2: {"fr": "Même bien choisi, un échantillon peut *perdre des réponses*", "en": "Even well chosen, a sample can *lose answers*"},
    3: {"fr": "Dernière erreur : *l'instrument lui-même*", "en": "One last error: *the instrument itself*"},
    4: {"fr": "La *badgeuse* de notre assureur", "en": "Our insurer's *clock-in machine*"},
}


def transition(k, l):
    return S("texte", ECRAN_TRANSITION[k][l], blocs[IDS[k - 1]]["transition"][l])


def pastilles(texte, voix, valeurs, etapes=None, verifier=None, note=None):
    s = {"type": "animation", "texte": texte, "univers": "immersif",
         "animation": {"modele": "pastilles", "valeurs": valeurs, "largeur_classe": 20, "unite": "minutes"}}
    if etapes:
        s["etapes"] = etapes
    if note:
        s["note"] = note
    s["voix_off"] = voix
    if verifier:
        s["verifier"] = verifier
    return s


def lab1(l, numero):
    fr = l == "fr"
    rep = ", ".join(map(str, REPONDANTS[:-1])) + (" et " if fr else " and ") + str(REPONDANTS[-1])
    return [
        S("titre", "Laboratoire : qui répond ?" if fr else "Lab: who answers?",
          ("Laboratoire. Chez Actu-Basics Insurance, regardons qui répond à un questionnaire facultatif." if fr
           else "Lab time. At Actu-Basics Insurance, let's watch who answers an optional survey."),
          numero=numero, univers="immersif"),
        pastilles("Les *20 salariés* : 10 sous 20 minutes, *50 %*" if fr else "All *20 employees*: 10 under 20 minutes, *50%*",
                  ("Les vingt salariés de notre assureur fictif, chacun avec son temps de trajet. Moyenne : vingt et une minutes et quart. Dix sur vingt mettent moins de vingt minutes : cinquante pour cent. C'est la vraie réponse."
                   if fr else "Our fictional insurer's twenty employees, each with their commute. Mean: twenty-one and a quarter minutes. Ten out of twenty take under twenty minutes: fifty percent. That's the true answer."),
                  TRAJETS, note=FICTIF[l],
                  verifier=[V(f"sum({TRAJETS}) / 20", 21.25, "Moyenne des 20"),
                            V(f"sum(1 for t in {TRAJETS} if t < 20) / 20 * 100", 50, "Part sous 20 minutes, les 20")]),
        pastilles("Les *10 qui répondent* : 2 sous 20 minutes, *20 %*" if fr else "The *10 who answer*: 2 under 20 minutes, *20%*",
                  (f"L'assureur envoie un questionnaire facultatif sur les trajets. Dix salariés répondent : {rep} minutes. Ceux qui ont un long trajet ont plus envie d'en parler. Parmi eux, deux sur dix seulement mettent moins de vingt minutes : vingt pour cent. Et leur moyenne monte à vingt-huit minutes."
                   if fr else f"The insurer sends an optional survey about commuting. Ten employees answer: {rep} minutes. People with long commutes are keener to talk about them. Among them, only two out of ten take under twenty minutes: twenty percent. And their mean rises to twenty-eight minutes."),
                  REPONDANTS,
                  verifier=[V(f"sum(1 for t in {REPONDANTS} if t < 20) / 10 * 100", 20, "Part sous 20 minutes, répondants"),
                            V(f"sum({REPONDANTS}) / 10", 28.1, "Moyenne des répondants")]),
        S("etapes", "Ni le hasard, ni un mensonge : *qui a répondu*" if fr else "Not chance, not a lie: *who answered*",
          ("Cinquante pour cent dans l'entreprise, vingt pour cent dans les réponses. Ce n'est pas le hasard, et personne n'a menti : c'est qui a répondu. Et interroger cent fois plus de salariés de la même façon ne changerait rien. C'est le Literary Digest, en miniature."
           if fr else "Fifty percent in the company, twenty percent in the answers. It isn't chance, and nobody lied: it's who answered. And asking a hundred times more employees the same way would change nothing. It's the Literary Digest, in miniature."),
          etapes=(["Tous : *50 %*, moyenne *21,25 min*", "Volontaires : *20 %*, moyenne *28,1 min*", "Plus de volontaires : *même biais*"]
                  if fr else ["Everyone: *50%*, mean *21.25 min*", "Volunteers: *20%*, mean *28.1 min*", "More volunteers: *same bias*"]),
          univers="immersif"),
    ]


def lab2(l, numero):
    fr = l == "fr"
    moy, cumul = [], 0
    for n, x in enumerate(BADGE, 1):
        cumul += x
        moy.append([n, round(cumul / n, 2)])
    liste = ", ".join(map(str, BADGE[:-1])) + (" et " if fr else " and ") + str(BADGE[-1])
    return [
        S("titre", "Laboratoire : la badgeuse qui avance" if fr else "Lab: the clock that runs fast",
          ("Deuxième laboratoire. Un salarié d'Actu-Basics Insurance met vraiment vingt et une minutes pour venir. Mais la badgeuse ajoute deux minutes, plus un petit écart au hasard."
           if fr else "Second lab. One Actu-Basics Insurance employee really takes twenty-one minutes to get in. But the clock-in machine adds two minutes, plus a small random wobble."),
          numero=numero, univers="immersif"),
        {"type": "courbe", "texte": "La moyenne se stabilise… sur *23,25 minutes*" if fr else "The mean settles… on *23.25 minutes*",
         "courbe": {"points": moy, "y_min": 19, "y_max": 26,
                    "axe_x": "Jours de mesure" if fr else "Days measured",
                    "axe_y": "Moyenne (minutes)" if fr else "Mean (minutes)",
                    "seuils": [{"valeur": 21, "label": "Vrai trajet : 21 min" if fr else "True commute: 21 min"},
                               {"valeur": 23.25, "label": "23,25 min" if fr else "23.25 min"}]},
         "note": (f"Mesures fictives sur 8 jours : {', '.join(map(str, BADGE))} minutes." if fr
                  else f"Made-up readings over 8 days: {', '.join(map(str, BADGE))} minutes."),
         "voix_off": (f"Huit jours de mesures : {liste} minutes. Au début, la moyenne saute. Puis elle se stabilise, vers vingt-trois minutes et quart. Jamais vers vingt et une."
                      if fr else f"Eight days of readings: {liste} minutes. At first, the mean jumps around. Then it settles, near twenty-three and a quarter minutes. Never near twenty-one."),
         "univers": "immersif",
         "verifier": [V(f"sum({BADGE}) / 8", 23.25, "Moyenne des 8 mesures")]},
        S("etapes", "Fiable, mais *pas valide*" if fr else "Reliable, but *not valid*",
          ("Avec les jours, le bruit diminue ; le biais de deux minutes reste. La badgeuse est assez fiable, mais pas valide. Et mesurer pendant un an n'y changerait rien : il faut régler la machine."
           if fr else "As the days go by, the noise shrinks; the two-minute bias stays. The machine is fairly reliable, but not valid. And measuring for a year would change nothing: the machine needs fixing."),
          etapes=(["Le *bruit* diminue avec les jours", "Le *biais* de 2 minutes reste", "Remède : *régler l'instrument*, pas mesurer plus"]
                  if fr else ["The *noise* shrinks with the days", "The 2-minute *bias* stays", "The fix: *adjust the instrument*, not measure more"]),
          univers="immersif"),
    ]


def episode(l):
    fr = l == "fr"
    b = blocs
    ouv = b["ouverture"]
    sc = [
        S("accroche", "*2,4 millions* de réponses. Et pourtant…" if fr else "*2.4 million* answers. And yet…",
          ("Deux virgule quatre millions de réponses." if fr else "Two point four million answers.")),
        {"type": "animation", "texte": "Le plus grand sondage *de son époque*" if fr else "The biggest poll *of its time*",
         "animation": {"modele": "mystere", "cartes": [
             {"valeur": "2,4 M" if fr else "2.4 M", "libelle": "Réponses" if fr else "Answers"},
             {"valeur": "54 %" if fr else "54%", "libelle": "Prévision" if fr else "Forecast"},
             {"valeur": "61 %" if fr else "61%", "libelle": "Vote" if fr else "Vote"}]},
         "voix_off": ouv[l].split(". ", 1)[1],
         "verifier": [V("2.4", 2.4, "Réponses, en millions"), V("54", 54, "Prévision"), V("61", 61, "Résultat")]},
        S("accueil", "Bonjour, et *bienvenue* !" if fr else "Hi, and *welcome*!", b["accueil"][l]),
        S("etapes", "Au programme" if fr else "Coming up", b["plan"][l], disposition="cartes",
          etapes=(["*Échantillon* et biais de sélection", "*Observer* ou *expérimenter*", "Données *manquantes* et *erreurs*",
                   "*Mesurer* juste"] if fr else
                  ["*Samples* and selection bias", "*Observe* or *experiment*", "*Missing* data and *errors*",
                   "*Measuring* well"])),
    ]
    for k, d in enumerate(chap, 1):
        c = modifier(k, formaliser(k, chapitre(k, d, l), l), l)
        sc += c
        sc.append(transition(k, l))
        n_sous = sum(1 for s in c if s["type"] == "titre" and "." in str(s.get("numero", "")))
        if k == 1:
            sc += lab1(l, f"1.{n_sous + 1}")
        if k == 4:
            sc += lab2(l, f"4.{n_sous + 1}")
    ex = b["exercice_de_synthese"]
    vo = ex[l].replace(" Mettez la vidéo en pause.", "").replace(" Pause the video.", "")
    vo = vo.replace("À vous. ", "À vous, et mettez la vidéo en pause pour répondre. ").replace(
        "Your turn. ", "Your turn, and pause the video to answer. ")
    sc.append(S("exercice", ("Une appli de course fictive : « Nos *500 000* utilisateurs courent *12 km* par semaine en moyenne ; courir avec notre appli *fait progresser*. »"
                             if fr else "A fictional running app: \"Our *500,000* users run *12 km* a week on average; running with our app *makes you improve*.\""),
                vo, pause=ex["pause_secondes"],
                questions=(["Qui manque dans cet échantillon ?", "Peut-on conclure que l'appli fait progresser ? Que faudrait-il faire ?",
                            "Le compteur compte 5 % de trop pour tout le monde : bruit ou biais ? 500 000 utilisateurs le corrigent-ils ?"]
                           if fr else ["Who is missing from this sample?", "Can we conclude the app makes people improve? What would we need to do?",
                                       "The counter adds 5% for everyone: noise or bias? Do 500,000 users fix it?"])))
    sc.append({"type": "correction", "voix_off": ex["correction_" + l],
               "etapes": (["Il manque ceux qui *ne courent pas* ou ont *abandonné* : *biais de sélection*",
                           "Non : c'est une *observation* ; il faudrait *tirer au sort* et un *groupe témoin*",
                           "Un *biais* : 500 000 utilisateurs réduisent le *bruit*, pas les 5 %"] if fr else
                          ["Missing: those who *don't run* or *gave up*: *selection bias*",
                           "No: it's an *observation*; you'd need to *draw lots* and a *control group*",
                           "*Bias*: 500,000 users reduce the *noise*, not the 5%"])})
    sc.append(S("etapes", "En résumé" if fr else "To sum up", b["resume"][l],
                etapes=(["Représentatif ou non : la *taille* ne corrige pas un *biais de sélection*",
                         "Observer : un *lien* ; expérimenter au hasard : un *effet*",
                         "Saut brutal, réponses manquantes, valeur étrange : *méthode, non-réponse, saisie*",
                         "Plus de données : moins de *bruit*, autant de *biais*"]
                        if fr else
                        ["Representative or not: *size* doesn't fix *selection bias*",
                         "Observing: a *link*; random experiment: an *effect*",
                         "Sudden jump, missing answers, odd value: *method, non-response, data entry*",
                         "More data: less *noise*, as much *bias*"])))
    sc.append(S("cloture", ("Prochain épisode : *pourcentages, graphiques et hasard*. Un sondage douteux ? *En commentaire*" if fr
                            else "Next episode: *percentages, charts and chance*. A dubious poll? *Tell us in the comments*"), b["cloture"][l]))
    sc.append(S("fin", "Éveiller par les chiffres." if fr else "Enlightening through numbers.",
                "ACTU-BASICS. Éveiller par les chiffres." if fr else "ACTU-BASICS. Enlightening through numbers."))
    return sc


sources = []
for d in chap:
    for s in d.get("sources", []):
        if s not in sources:
            sources.append(s)
fiche = {
    "id": "2026-12-ep-s1b-pourquoi-un-echantillon-peut-mentir",
    "type_fiche": "pedagogique",
    "famille": "apprendre_les_statistiques",
    "format": "youtube_lesson",
    "habillage_sonore": True,
    "theme": "EP-S1B · Pourquoi un échantillon peut mentir",
    "pedagogie": {
        "niveau": "decouverte",
        "objectifs": conc["objectifs"],
        "prerequis": {"fr": ["Épisode EP-S1A « D'où vient un chiffre ? », conseillé"],
                      "en": ["Episode EP-S1A \"Where does a number come from?\", recommended"]},
        "hypotheses": {"fr": "Chiffres historiques du sondage de 1936 et de Google Flu Trends (sources des chapitres validés). Assureur, ville, enquête, appli et mesures fictifs, annoncés comme tels.",
                       "en": "Historical figures from the 1936 poll and Google Flu Trends (sources of the validated chapters). The insurer, town, survey, app and readings are made up, and labelled as such."},
    },
    "validation": {"statut": "valide", "valide_par": "JG", "date": "2026-12-02"},   # conception validée et rendu demandé par JG le 02/12
    "sources": sources,
    "editions": {},
}
for l in ("fr", "en"):
    fiche["editions"][l] = {
        "titre": conc["titres"]["youtube_" + l],
        "legende": ("En 1936, un sondage reçoit 2,4 millions de réponses et annonce 54 % pour Landon. Roosevelt est réélu avec 61 %. Comment un échantillon aussi grand peut-il se tromper ? Biais de sélection, observer ou expérimenter, données manquantes et erreurs, bruit et biais : quatre chapitres, deux laboratoires, un résumé et un exercice de synthèse corrigé. Sources : D. Lusinchi, Social Science History, 2012 ; S. Lohr et J. M. Brick, Statistics, Politics and Policy, 2017 ; D. Lazer et coll., Science, 2014. Assureur, ville, enquête et appli fictifs. Quel sondage douteux avez-vous vu passer ? Dites-le en commentaire.\n"
                    if l == "fr" else
                    "In 1936, a poll gets 2.4 million answers and predicts 54% for Landon. Roosevelt is re-elected with 61%. How can such a big sample be wrong? Selection bias, observing or experimenting, missing data and errors, noise and bias: four chapters, two labs, a summary and a worked summary exercise. Sources: D. Lusinchi, Social Science History, 2012; S. Lohr and J. M. Brick, Statistics, Politics and Policy, 2017; D. Lazer et al., Science, 2014. The insurer, town, survey and app are made up. Seen a dubious poll lately? Tell us in the comments.\n"),
        "hashtags": ["statistiques", "sondage", "biais"] if l == "fr" else ["statistics", "polls", "bias"],
        "scenes": episode(l),
    }

entete = ("# Épisode long EP-S1B « Pourquoi un échantillon peut mentir » (YOUTUBE_LESSON).\n"
          "# Assemblé le 02/12/2026 à partir des quatre fiches de chapitre validées par JG (S1.05, S1.06, S1.07, S1.12)\n"
          "# et de la fiche de conception contenus/conception/EP-S1B.yaml (validée par JG le 02/12/2026, deux laboratoires gardés).\n"
          "# Généré par contenus/assemblage/assembler_ep_s1b.py : modifier ce script, pas ce fichier.\n"
          "# Statut : validé par JG le 02/12/2026 (rendu demandé dans quatre voix : Chatterbox et Kokoro, FR et EN).\n")
out = R / "contenus/fiches/2026-12-ep-s1b-pourquoi-un-echantillon-peut-mentir.yaml"
out.write_text(entete + yaml.safe_dump(fiche, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
print(out, sum(1 for _ in fiche["editions"]["fr"]["scenes"]), "scènes FR", sum(1 for _ in fiche["editions"]["en"]["scenes"]), "EN")
