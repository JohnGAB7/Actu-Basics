# Carrousel Actu-Basics FR et EN de rattrapage (02/01/2027, 19 h) : Parcours probabilités 1, « Univers, événements et
# définition d'une probabilité » (Shorts sortis le 29-30/12). Source : labs/contenus/probabilites/proba-01/s01.yaml.
# Notions : aucune (première leçon). Définition formelle d'abord (JG, 29/11). Entreprise fictive (DEC-037).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("PARCOURS PROBABILITÉS · LEÇON 1", "PROBABILITY PATH · LESSON 1")
EXO = 9
JOHN = f"file://{PERSOS}/john-prof-montre.png"
LOGO = f"file://{MARQUE}/{'logo-dark.png' if FR else 'logo-dark-en.png'}"
SEP = r"\,;\," if FR else ","
ENT = T("Actu-Basics Assurance", "Actu-Basics Insurance")
EUR = T(r"\text{ €}", r"\text{ €}")


def n(x):
    """Nombre pour KaTeX : 2 000 en français, 2,000 en anglais ; décimales à virgule ou à point."""
    return x.replace(" ", r"\,").replace(".", "{,}") if FR else x.replace(" ", "{,}")


def cl(a, b):
    return rf"[{a}{SEP}{b}["


def piege(faux, vrai, pourquoi):
    return rf"""<div class="card" style="padding:24px 32px">
<div class="wrong" style="font-size:34px"><span class="mark">✕</span><span class="t">{faux}</span></div>
<div class="right" style="font-size:34px;margin-top:10px"><span class="mark">✓</span><span>{vrai}</span></div>
<div class="note" style="margin-left:76px">{pourquoi}</div></div>"""


def q(n, txt):
    return rf"""<div class="card" style="padding:22px 30px;display:flex;align-items:flex-start"><span class="num">{n}</span><span style="font-size:31px;font-weight:600;line-height:1.4">{txt}</span></div>"""


def r(n, txt, pourquoi):
    return rf"""<div style="display:flex;align-items:flex-start;gap:4px"><span class="num" style="margin-top:4px">{n}</span>
<div><div style="font-size:33px;font-weight:700">{txt}</div><div class="note" style="margin-top:2px">{pourquoi}</div></div></div>"""



PI, FA = T("P", "H"), T("F", "T")


def grille():
    """Les 36 couples de deux dés ; somme 7 en couleur."""
    lignes = []
    for i in range(1, 7):
        cases = "".join(
            f'<td style="padding:6px 4px;{"background:#F2B134;color:#0B1526;font-weight:800" if i + j == 7 else ""}">{i}{T(" ; ", ",")}{j}</td>'
            for j in range(1, 7))
        lignes.append(f"<tr>{cases}</tr>")
    return '<table class="xl" style="width:100%;font-size:26px;text-align:center">' + "".join(lignes) + "</table>"


S = {}

S[1] = ("dark", rf"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">{T("Le premier piège des probabilités", "The first probability trap")}</div>
<h1 style="font-size:70px;max-width:720px">{T("Deux pièces : « un pile, un face », <span class='hl'>1 chance sur 3</span> ?", "Two coins: “one head, one tail”, <span class='hl'>a 1 in 3 chance</span>?")}</h1>
<div style="display:flex;gap:20px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Intuition", "Gut feeling")}</div><div style="font-size:44px;font-weight:700;margin-top:6px">1/3</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Bonne réponse", "Right answer")}</div><div style="font-size:44px;font-weight:700;margin-top:6px" class="hl">1/2</div></div>
</div>
<p class="lead" style="margin-top:34px">{T("Avant de calculer, on écrit exactement ce qui peut arriver.", "Before computing, write down exactly what can happen.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définitions", "Definitions")}</div>
<h2 style="font-size:56px">{T("Univers et événements", "Sample space and events")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:24px">
<div class="card" style="font-size:29px;line-height:1.5">{T("Une <b>expérience aléatoire</b> : on connaît tous les résultats possibles, pas celui qui sortira. Chaque résultat est une <b>issue</b>.", "A <b>random experiment</b>: we know every possible outcome, not which one will occur. Each result is an <b>outcome</b>.")}</div>
<div class="card" style="font-size:29px;line-height:1.5">{T("L'<b>univers</b> \\(\\Omega\\) est l'ensemble de toutes les issues. Un <b>événement</b> \\(A\\) est une partie de \\(\\Omega\\).", "The <b>sample space</b> \\(\\Omega\\) is the set of all outcomes. An <b>event</b> \\(A\\) is a subset of \\(\\Omega\\).")}</div>
<div class="card" style="font-size:29px;line-height:1.5">{T("Le <b>contraire</b> \\(\\bar{A}\\) contient les issues qui ne sont pas dans \\(A\\).", "The <b>complement</b> \\(\\bar{A}\\) holds the outcomes not in \\(A\\).")}</div>
</div>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("Définition · probabilité", "Definition · probability")}</div>
<h2 style="font-size:54px">{T("Deux règles, et c'est tout", "Two rules, that's all")}</h2>
<div class="card" style="margin-top:22px;text-align:center;font-size:36px">\(p_i \ge 0 \qquad p_1 + p_2 + \dots + p_n = 1\)
<div class="note">{T("P(A) = somme des \\(p_i\\) des issues de A", "P(A) = sum of the \\(p_i\\) of the outcomes in A")}</div></div>
<div class="card" style="margin-top:16px;text-align:center;font-size:34px"><div class="lab">{T("Si les n issues sont équiprobables", "If the n outcomes are equally likely")}</div>\(P(A) = \dfrac{{\text{{card}}(A)}}{{\text{{card}}(\Omega)}}\)</div>
<div class="card" style="margin-top:16px;text-align:center;font-size:34px"><div class="lab">{T("Règle du contraire", "Complement rule")}</div>\(P(\bar{{A}}) = 1 - P(A)\)
<div class="note">{T("car A et Ā ne se chevauchent pas et forment Ω, de probabilité 1", "because A and Ā do not overlap and make up Ω, whose probability is 1")}</div></div>
""")

S[4] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 1 · deux pièces", "Worked example 1 · two coins")}</div>
<h2 style="font-size:54px">{T("Écrire l'univers d'abord", "Write the sample space first")}</h2>
<div class="card" style="margin-top:24px;text-align:center;font-size:40px">\(\Omega = \{{ {PI}{PI},\ {PI}{FA},\ {FA}{PI},\ {FA}{FA} \}}\)
<div class="note">{T("4 issues équiprobables : PF et FP sont différentes", "4 equally likely outcomes: HT and TH are different")}</div></div>
<div class="card" style="margin-top:18px;text-align:center;font-size:36px">{T("Un de chaque", "One of each")} \(= \{{ {PI}{FA},\ {FA}{PI} \}}\)<br>\(P = \dfrac{{2}}{{4}} = \dfrac{{1}}{{2}}\)</div>
<div class="card" style="margin-top:16px;font-size:29px">{T("Les 3 « cas » (deux piles, deux faces, un de chaque) ne se valent pas.", "The 3 “cases” (two heads, two tails, one of each) are not equally likely.")}</div>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 2 · un dé truqué", "Worked example 2 · a loaded die")}</div>
<h2 style="font-size:50px">{T("P(6) = 0,4 ; les cinq autres faces : p chacune", "P(6) = 0.4; the five other faces: p each")}</h2>
<div class="card" style="margin-top:24px;text-align:center;font-size:36px;line-height:1.8">\(5 \times p + {d("0.4")} = 1\)<br>\(5 \times p = {d("0.6")} \;\Rightarrow\; p = {d("0.12")}\)</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:34px">{T("Pair", "Even")} \(= \{{2, 4, 6\}}\){T(" :", ":")} \({d("0.12")} + {d("0.12")} + {d("0.4")} = {d("0.64")}\)</div>
<div class="card" style="margin-top:16px;font-size:29px">{T("Dé truqué : pas équiprobable, on additionne les probabilités au lieu de compter.", "Loaded die: not equally likely, so add probabilities instead of counting.")}</div>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 3 · somme de deux dés", "Worked example 3 · sum of two dice")}</div>
<h2 style="font-size:54px">{T("Somme égale à 7 ?", "Sum equal to 7?")}</h2>
<div style="margin-top:18px">{grille()}</div>
<div class="card" style="margin-top:16px;text-align:center;font-size:34px">{T("36 couples équiprobables, 6 favorables", "36 equally likely pairs, 6 favourable")}{T(" :", ":")} \(\dfrac{{6}}{{36}} = \dfrac{{1}}{{6}}\)</div>
""")

S[7] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 4 · par le contraire", "Worked example 4 · using the complement")}</div>
<h2 style="font-size:54px">{T("Somme au moins égale à 3 ?", "Sum at least 3?")}</h2>
<div class="card" style="margin-top:24px;font-size:31px;line-height:1.5">{T("Compter 35 couples ? Trop long. Le contraire : somme égale à 2, un seul couple (1 ; 1).", "Count 35 pairs? Too slow. The complement: sum equal to 2, a single pair (1,1).")}</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:38px">\(P(\text{{S}} \ge 3) = 1 - \dfrac{{1}}{{36}} = \dfrac{{35}}{{36}}\)</div>
<div class="card" style="margin-top:16px;font-size:29px">{T("Réflexe : « au moins un » → le contraire est « aucun ».", "Reflex: “at least one” → the complement is “none”.")}</div>
""")

S[8] = ("light", rf"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege(T("3 cas, donc 1/3 chacun", "3 cases, so 1/3 each"), T("Vérifier que les cas se valent", "Check the cases are equally likely"), T("Deux pièces : 4 issues, pas 3.", "Two coins: 4 outcomes, not 3."))}
{piege(T("11 sommes : P(7) = 1/11", "11 sums: P(7) = 1/11"), T("36 couples : P(7) = 6/36", "36 pairs: P(7) = 6/36"), T("Les sommes de deux dés ne sont pas équiprobables.", "The sums of two dice are not equally likely."))}
{piege(T("Une loi dont la somme vaut 0,9", "A distribution summing to 0.9"), T("La somme doit valoir 1", "It must sum to 1"), T("C'est le premier contrôle, à chaque fois.", "That is the first check, every time."))}
</div>
""")

S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Trois questions, type examen.", "Three exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
{q(1, T("Dé équilibré : probabilité d'obtenir au moins 5 ?", "Fair die: probability of at least 5?"))}
{q(2, T(ENT + " (fictive) : 0, 1, 2 ou 3 sinistres avec 0,7 ; 0,2 ; q ; 0,02. Que vaut q ?", ENT + " (fictitious): 0, 1, 2 or 3 claims with 0.7; 0.2; q; 0.02. What is q?"))}
{q(3, T("Deux dés : probabilité que la somme vaille 8 ?", "Two dice: probability the sum is 8?"))}
</div>
<p class="lead" style="margin-top:24px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")

S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:14px">
{r(1, "1/3", T("{5, 6} : 2 issues sur 6, et 2/6 = 1/3.", "{5, 6}: 2 outcomes out of 6, and 2/6 = 1/3."))}
{r(2, d("0.08").replace("{,}", ","), rf"\(1 - {d('0.7')} - {d('0.2')} - {d('0.02')} = {d('0.08')}\)")}
{r(3, "5/36", T("(2 ; 6) (3 ; 5) (4 ; 4) (5 ; 3) (6 ; 2) : 5 couples sur 36.", "(2,6) (3,5) (4,4) (5,3) (6,2): 5 pairs out of 36."))}
</div>
<div class="card" style="margin-top:24px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:26px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:31px;line-height:1.45;margin-top:10px;font-weight:700">{T("Écrire l'univers, vérifier que la somme vaut 1.<br>« Au moins un » : passer par le contraire.", "Write the sample space, check it sums to 1.<br>“At least one”: use the complement.")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçon complète et exercices :", "Full lesson and exercises:")}</b><br>{T("Parcours probabilités 1 · lien en bio", "Probability path 1 · link in bio")}</div>
</div>
""")

S[11] = ("dark", rf"""
<div style="text-align:center">
  <img class="logo" src="{LOGO}" style="width:220px;height:220px">
  <div class="kicker" style="margin-top:30px">{T("Ne rate pas la suivante", "Don't miss the next one")}</div>
  <h1 style="font-size:88px">{T("Abonne-<span class='hl'>toi</span>", "Follow &amp; <span class='hl'>subscribe</span>")}</h1>
  <p class="lead" style="font-size:40px;margin-top:30px">{T("Une nouvelle leçon chaque jour :<br>statistiques, probabilités, actuariat.", "A new lesson every day:<br>statistics, probability, actuarial science.")}</p>
  <div class="card" style="margin-top:34px;padding:26px;font-size:34px;line-height:1.55">{T("👍 J'aime · 💬 Commente tes réponses<br>🔔 <b class='hl'>Abonne-toi</b> pour la prochaine leçon", "👍 Like · 💬 Comment your answers<br>🔔 <b class='hl'>Subscribe</b> for the next lesson")}</div>
  <p class="lead" style="margin-top:26px;font-size:30px">Actu-Basics · {T("Éveiller par les chiffres.", "Enlightening through numbers.")}</p>
</div>
""")

# Voix : chaque morceau commence par une majuscule, fait au moins quatre mots et finit par . ! ? (DEC-044).
V = {
1: T(["On lance deux pièces. Obtenir un pile et un face, est-ce une chance sur trois ?",
      "Non, c'est une chance sur deux.",
      "Avant de calculer, on écrit exactement ce qui peut arriver."],
     ["We toss two coins. Is getting one head and one tail a one in three chance?",
      "No, it is a one in two chance.",
      "Before computing, write down exactly what can happen."]),
2: T(["Définitions. Une expérience aléatoire est une expérience dont on connaît tous les résultats possibles, sans savoir lequel sortira.",
      "Chaque résultat possible est une issue. L'univers, noté oméga, est l'ensemble de toutes les issues.",
      "Un événement est une partie de l'univers. Il est réalisé si l'issue obtenue lui appartient.",
      "Le contraire de A, noté A barre, contient les issues qui ne sont pas dans A."],
     ["Definitions. A random experiment is one where we know every possible result, without knowing which one will occur.",
      "Each possible result is an outcome. The sample space, written omega, is the set of all outcomes.",
      "An event is a subset of the sample space. It occurs if the outcome belongs to it.",
      "The complement of A, written A bar, holds the outcomes that are not in A."]),
3: T(["Définition. Une loi de probabilité donne à chaque issue un nombre positif ou nul, et la somme de ces nombres vaut un.",
      "La probabilité d'un événement est la somme des probabilités de ses issues.",
      "Si les n issues sont équiprobables, la probabilité de A est le nombre d'issues de A, divisé par le nombre d'issues de l'univers.",
      "Règle du contraire. La probabilité de A barre vaut un moins la probabilité de A.",
      "En effet, A et A barre ne se chevauchent pas, et ensemble ils forment l'univers, de probabilité un."],
     ["Definition. A probability distribution gives each outcome a number that is zero or more, and these numbers add up to one.",
      "The probability of an event is the sum of the probabilities of its outcomes.",
      "If the n outcomes are equally likely, the probability of A is the number of outcomes in A, divided by the number of outcomes in the sample space.",
      "Complement rule. The probability of A bar equals one minus the probability of A.",
      "Indeed, A and A bar do not overlap, and together they make up the sample space, whose probability is one."]),
4: T(["Premier exemple, deux pièces. On écrit l'univers d'abord.",
      "Pile pile, pile face, face pile, face face. Quatre issues équiprobables.",
      "Pile face et face pile sont deux issues différentes.",
      "Un de chaque contient deux issues sur quatre. La probabilité vaut donc un demi.",
      "Les trois cas, deux piles, deux faces ou un de chaque, ne se valent pas."],
     ["First example, two coins. We write the sample space first.",
      "Head head, head tail, tail head, tail tail. Four equally likely outcomes.",
      "Head tail and tail head are two different outcomes.",
      "One of each contains two outcomes out of four. So the probability is one half.",
      "The three cases, two heads, two tails or one of each, are not equally likely."]),
5: T(["Deuxième exemple, un dé truqué. La probabilité du six vaut zéro virgule quatre, et les cinq autres faces valent p chacune.",
      "La somme vaut un. Cinq fois p, plus zéro virgule quatre, égale un.",
      "Donc cinq fois p vaut zéro virgule six, et p vaut zéro virgule douze.",
      "Pour un nombre pair, on additionne zéro virgule douze, zéro virgule douze et zéro virgule quatre. On obtient zéro virgule soixante-quatre.",
      "Le dé n'est pas équiprobable, alors on additionne les probabilités au lieu de compter."],
     ["Second example, a loaded die. The probability of a six is zero point four, and the five other faces have probability p each.",
      "The total is one. Five times p, plus zero point four, equals one.",
      "So five times p is zero point six, and p is zero point one two.",
      "For an even number, add zero point one two, zero point one two and zero point four. We get zero point six four.",
      "The die is not equally likely, so we add probabilities instead of counting."]),
6: T(["Troisième exemple. On lance deux dés équilibrés. Quelle est la probabilité que la somme vaille sept ?",
      "L'univers équiprobable, ce sont les trente-six couples, du couple un un au couple six six.",
      "Six couples donnent sept. Un et six, deux et cinq, trois et quatre, et leurs inverses.",
      "La probabilité vaut six sur trente-six, soit un sixième."],
     ["Third example. We roll two fair dice. What is the probability that the sum is seven?",
      "The equally likely sample space is the thirty-six pairs, from one one to six six.",
      "Six pairs give seven. One and six, two and five, three and four, and their reverses.",
      "The probability is six out of thirty-six, which is one sixth."]),
7: T(["Quatrième exemple. Quelle est la probabilité que la somme soit au moins égale à trois ?",
      "Compter trente-cinq couples serait trop long. On passe par le contraire.",
      "Le contraire, c'est une somme égale à deux. Un seul couple, un et un.",
      "La probabilité vaut donc un moins un sur trente-six, soit trente-cinq sur trente-six.",
      "Retiens ce réflexe. Quand l'énoncé dit au moins un, le contraire est aucun."],
     ["Fourth example. What is the probability that the sum is at least three?",
      "Counting thirty-five pairs would take too long. We use the complement.",
      "The complement is a sum equal to two. Only one pair, one and one.",
      "So the probability is one minus one over thirty-six, which is thirty-five over thirty-six.",
      "Remember this reflex. When a question says at least one, the complement is none."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, compter trois cas pour deux pièces. Il y a quatre issues équiprobables, pas trois.",
      "Deuxième erreur, croire que les onze sommes de deux dés sont équiprobables. On compte les trente-six couples.",
      "Troisième erreur, accepter une loi dont la somme ne vaut pas un. C'est le premier contrôle, à chaque fois."],
     ["Here are the three common mistakes.",
      "First mistake, counting three cases for two coins. There are four equally likely outcomes, not three.",
      "Second mistake, thinking the eleven sums of two dice are equally likely. We count the thirty-six pairs.",
      "Third mistake, accepting a distribution that does not add up to one. That is the first check, every time."]),
9: T(["À toi ! Voici trois questions de type examen.",
      "Un. Avec un dé équilibré, quelle est la probabilité d'obtenir au moins cinq ?",
      "Deux. Chez Actu-Basics Assurance, une entreprise fictive, un contrat a zéro, un, deux ou trois sinistres, avec les probabilités zéro virgule sept, zéro virgule deux, q, et zéro virgule zéro deux. Que vaut q ?",
      "Trois. Avec deux dés, quelle est la probabilité que la somme vaille huit ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are three exam-style questions.",
      "One. With a fair die, what is the probability of getting at least five?",
      "Two. At Actu-Basics Insurance, a fictitious company, a policy has zero, one, two or three claims, with probabilities zero point seven, zero point two, q, and zero point zero two. What is q?",
      "Three. With two dice, what is the probability that the sum is eight?",
      "Take your time, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. Cinq et six, deux issues sur six, soit un tiers.",
       "Deux. Un moins zéro virgule sept, moins zéro virgule deux, moins zéro virgule zéro deux, donne zéro virgule zéro huit.",
       "Trois. Deux et six, trois et cinq, quatre et quatre, cinq et trois, six et deux. Cinq couples sur trente-six.",
       "À retenir. On écrit l'univers, on vérifie que la somme vaut un, et pour au moins un, on passe par le contraire."],
      ["Here are the answers.",
       "One. Five and six, two outcomes out of six, so one third.",
       "Two. One minus zero point seven, minus zero point two, minus zero point zero two, gives zero point zero eight.",
       "Three. Two and six, three and five, four and four, five and three, six and two. Five pairs out of thirty-six.",
       "Remember this. Write the sample space, check it adds up to one, and for at least one, use the complement."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
