"""Assemble la fiche de production de l'épisode long EP-Q3A « Les pièges de l'intuition (1) » : le bus (Q3.01,
fiche validée par JG le 03/11/2026), le paradoxe de l'amitié (Q3.02) et la régression vers la moyenne (Q3.03),
écrits ici d'après le document de chapitres validé par JG le 06/12/2026. Conception : contenus/conception/EP-Q3A.yaml.

Standard : ouverture en cartes mystère ; Actu-Basics Insurance, assureur fictif, comme fil rouge ; définition
formelle d'abord, puis explication simple ; animations ; résumé juste avant la clôture ; question au public et
appel à liker, partager, s'abonner, au tutoiement en français ; aucun sigle prononcé par la voix.
Les scènes « barre_cachee » n'ont pas de note : le rapport « × k » la recouvrirait.

    python contenus/assemblage/assembler_ep_q3a.py .
"""
import copy
import sys
from pathlib import Path

import yaml

R = Path(sys.argv[1])
BUS = yaml.safe_load(open(R / "contenus/fiches/2026-11-pilote-q3-01-paradoxe-du-bus.yaml", encoding="utf-8"))
FICTIF = {"fr": "Actu-Basics Insurance est un assureur fictif.", "en": "Actu-Basics Insurance is a fictional insurer."}
FELD = {"fr": "S. L. Feld, American Journal of Sociology, 1991.", "en": "S. L. Feld, American Journal of Sociology, 1991."}
GALTON = {"fr": "F. Galton, Journal of the Anthropological Institute, 1886.",
          "en": "F. Galton, Journal of the Anthropological Institute, 1886."}


def V(expression, attendu, libelle):
    return {"expression": expression, "attendu": attendu, "libelle": libelle}


def S(type_, texte, voix, **extra):
    s = {"type": type_, "texte": texte}
    s.update(extra)
    s["voix_off"] = voix
    return s


def barre(texte, voix, b1, b2, unite="", decimales=None, verifier=None):
    anim = {"modele": "barre_cachee", "unite": unite,
            "barres": [{"valeur": b1[0], "libelle": b1[1]}, {"valeur": b2[0], "libelle": b2[1]}]}
    if decimales is not None:
        anim["decimales"] = decimales
    s = {"type": "animation", "texte": texte, "animation": anim, "univers": "immersif", "voix_off": voix}
    if verifier:
        s["verifier"] = verifier
    return s


def _index(scenes, pred):
    return next(i for i, s in enumerate(scenes) if pred(s))


# ------------------------------------------------------------------ chapitre 1 : le bus (fiche validée)
def chapitre_bus(l):
    fr = l == "fr"
    sc = copy.deepcopy(BUS["editions"][l]["scenes"])
    out = []
    for i, s in enumerate(sc):
        t = s["type"]
        if t == "fin" or (t == "etapes" and i == len(sc) - 2):   # « À retenir » passe dans le résumé
            continue
        if t == "accroche":
            out.append({"type": "titre", "numero": "1",
                        "texte": "Pourquoi votre bus semble toujours en retard" if fr else "Why your bus always seems late",
                        "voix_off": s["voix_off"]})
            out.append(S("texte", ("*Paradoxe de l'inspection* : observé à un instant pris au hasard, un intervalle a d'autant plus de chances d'être vu qu'il est *long*"
                                   if fr else "*Inspection paradox*: seen at a random moment, a gap is more likely to be caught the *longer* it is"),
                         ("D'abord, la définition. Le paradoxe de l'inspection, qu'on appelle aussi biais de longueur : quand on observe à un instant pris au hasard, un intervalle a d'autant plus de chances d'être observé qu'il est long, proportionnellement à sa durée. Gardez cette phrase en tête : on va la voir à l'œuvre, minute par minute."
                          if fr else "First, the definition. The inspection paradox, also called length bias: when you look at a random moment, a gap is more likely to be the one you see the longer it is, in proportion to its length. Keep that sentence in mind: we're about to watch it at work, minute by minute.")))
            continue
        if t == "titre":
            s["numero"] = f"1.{s['numero']}"
        out.append(s)
        if t == "etapes" and ("Sur 20 minutes" in s["texte"] or "Out of 20 minutes" in s["texte"]):
            out.append(barre("Le long intervalle, *trois fois* plus de chances" if fr else "The long gap: *three times* the chance",
                             ("En image : vingt-cinq pour cent de chances pour le court intervalle. Et pour le long ? Soixante-quinze pour cent. Trois fois plus, simplement parce qu'il dure trois fois plus longtemps."
                              if fr else "As a picture: a twenty-five percent chance for the short gap. And the long one? Seventy-five percent. Three times more, simply because it lasts three times as long."),
                             (25, "Court intervalle, 5 min" if fr else "Short gap, 5 min"),
                             (75, "Long intervalle, 15 min" if fr else "Long gap, 15 min"), unite="%", decimales=0,
                             verifier=[V("75 / 25", 3, "Rapport des chances")]))
    return out


# ------------------------------------------------------------------ chapitre 2 : le paradoxe de l'amitié
def chapitre_amis(l):
    fr = l == "fr"
    return [
        S("titre", "Vos amis ont plus d'amis que vous" if fr else "Your friends have more friends than you",
          ("Deuxième piège. Vous avez peut-être l'impression que vos amis sont plus entourés que vous. Bonne nouvelle : c'est le cas de presque tout le monde, et ce n'est pas votre faute."
           if fr else "Second trap. You may feel your friends have more friends than you do. Good news: almost everyone is in the same boat, and it isn't your fault."),
          numero="2"),
        S("texte", ("*Paradoxe de l'amitié* : dans un réseau, le nombre moyen d'amis *des amis* est toujours *supérieur ou égal* au nombre moyen d'amis"
                    if fr else "*Friendship paradox*: in a network, the average number of friends *of friends* is always *greater than or equal to* the average number of friends"),
          ("La définition d'abord. Le paradoxe de l'amitié : dans un réseau, le nombre moyen d'amis des amis est toujours supérieur ou égal au nombre moyen d'amis. L'égalité n'a lieu que si tout le monde a exactement autant d'amis. Le sociologue Scott Feld l'a décrit en mille neuf cent quatre-vingt-onze. En clair : en moyenne, vos amis sont mieux entourés que vous."
           if fr else "Definition first. The friendship paradox: in a network, the average number of friends of friends is always greater than or equal to the average number of friends. They're equal only if everyone has exactly as many friends. The sociologist Scott Feld described it in nineteen ninety-one. In plain words: on average, your friends are better connected than you are."),
          note=FELD[l]),
        S("titre", "Un réseau de cinq personnes" if fr else "A network of five people",
          ("Vérifions sur un tout petit réseau." if fr else "Let's check it on a tiny network."), numero="2.1"),
        S("etapes", "Cinq personnes, *cinq amitiés*" if fr else "Five people, *five friendships*",
          ("Cinq personnes : A, B, C, D et E. A est ami avec les quatre autres. B et C sont aussi amis entre eux. C'est tout : cinq amitiés. Comptons les amis de chacun. A en a quatre. B et C en ont deux. D et E n'en ont qu'un : A. Au total, dix, pour cinq personnes : deux amis en moyenne."
           if fr else "Five people: A, B, C, D and E. A is friends with the other four. B and C are also friends with each other. That's it: five friendships. Let's count everyone's friends. A has four. B and C have two. D and E have just one: A. Ten in all, for five people: two friends on average."),
          etapes=(["*A* : ami avec B, C, D et E, soit *4 amis*", "*B* et *C* : amis de A et entre eux, *2 amis* chacun",
                   "*D* et *E* : seulement A, *1 ami* chacun", "Moyenne : 10 ÷ 5 = *2 amis*"]
                  if fr else
                  ["*A*: friends with B, C, D and E, so *4 friends*", "*B* and *C*: friends with A and each other, *2 friends* each",
                   "*D* and *E*: only A, *1 friend* each", "Average: 10 ÷ 5 = *2 friends*"]),
          disposition="cartes",
          verifier=[V("(4 + 2 + 2 + 1 + 1) / 5", 2, "Nombre moyen d'amis"),
                    V("(4 + 2 + 2 + 1 + 1) / 2", 5, "Nombre d'amitiés")]),
        S("etapes", "Qui a *moins d'amis* que ses amis ?" if fr else "Who has *fewer friends* than their friends?",
          ("Maintenant, comparons chacun à ses amis. B a deux amis, A et C, qui en ont en moyenne trois : B est moins entouré que ses amis. Pareil pour C. D a un ami, A, qui en a quatre. Pareil pour E. Seul A, qui a quatre amis, est mieux entouré que les siens. Quatre personnes sur cinq ont moins d'amis que leurs amis."
           if fr else "Now let's compare each person with their friends. B has two friends, A and C, who have three on average: B is less connected than their friends. Same for C. D has one friend, A, who has four. Same for E. Only A, with four friends, is better connected than their own friends. Four people out of five have fewer friends than their friends."),
          etapes=(["*B* et *C* : 2 amis ; leurs amis en ont *3* en moyenne", "*D* et *E* : 1 ami ; leur ami en a *4*",
                   "*A* : 4 amis ; les siens en ont *1,5* en moyenne", "*4 personnes sur 5* ont moins d'amis que leurs amis"]
                  if fr else
                  ["*B* and *C*: 2 friends; theirs have *3* on average", "*D* and *E*: 1 friend; theirs has *4*",
                   "*A*: 4 friends; theirs have *1.5* on average", "*4 people out of 5* have fewer friends than their friends"]),
          verifier=[V("(4 + 2) / 2", 3, "Moyenne des amis de B"), V("(2 + 2 + 1 + 1) / 4", 1.5, "Moyenne des amis de A")]),
        S("titre", "Pourquoi ?" if fr else "Why?",
          ("Pourquoi ce déséquilibre ?" if fr else "Why the imbalance?"), numero="2.2"),
        S("texte", ("*A* apparaît dans *4 listes* d'amis, *D* dans *une seule*" if fr
                    else "*A* shows up in *4 friend lists*, *D* in *just one*"),
          ("Regardez les listes d'amis de chacun. A, qui a quatre amis, apparaît dans quatre listes. D, qui n'en a qu'un, n'apparaît que dans une. Quand on regarde les amis des gens, les très entourés sont comptés plusieurs fois. Ils sont surreprésentés."
           if fr else "Look at everyone's friend lists. A, with four friends, appears in four lists. D, with just one, appears in only one. When you look at people's friends, the well-connected get counted several times. They're over-represented.")),
        S("formule", "Le nombre moyen d'amis *d'un ami*" if fr else "The average number of friends *of a friend*",
          ("Faisons le calcul. On prend chaque amitié dans les deux sens : dix places dans les listes. A occupe quatre places, avec quatre amis à chaque fois : seize. B et C, deux places de deux : quatre et quatre. D et E, une place d'un : un et un. Total : vingt-six, pour dix places. L'ami moyen a deux virgule six amis, contre deux en moyenne."
           if fr else "Let's work it out. Count each friendship both ways: ten places in the lists. A takes four places, with four friends each time: sixteen. B and C, two places of two: four and four. D and E, one place of one: one and one. Total: twenty-six, over ten places. The average friend has two point six friends, against two on average."),
          formule=([r'\frac{4\times 4+2\times 2+2\times 2+1\times 1+1\times 1}{10}', r'=\frac{26}{10}=2{,}6'] if fr
                   else [r'\frac{4\times 4+2\times 2+2\times 2+1\times 1+1\times 1}{10}', r'=\frac{26}{10}=2.6']),
          verifier=[V("(4 * 4 + 2 * 2 + 2 * 2 + 1 * 1 + 1 * 1) / 10", 2.6, "Nombre moyen d'amis d'un ami")]),
        barre("Une personne *contre* un ami" if fr else "A person *versus* a friend",
              ("Côte à côte : une personne prise au hasard a deux amis en moyenne. Un ami pris au hasard en a deux virgule six. Trente pour cent de plus, sans que personne ne mente."
               if fr else "Side by side: a person picked at random has two friends on average. A friend picked at random has two point six. Thirty percent more, without anyone lying."),
              (2, "Une personne au hasard" if fr else "A person at random"),
              (2.6, "Un ami au hasard" if fr else "A friend at random"), decimales=1,
              verifier=[V("2.6 / 2", 1.3, "Rapport")]),
        S("texte", ("Le même biais que le bus : on tombe plus souvent sur les *très entourés*, comme sur les *longs intervalles*"
                    if fr else "The same bias as the bus: you land on the *well-connected* more often, just like on *long gaps*"),
          ("Vous reconnaissez le piège ? C'est celui du bus. On tombe plus souvent dans les longs intervalles ; on tombe plus souvent sur les gens très entourés. Dans les deux cas, ce qu'on rencontre n'est pas un échantillon au hasard."
           if fr else "Recognise the trap? It's the bus one. You land in long gaps more often; you land on well-connected people more often. Either way, what you come across isn't a random sample.")),
        S("exercice", ("Une école a trois classes : *10*, *10* et *40* élèves. Quelle est la taille moyenne *d'une classe* ? Et la taille de classe vécue *par un élève*, en moyenne ?"
                       if fr else "A school has three classes: *10*, *10* and *40* pupils. What is the average size *of a class*? And the class size experienced *by a pupil*, on average?"),
          ("À vous, mettez la vidéo en pause. Une école a trois classes, de dix, dix et quarante élèves. Quelle est la taille moyenne d'une classe ? Et, si l'on demande à chaque élève la taille de sa classe, quelle est la moyenne des réponses ?"
           if fr else "Your turn, pause the video. A school has three classes, of ten, ten and forty pupils. What is the average class size? And if you ask every pupil how big their class is, what is the average answer?"),
          pause=10,
          verifier=[V("(10 + 10 + 40) / 3", 20, "Taille moyenne d'une classe")]),
        S("correction", "", ("Taille moyenne d'une classe : soixante élèves pour trois classes, vingt. Mais chaque élève répond la taille de sa propre classe. Les vingt élèves des petites classes répondent dix ; les quarante de la grande répondent quarante. Cela fait mille huit cents, divisé par soixante élèves : trente. L'école annonce vingt, les élèves vivent trente."
                             if fr else "Average class size: sixty pupils across three classes, twenty. But each pupil answers with the size of their own class. The twenty pupils in the small classes say ten; the forty in the big one say forty. That's one thousand eight hundred, divided by sixty pupils: thirty. The school says twenty, the pupils live thirty."),
          etapes=(["Moyenne des classes : 60 ÷ 3 = *20*", "Vécue par les élèves : (10 × 10 + 10 × 10 + 40 × 40) ÷ 60",
                   "= 1 800 ÷ 60 = *30*"]
                  if fr else
                  ["Average of the classes: 60 ÷ 3 = *20*", "As pupils live it: (10 × 10 + 10 × 10 + 40 × 40) ÷ 60",
                   "= 1,800 ÷ 60 = *30*"]),
          reponse="20 et 30" if fr else "20 and 30",
          verifier=[V("(10 * 10 + 10 * 10 + 40 * 40) / 60", 30, "Taille vécue par un élève"),
                    V("10 * 10 + 10 * 10 + 40 * 40", 1800, "Somme pondérée")]),
        barre("L'école annonce, les élèves *vivent*" if fr else "The school reports, the pupils *live*",
              ("En image : vingt élèves par classe pour l'école, trente pour l'élève moyen. Une fois et demie plus."
               if fr else "As a picture: twenty pupils per class for the school, thirty for the average pupil. One and a half times more."),
              (20, "Moyenne des classes" if fr else "Average of the classes"),
              (30, "Moyenne vécue par un élève" if fr else "Average a pupil lives"), decimales=0,
              verifier=[V("30 / 20", 1.5, "Rapport")]),
    ]


# ------------------------------------------------------------------ chapitre 3 : la régression vers la moyenne
def chapitre_regression(l):
    fr = l == "fr"
    return [
        S("titre", "La régression vers la moyenne" if fr else "Regression to the mean",
          ("Troisième piège. Pourquoi un sportif qui fait la couverture d'un magazine a-t-il si souvent une saison suivante moins bonne ? Certains parlent de malédiction de la couverture."
           if fr else "Third trap. Why does an athlete who makes a magazine cover so often have a worse season next? Some call it the cover curse."),
          numero="3"),
        S("texte", ("*Régression vers la moyenne* : si une mesure dépend en partie du *hasard*, les extrêmes d'une première mesure sont en moyenne *moins extrêmes* à la seconde"
                    if fr else "*Regression to the mean*: if a measurement partly depends on *chance*, those at the extremes the first time are on average *less extreme* the second"),
          ("La définition. La régression vers la moyenne : quand une mesure dépend en partie du hasard, les individus extrêmes à une première mesure sont, en moyenne, moins extrêmes à la seconde. Et cela, sans que rien n'ait changé chez eux."
           if fr else "The definition. Regression to the mean: when a measurement depends partly on chance, the individuals who are extreme on a first measurement are, on average, less extreme on the second. And that's with nothing having changed about them.")),
        S("etapes", "Un résultat = le *niveau* + la *chance*" if fr else "A result = *skill* + *luck*",
          ("Plus simplement : un résultat, c'est le niveau, plus la chance. Pour être tout en haut, il faut en général du niveau, et aussi de la chance. L'année suivante, le niveau est toujours là ; la chance, elle, ne se répète pas. Le sportif n'a pas été maudit : il est revenu vers sa moyenne."
           if fr else "Put simply: a result is skill, plus luck. To be right at the top, you usually need skill, and some luck too. The next year, the skill is still there; the luck doesn't repeat itself. The athlete wasn't cursed: they drifted back towards their average."),
          etapes=(["Tout en haut : du *niveau* et de la *chance*", "L'année suivante : le niveau *reste*",
                   "La chance *ne se répète pas* : retour vers la moyenne"]
                  if fr else
                  ["At the very top: *skill* and *luck*", "The next year: the skill *stays*",
                   "The luck *doesn't repeat*: back towards the average"])),
        S("titre", "Chez Actu-Basics Insurance" if fr else "At Actu-Basics Insurance",
          ("Voyons ce piège chez notre assureur fictif, Actu-Basics Insurance." if fr
           else "Let's watch this trap at our fictional insurer, Actu-Basics Insurance."), numero="3.1"),
        {"type": "animation", "texte": ("*1 000* conducteurs, *1 chance sur 10* chacun" if fr
                                        else "*1,000* drivers, *1 chance in 10* each"),
         "animation": {"modele": "foule", "n": 10}, "univers": "immersif",
         "note": ("Chiffres fictifs ; une silhouette = 100 conducteurs. " + FICTIF[l]) if fr
                 else ("Made-up figures; one figure = 100 drivers. " + FICTIF[l]),
         "voix_off": ("Actu-Basics Insurance assure mille conducteurs. Hypothèse, et chiffres fictifs : ils ont tous exactement le même risque, une chance sur dix d'avoir un sinistre dans l'année. Personne n'est meilleur ou pire conducteur que les autres."
                      if fr else "Actu-Basics Insurance covers a thousand drivers. Our assumption, with made-up figures: they all have exactly the same risk, a one-in-ten chance of a claim in the year. Nobody is a better or worse driver than anyone else."),
         "verifier": [V("1000 * 0.1", 100, "Sinistres attendus en année 1")]},
        S("etapes", "La *lettre d'avertissement*" if fr else "The *warning letter*",
          ("Année un : environ cent conducteurs ont un sinistre. L'assureur leur envoie une lettre d'avertissement. Année deux : parmi ces cent, environ dix ont un nouveau sinistre. Dix pour cent : exactement comme tout le monde."
           if fr else "Year one: about a hundred drivers have a claim. The insurer sends them a warning letter. Year two: of those hundred, about ten have another claim. Ten percent: exactly like everyone else."),
          etapes=(["Année 1 : environ *100* sinistres", "Ces 100 reçoivent une *lettre d'avertissement*",
                   "Année 2 : environ *10* d'entre eux ont un nouveau sinistre"]
                  if fr else
                  ["Year 1: about *100* claims", "Those 100 get a *warning letter*",
                   "Year 2: about *10* of them have another claim"]),
          verifier=[V("100 * 0.1", 10, "Avertis avec un nouveau sinistre en année 2")]),
        barre("« La lettre a fait chuter les sinistres ! »" if fr else "\"The letter slashed claims!\"",
              ("Et voici la conclusion trompeuse. Chez les conducteurs avertis, cent pour cent avaient un sinistre l'année un. L'année deux ? Dix pour cent. On est tenté de crier victoire : la lettre aurait divisé les sinistres par dix."
               if fr else "And here's the misleading conclusion. Among the warned drivers, one hundred percent had a claim in year one. Year two? Ten percent. It's tempting to declare victory: the letter supposedly cut claims tenfold."),
              (100, "Avertis, année 1" if fr else "Warned drivers, year 1"),
              (10, "Avertis, année 2" if fr else "Warned drivers, year 2"), unite="%", decimales=0,
              verifier=[V("10 / 100 * 100", 10, "Part des avertis avec un sinistre en année 2, en %")]),
        barre("Et ceux qui n'ont *rien reçu* ?" if fr else "And those who got *nothing*?",
              ("Mais regardons les neuf cents autres, qui n'ont reçu aucune lettre. L'année deux, environ quatre-vingt-dix d'entre eux ont un sinistre : dix pour cent aussi. Exactement pareil. La lettre n'a rien fait : tout le monde avait le même risque, et les cent avertis ont simplement eu une année malchanceuse."
               if fr else "But look at the other nine hundred, who got no letter. In year two, about ninety of them have a claim: ten percent too. Exactly the same. The letter did nothing: everyone had the same risk, and the hundred warned drivers simply had an unlucky year."),
              (10, "Avertis, année 2" if fr else "Warned, year 2"),
              (10, "Sans lettre, année 2" if fr else "No letter, year 2"), unite="%", decimales=0,
              verifier=[V("900 * 0.1", 90, "Sinistres des 900 autres en année 2"),
                        V("90 / 900 * 100", 10, "Part des 900 autres, en %")]),
        S("texte", ("Le remède : *tirer au sort* qui reçoit la lettre, et comparer à un *groupe témoin*" if fr
                    else "The fix: *draw lots* for who gets the letter, and compare with a *control group*"),
          ("Le remède, on l'a vu dans l'épisode sur les échantillons : tirer au sort, parmi les conducteurs qui ont eu un sinistre, ceux qui reçoivent la lettre, et comparer à ceux qui ne la reçoivent pas, le groupe témoin. Les deux groupes reviennent vers la moyenne de la même façon. Seule la différence entre eux mesure l'effet de la lettre."
           if fr else "We saw the fix in the episode on samples: among the drivers who had a claim, draw lots for who gets the letter, and compare with those who don't, the control group. Both groups drift back towards the average in the same way. Only the gap between them measures the letter's effect."),
          note=FICTIF[l]),
        S("titre", "D'où vient le nom ?" if fr else "Where does the name come from?",
          ("Un mot sur l'origine du nom." if fr else "A word on where the name comes from."), numero="3.2"),
        S("texte", ("Galton, 1886 : les enfants de parents *très grands* sont grands, mais en moyenne *moins* que leurs parents"
                    if fr else "Galton, 1886: children of *very tall* parents are tall, but on average *less* so than their parents"),
          ("En mille huit cent quatre-vingt-six, le savant anglais Francis Galton compare la taille des parents et celle de leurs enfants. Les enfants de parents très grands sont grands, mais en moyenne moins que leurs parents. Ceux de parents très petits sont petits, mais moins que leurs parents. Galton parle de régression : le nom est resté. Et non, l'humanité ne devient pas toute de taille moyenne : à chaque génération, le hasard recrée des extrêmes."
           if fr else "In eighteen eighty-six, the English scientist Francis Galton compared the heights of parents and their children. Children of very tall parents were tall, but on average less so than their parents. Children of very short parents were short, but less so than their parents. Galton called it regression: the name stuck. And no, humanity isn't all turning average height: in every generation, chance creates new extremes."),
          note=GALTON[l]),
        S("exercice", ("Une ville installe des radars là où il y a eu *le plus d'accidents* l'an dernier. L'année suivante, les accidents y *baissent*. Le radar est-il *forcément* la cause ?"
                       if fr else "A town puts speed cameras where there were *the most accidents* last year. The next year, accidents there *fall*. Is the camera *necessarily* the cause?"),
          ("À vous, mettez la vidéo en pause. Une ville installe des radars aux endroits où il y a eu le plus d'accidents l'an dernier. L'année suivante, les accidents y baissent. Le radar est-il forcément la cause de la baisse ?"
           if fr else "Your turn, pause the video. A town installs speed cameras at the spots that had the most accidents last year. The next year, accidents there fall. Is the camera necessarily the cause of the fall?"),
          pause=10),
        S("correction", "", ("Non. Ces endroits ont été choisis parce qu'ils étaient tout en haut : ils avaient sans doute en partie connu une année malchanceuse. On s'attend donc à une baisse, même sans radar. Pour mesurer l'effet du radar, il faut comparer à des endroits semblables, choisis de la même façon, mais sans radar."
                             if fr else "No. These spots were picked because they were at the very top: they had probably partly had an unlucky year. So you'd expect a fall even without a camera. To measure the camera's effect, you need to compare with similar spots, picked the same way, but with no camera."),
          etapes=(["Choisis car *tout en haut* : en partie une année *malchanceuse*", "Une baisse est attendue *même sans radar*",
                   "Pour mesurer l'effet : comparer à des endroits *semblables sans radar*"]
                  if fr else
                  ["Picked for being *at the top*: partly an *unlucky* year", "A fall is expected *even without a camera*",
                   "To measure the effect: compare with *similar spots without one*"]),
          reponse="Non, pas forcément" if fr else "No, not necessarily"),
    ]


TRANSITIONS = {
    1: {"fr": ("Le même biais se cache… dans vos *amitiés*", "Et ce biais ne touche pas que les bus. Il se cache aussi dans vos amitiés."),
        "en": ("The same bias hides… in your *friendships*", "And this bias isn't just about buses. It also hides in your friendships.")},
    2: {"fr": ("Dernier piège : quand le *hasard* se fait passer pour un *effet*", "Dernier piège du jour, le plus coûteux : quand le hasard se fait passer pour un effet."),
        "en": ("Last trap: when *chance* passes itself off as an *effect*", "Last trap for today, and the costliest: when chance passes itself off as an effect.")},
}


def episode(l):
    fr = l == "fr"
    sc = [
        S("accroche", "Votre *intuition* vous trompe" if fr else "Your *intuition* is fooling you",
          "Votre intuition vous trompe." if fr else "Your intuition is fooling you."),
        {"type": "animation", "texte": "Trois chiffres qui *défient le bon sens*" if fr else "Three numbers that *defy common sense*",
         "animation": {"modele": "mystere", "cartes": [
             {"valeur": "10 min", "libelle": "Entre deux bus" if fr else "Between two buses"},
             {"valeur": "6 min 15" if fr else "6¼ min", "libelle": "D'attente moyenne" if fr else "Average wait"},
             {"valeur": "4 sur 5" if fr else "4 in 5", "libelle": "Moins d'amis que leurs amis" if fr else "Fewer friends than their friends"}]},
         "voix_off": ("Un bus toutes les dix minutes, et pourtant six minutes et quart d'attente en moyenne. Quatre personnes sur cinq qui ont moins d'amis que leurs amis. Et pas qu'un peu : votre bon sens se trompe. Trois pièges aujourd'hui, trois autres dans l'épisode suivant, et à chaque fois, comment les déjouer."
                      if fr else "A bus every ten minutes, and yet a six-and-a-quarter-minute average wait. Four people out of five with fewer friends than their friends. And not just slightly: your common sense gets it wrong. Three traps today, three more in the next episode, and each time, how to beat them."),
         "verifier": [V("0.25 * 2.5 + 0.75 * 7.5", 6.25, "Attente moyenne, en min")]},
        S("accueil", "Bonjour, et *bienvenue* !" if fr else "Hi, and *welcome*!",
          ("Bonjour, et merci d'être là. Dans cet épisode, on met votre intuition à l'épreuve sur trois situations du quotidien. À chaque fois, le bon sens donne une réponse, et les chiffres en donnent une autre."
           if fr else "Hi, and thanks for being here. In this episode, we put your intuition to the test on three everyday situations. Each time, common sense gives one answer, and the numbers give another.")),
        S("etapes", "Au programme" if fr else "Coming up",
          ("Trois étapes : le bus qui semble toujours en retard ; vos amis, qui ont plus d'amis que vous ; et la régression vers la moyenne. Avec un exercice corrigé par chapitre, un résumé et un exercice de synthèse."
           if fr else "Three steps: the bus that always seems late; your friends, who have more friends than you; and regression to the mean. With a worked exercise in each chapter, a summary and a final exercise."),
          disposition="cartes",
          etapes=(["Le *bus* toujours en retard", "Vos *amis* ont plus d'amis", "La *régression* vers la moyenne"] if fr else
                  ["The *bus* that's always late", "Your *friends* have more friends", "*Regression* to the mean"])),
    ]
    for k, chap in enumerate((chapitre_bus, chapitre_amis, chapitre_regression), 1):
        sc += chap(l)
        if k in TRANSITIONS:
            ecran, voix = TRANSITIONS[k][l]
            sc.append(S("texte", ecran, voix))
    sc.append(S("exercice", ("Quel *piège* se cache derrière chacun de ces titres fictifs ?" if fr
                             else "Which *trap* is hiding behind each of these made-up headlines?"),
                ("À vous, et mettez la vidéo en pause pour répondre. Trois titres fictifs. Un : « Les membres d'un club de sport y vont quatre fois par semaine, d'après une enquête faite à l'accueil. » Deux : « Les élèves les plus faibles au contrôle de septembre ont tous progressé en octobre, grâce à notre soutien scolaire. » Trois : « Sur les réseaux sociaux, vos abonnés ont en moyenne bien plus d'abonnés que vous : vous êtes moins populaire que les autres. » Quel piège se cache derrière chacun ?"
                 if fr else "Your turn, and pause the video to answer. Three made-up headlines. One: 'Gym members go four times a week, according to a survey at the front desk.' Two: 'The weakest pupils in the September test all improved in October, thanks to our tutoring.' Three: 'On social media, your followers have far more followers than you: you're less popular than everyone else.' Which trap is behind each one?"),
                pause=15,
                questions=(["« Les membres vont au club *4 fois par semaine* (enquête à l'accueil). »",
                            "« Les plus faibles en septembre ont *tous progressé* grâce à notre soutien. »",
                            "« Vos abonnés ont *plus d'abonnés* que vous : vous êtes *moins populaire*. »"]
                           if fr else
                           ["\"Members go to the gym *4 times a week* (front-desk survey).\"",
                            "\"The weakest in September *all improved* thanks to our tutoring.\"",
                            "\"Your followers have *more followers* than you: you're *less popular*.\""])))
    sc.append({"type": "correction",
               "voix_off": ("Un : le paradoxe de l'inspection. À l'accueil, on croise surtout ceux qui viennent souvent ; les membres qui ne viennent presque jamais ne sont pas là pour répondre. Deux : la régression vers la moyenne. Les plus faibles en septembre avaient en partie eu un mauvais jour ; ils auraient progressé en moyenne même sans soutien. Il faudrait un groupe témoin. Trois : le paradoxe de l'amitié. Les comptes très suivis apparaissent dans beaucoup de listes : presque tout le monde a des abonnés plus suivis que lui. Ce n'est pas un défaut de popularité, c'est une façon de compter."
                            if fr else "One: the inspection paradox. At the front desk, you mostly meet the people who come often; members who hardly ever come aren't there to answer. Two: regression to the mean. The weakest in September had partly had a bad day; on average, they'd have improved even without tutoring. You'd need a control group. Three: the friendship paradox. Accounts with many followers show up in lots of lists: nearly everyone has followers who are more followed than they are. It isn't a lack of popularity, it's a way of counting."),
               "etapes": (["1. *Paradoxe de l'inspection* : à l'accueil, surtout les *habitués*",
                           "2. *Régression vers la moyenne* : il faut un *groupe témoin*",
                           "3. *Paradoxe de l'amitié* : une façon de *compter*, pas un défaut"]
                          if fr else
                          ["1. *Inspection paradox*: at the desk, mostly the *regulars*",
                           "2. *Regression to the mean*: you need a *control group*",
                           "3. *Friendship paradox*: a way of *counting*, not a flaw"])})
    sc.append(S("etapes", "En résumé" if fr else "To sum up",
                ("Pour résumer cette vidéo. Un : en arrivant au hasard, on tombe plus souvent dans les longs intervalles ; à intervalle moyen égal, des bus irréguliers font attendre plus longtemps. Deux : les gens très entourés apparaissent dans beaucoup de listes d'amis ; vos amis ont donc, en moyenne, plus d'amis que vous. Trois : quand le hasard joue, les extrêmes reviennent vers la moyenne ; avant de croire à un effet, il faut un groupe témoin."
                 if fr else "To sum up this video. One: turning up at random, you land in long gaps more often; for the same average gap, irregular buses make you wait longer. Two: well-connected people show up in many friend lists, so on average your friends have more friends than you. Three: when chance plays a part, extremes drift back towards the average; before believing in an effect, you need a control group."),
                etapes=(["On tombe plus souvent dans les *longs* intervalles", "Les *très entourés* sont comptés plusieurs fois",
                         "Les extrêmes *reviennent vers la moyenne* : un *groupe témoin* d'abord"]
                        if fr else
                        ["You land in *long* gaps more often", "The *well-connected* get counted several times",
                         "Extremes *drift back to the average*: a *control group* first"])))
    sc.append(S("cloture", ("Prochain épisode : *coïncidences, main chaude et routes*. Quel piège t'a eu ? *En commentaire*" if fr
                            else "Next episode: *coincidences, the hot hand and roads*. Which trap got you? *Tell us in the comments*"),
                ("Voilà : tu sais maintenant repérer trois pièges de l'intuition. Dans le prochain épisode, trois autres : les coïncidences, la main chaude et les routes qu'on élargit sans réduire les bouchons. Et toi, quel piège t'a déjà eu ? Dis-le en commentaire. Si cette vidéo t'a été utile, clique sur j'aime, partage-la et abonne-toi. Merci d'avoir regardé, et à très vite !"
                 if fr else "There you go: you can now spot three traps of intuition. In the next episode, three more: coincidences, the hot hand, and roads that get wider without easing traffic jams. And you, which trap has caught you out? Tell us in the comments. If this video was useful, hit like, share it and subscribe. Thanks for watching, see you very soon!")))
    sc.append(S("fin", "Éveiller par les chiffres." if fr else "Enlightening through numbers.",
                "ACTU-BASICS. Éveiller par les chiffres." if fr else "ACTU-BASICS. Enlightening through numbers."))
    return sc


fiche = {
    "id": "2026-12-ep-q3a-les-pieges-de-l-intuition-1",
    "type_fiche": "pedagogique",
    "famille": "comprendre_les_probabilites",
    "format": "youtube_lesson",
    "habillage_sonore": True,
    "theme": "EP-Q3A · Les pièges de l'intuition (1)",
    "pedagogie": {
        "niveau": "decouverte",
        "objectifs": yaml.safe_load(open(R / "contenus/conception/EP-Q3A.yaml", encoding="utf-8"))["objectifs"],
        "prerequis": {"fr": ["La moyenne", "Lire une fraction et un pourcentage"],
                      "en": ["The mean", "Reading a fraction and a percentage"]},
        "hypotheses": {"fr": "Bus : on arrive à un instant pris au hasard. Réseau, école, conducteurs et assureur fictifs, annoncés comme tels. Faits historiques : Feld (1991) et Galton (1886).",
                       "en": "Bus: you turn up at a random moment. The network, school, drivers and insurer are made up, and labelled as such. Historical facts: Feld (1991) and Galton (1886)."},
    },
    "validation": {"statut": "valide", "valide_par": "JG", "date": "2026-12-06"},   # chapitres validés par JG le 06/12
    "sources": [
        {"nom": {"fr": "S. L. Feld, Why Your Friends Have More Friends Than You Do, American Journal of Sociology 96 (6), 1991",
                 "en": "S. L. Feld, Why Your Friends Have More Friends Than You Do, American Journal of Sociology 96 (6), 1991"},
         "url": "https://www.jstor.org/stable/2781907", "date_consultation": "2026-12-06"},
        {"nom": {"fr": "F. Galton, Regression towards mediocrity in hereditary stature, Journal of the Anthropological Institute 15, 1886",
                 "en": "F. Galton, Regression towards mediocrity in hereditary stature, Journal of the Anthropological Institute 15, 1886"},
         "url": "https://www.jstor.org/stable/2841583", "date_consultation": "2026-12-06"},
    ],
    "editions": {},
}
conc = yaml.safe_load(open(R / "contenus/conception/EP-Q3A.yaml", encoding="utf-8"))
for l in ("fr", "en"):
    fiche["editions"][l] = {
        "titre": conc["titres"]["youtube_" + l],
        "legende": ("Un bus toutes les 10 minutes, et pourtant 6 min 15 d'attente moyenne. Quatre personnes sur cinq qui ont moins d'amis que leurs amis. Une lettre d'avertissement qui semble diviser les sinistres par dix sans rien faire. Trois pièges de l'intuition : le paradoxe de l'inspection, le paradoxe de l'amitié et la régression vers la moyenne, avec leur définition, des animations, un exercice corrigé par chapitre, un résumé et un exercice de synthèse. Sources : S. L. Feld, American Journal of Sociology, 1991 ; F. Galton, Journal of the Anthropological Institute, 1886. Réseau, école, conducteurs et assureur fictifs. Quel piège vous a déjà eu ? Dites-le en commentaire.\n"
                    if l == "fr" else
                    "A bus every 10 minutes, and yet a 6¼-minute average wait. Four people out of five with fewer friends than their friends. A warning letter that seems to cut claims tenfold while doing nothing. Three traps of intuition: the inspection paradox, the friendship paradox and regression to the mean, each with its definition, animations, a worked exercise per chapter, a summary and a final exercise. Sources: S. L. Feld, American Journal of Sociology, 1991; F. Galton, Journal of the Anthropological Institute, 1886. The network, school, drivers and insurer are made up. Which trap has caught you out? Tell us in the comments.\n"),
        "hashtags": ["probabilites", "statistiques", "paradoxe"] if l == "fr" else ["probability", "statistics", "paradox"],
        "scenes": episode(l),
    }

entete = ("# Épisode long EP-Q3A « Les pièges de l'intuition (1) » (YOUTUBE_LESSON) : le bus, les amis, la régression.\n"
          "# Assemblé le 06/12/2026 : chapitre 1 repris de la fiche Q3.01 validée par JG (03/11/2026) ; chapitres 2 et 3\n"
          "# écrits d'après le document de chapitres validé par JG le 06/12/2026. Conception : contenus/conception/EP-Q3A.yaml.\n"
          "# Généré par contenus/assemblage/assembler_ep_q3a.py : modifier ce script, pas ce fichier.\n")
out = R / "contenus/fiches/2026-12-ep-q3a-les-pieges-de-l-intuition-1.yaml"
out.write_text(entete + yaml.safe_dump(fiche, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
print(out, len(fiche["editions"]["fr"]["scenes"]), "scènes FR", len(fiche["editions"]["en"]["scenes"]), "EN")
