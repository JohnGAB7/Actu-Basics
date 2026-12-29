# Carrousel Actu-Basics FR et EN du 02/01/2027, qui couvre les deux Shorts du jour (rythme fixé par JG le 29/12) :
# « la notation Σ » (Parcours statistique 4, « Outils de calcul 1 ») et « les classes [a ; b[ »
# (Parcours statistique 6, « Tableaux de fréquences, histogrammes »). Notions utilisées : leçons 1 à 6 seulement.
# Définition formelle d'abord, puis l'image intuitive (JG, 29/11).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("STATISTIQUE · LEÇONS 4 ET 6", "STATISTICS · LESSONS 4 AND 6")
EXO = 9
LINA = f"file://{PERSOS}/lina-reflechie.png"
LOGO = f"file://{MARQUE}/{'logo-dark.png' if FR else 'logo-dark-en.png'}"
SEP = r"\,;\," if FR else ","


def cl(a, b):
    return rf"[{a}{SEP}{b}["


S = {}

S[1] = ("dark", rf"""
<img class="perso" src="{LINA}" style="right:-10px;top:-40px;width:200px">
<div class="kicker">{T("Deux pièges d'écriture", "Two writing traps")}</div>
<h1 style="font-size:76px;max-width:760px">{T("La somme des carrés, c'est le <span class='hl'>carré de la somme</span> ?", "Is the sum of squares the <span class='hl'>square of the sum</span>?")}</h1>
<div style="display:flex;gap:20px;margin-top:44px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">x = 1, 2, 3</div>
    <div style="font-size:34px;line-height:1.7;margin-top:8px">\(1 + 4 + 9 = 14\)<br>\((1 + 2 + 3)^2 = 36\)</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Classes fermées", "Closed classes")}</div>
    <div style="font-size:34px;line-height:1.7;margin-top:8px">\([10{SEP}20]\)<br>\([20{SEP}30]\)</div>
    <div class="note">{T("20 minutes : compté deux fois", "20 minutes: counted twice")}</div></div>
</div>
<p class="lead" style="margin-top:34px">{T("Deux outils pour écrire juste : le symbole <b>Σ</b> et les classes <b>[a ; b[</b>.", "Two tools to write it right: the <b>Σ</b> symbol and <b>[a, b[</b> classes.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définition · leçon 4", "Definition · lesson 4")}</div>
<h2>{T("Le symbole somme Σ", "The summation symbol Σ")}</h2>
<div class="card" style="margin-top:34px;text-align:center;font-size:48px">\(\displaystyle\sum_{{i=1}}^{{n}} x_i = x_1 + x_2 + \dots + x_n\)
<div class="note" style="font-size:27px">{T("« somme, pour i allant de 1 à n, de x indice i »", "“sum, for i from 1 to n, of x sub i”")}</div></div>
<div class="card" style="margin-top:22px"><div style="font-size:31px;line-height:1.45;font-weight:600">{T("On remplace i par chaque entier de 1 à n, puis on additionne les termes obtenus.", "Replace i by each integer from 1 to n, then add up the terms.")}</div></div>
<p class="lead" style="margin-top:28px">{T("L'indice dit <b>quel jour</b>, quelle personne, quelle mesure.", "The subscript says <b>which day</b>, which person, which measurement.")}</p>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 1 · les pots vendus", "Worked example 1 · jars sold")}</div>
<h2 style="font-size:56px">{T("5 jours : 12, 15, 9, 20, 14 pots", "5 days: 12, 15, 9, 20, 14 jars")}</h2>
<div class="card" style="margin-top:30px;font-size:38px;text-align:center">\(\displaystyle\sum_{{i=1}}^{{5}} x_i = 12 + 15 + 9 + 20 + 14 = 70\)</div>
<div class="card" style="margin-top:20px;font-size:38px;text-align:center">\(\bar x = \dfrac{{1}}{{5}} \times \displaystyle\sum_{{i=1}}^{{5}} x_i = \dfrac{{70}}{{5}} = 14\)
<div class="note">{T("La moyenne de la leçon 1, écrite en une ligne.", "The mean from lesson 1, written in one line.")}</div></div>
""")

S[4] = ("light", rf"""
<div class="kicker">{T("Démonstration · sortir une constante", "Proof · taking a constant out")}</div>
<h2 style="font-size:54px">{T("Chaque pot coûte 1 500 F : la recette&nbsp;?", "Each jar costs 1,500 F: total takings?")}</h2>
<div class="card" style="margin-top:28px;font-size:34px;line-height:1.6">
<div>\(\displaystyle\sum_{{i=1}}^{{5}} 1500 \times x_i = 1500 \times x_1 + \dots + 1500 \times x_5\)</div>
<div style="margin-top:18px">\(= 1500 \times (x_1 + \dots + x_5) = 1500 \times \displaystyle\sum_{{i=1}}^{{5}} x_i\)</div>
<div style="margin-top:18px">\(= 1500 \times 70 = {T(r"105\,000", r"105{,}000")}\ \mathrm{{F}}\)</div>
<div class="note">{T("On met 1 500 en facteur : c'est la distributivité.", "Factor out 1,500: that is distributivity.")}</div></div>
<p class="lead" style="margin-top:24px">\(\displaystyle\sum c \times x_i = c \times \sum x_i\)</p>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Ce qui ne sort pas", "What does not come out")}</div>
<h2 style="font-size:56px">{T("Le carré, lui, ne sort pas.", "The square does not come out.")}</h2>
<div style="display:flex;gap:20px;margin-top:34px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Somme des carrés", "Sum of squares")}</div>
    <div style="font-size:34px;margin-top:10px">\(\displaystyle\sum x_i^2\)</div><div style="font-size:32px;margin-top:10px">\(1 + 4 + 9 = 14\)</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Carré de la somme", "Square of the sum")}</div>
    <div style="font-size:34px;margin-top:10px">\(\Big(\displaystyle\sum x_i\Big)^2\)</div><div style="font-size:32px;margin-top:10px">\(6^2 = 36\)</div></div>
</div>
<p class="lead" style="margin-top:30px">{T(r"\(14 \neq 36\). Cette différence servira pour la variance.", r"\(14 \neq 36\). This gap will matter for the variance.")}</p>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Définition · leçon 6", "Definition · lesson 6")}</div>
<h2>{T("Classes et fréquences", "Classes and frequencies")}</h2>
<div class="card" style="margin-top:30px"><div style="font-size:31px;line-height:1.45;font-weight:600">{T(r"Une variable continue se regroupe en classes \([a\,;\,b[\) : <b>a compris, b exclu</b>.", r"A continuous variable is grouped into classes \([a,b[\): <b>a included, b excluded</b>.")}</div></div>
<div class="card" style="margin-top:20px;text-align:center;font-size:40px">\(f_j = \dfrac{{n_j}}{{n}} \qquad F_j = f_1 + \dots + f_j\)
<div class="note" style="font-size:26px">{T("fréquence de la classe j · fréquence cumulée : part sous la borne b", "frequency of class j · cumulative frequency: share below the bound b")}</div></div>
<p class="lead" style="margin-top:26px">{T("Fermé à gauche, ouvert à droite : chaque valeur tombe dans <b>une seule</b> classe.", "Closed on the left, open on the right: each value falls in <b>one class only</b>.")}</p>
""")

LIG = [("0", "10", 6, "0.15", "0.15"), ("10", "20", 14, "0.35", "0.50"), ("20", "30", 10, "0.25", "0.75"),
       ("30", "40", 6, "0.15", "0.90"), ("40", "50", 3, "0.075", "0.975"), ("50", "60", 1, "0.025", "1")]
TAB = "".join(rf"<tr><td>\({cl(a, b)}\)</td><td>{n}</td><td>\({d(f)}\)</td><td>\({d(F)}\)</td></tr>" for a, b, n, f, F in LIG)

S[7] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 2 · 40 temps de trajet", "Worked example 2 · 40 travel times")}</div>
<h2 style="font-size:54px">{T("Combien mettent moins de 30 min&nbsp;?", "How many take under 30 min?")}</h2>
<table class="xl" style="margin-top:26px;width:100%;font-size:30px;text-align:center">
<tr><th>{T("Classe (min)", "Class (min)")}</th><th>\(n_j\)</th><th>\(f_j = n_j \div 40\)</th><th>\(F_j\)</th></tr>{TAB}</table>
<div class="card" style="margin-top:20px;font-size:31px;line-height:1.5">{T(r"À la borne 30 : \(F_3 = 0{,}15 + 0{,}35 + 0{,}25 = 0{,}75\). <b>75 % des élèves</b> mettent moins de 30 minutes.", r"At the bound 30: \(F_3 = 0.15 + 0.35 + 0.25 = 0.75\). <b>75% of students</b> take under 30 minutes.")}</div>
""")


def piege(faux, vrai, pourquoi):
    return rf"""<div class="card" style="padding:24px 32px">
<div class="wrong" style="font-size:34px"><span class="mark">✕</span><span class="t">{faux}</span></div>
<div class="right" style="font-size:34px;margin-top:10px"><span class="mark">✓</span><span>{vrai}</span></div>
<div class="note" style="margin-left:76px">{pourquoi}</div></div>"""


S[8] = ("light", rf"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege(rf"\([10{SEP}20]\ \ [20{SEP}30]\)", rf"\([10{SEP}20[\ \ [20{SEP}30[\)", T("Sinon, 20 minutes tombe dans deux classes.", "Otherwise, 20 minutes falls in two classes."))}
{piege(r"\(\sum x_i^2 = (\sum x_i)^2\)", r"\(14 \neq 36\)", T("Le carré se calcule terme par terme.", "Square each term first."))}
{piege(T("Des fréquences qui font 0,95", "Frequencies adding up to 0.95"), r"\(\sum f_j = 1\)", T("Vérifie toujours le total : 100 %.", "Always check the total: 100%."))}
</div>
""")


def q(n, txt):
    return rf"""<div class="card" style="padding:22px 30px;display:flex;align-items:flex-start"><span class="num">{n}</span><span style="font-size:31px;font-weight:600;line-height:1.4">{txt}</span></div>"""


S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Quatre questions, type examen.", "Four exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
{q(1, T(r"Avec 12, 15, 9, 20, 14 : que vaut \(\sum_{i=2}^{4} x_i\) ?", r"With 12, 15, 9, 20, 14: what is \(\sum_{i=2}^{4} x_i\)?"))}
{q(2, T(r"Que vaut \(\sum_{i=1}^{5} 2\) ?", r"What is \(\sum_{i=1}^{5} 2\)?"))}
{q(3, T("Un élève met exactement 30 min. Dans quelle classe ?", "A student takes exactly 30 min. Which class?"))}
{q(4, T(r"\(F_2 = 0{,}50\). Quelle part met 20 min ou plus ?", r"\(F_2 = 0.50\). What share takes 20 min or more?"))}
</div>
<p class="lead" style="margin-top:24px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")


def r(n, txt, pourquoi):
    return rf"""<div style="display:flex;align-items:flex-start;gap:4px"><span class="num" style="margin-top:4px">{n}</span>
<div><div style="font-size:33px;font-weight:700">{txt}</div><div class="note" style="margin-top:2px">{pourquoi}</div></div></div>"""


S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:14px">
{r(1, "44", T(r"\(x_2 + x_3 + x_4 = 15 + 9 + 20 = 44\)", r"\(x_2 + x_3 + x_4 = 15 + 9 + 20 = 44\)"))}
{r(2, "10", r"\(2 + 2 + 2 + 2 + 2 = 5 \times 2 = 10\)")}
{r(3, rf"\({cl(30, 40)}\)", T("30 est compris à gauche, exclu de [20 ; 30[.", "30 is included on the left, excluded from [20, 30[."))}
{r(4, T("50 %", "50%"), T(r"\(1 - F_2 = 1 - 0{,}50 = 0{,}50\)", r"\(1 - F_2 = 1 - 0.50 = 0.50\)"))}
</div>
<div class="card" style="margin-top:24px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:26px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">{T("Une constante sort de Σ, un carré non.<br>Classes : fermé à gauche, ouvert à droite.", "A constant comes out of Σ, a square does not.<br>Classes: closed left, open right.")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçons complètes et exercices :", "Full lessons and exercises:")}</b><br>{T("Parcours statistique 4 et 6 · lien en bio", "Statistics path 4 and 6 · link in bio")}</div>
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
1: T(["La somme des carrés, est-ce le carré de la somme ?",
      "Avec un, deux et trois, un plus quatre plus neuf donne quatorze, mais six au carré donne trente-six.",
      "Et avec des classes fermées des deux côtés, un élève qui met vingt minutes est compté deux fois.",
      "Voici deux outils pour écrire juste, le symbole somme et les classes."],
     ["Is the sum of squares the square of the sum?",
      "With one, two and three, one plus four plus nine gives fourteen, but six squared gives thirty-six.",
      "And with classes closed on both sides, a student who takes twenty minutes is counted twice.",
      "Here are two tools to write it right, the summation symbol and classes."]),
2: T(["Définition. Soient n nombres, x un, x deux, jusqu'à x n. Le grand sigma note leur somme.",
      "On lit, somme pour i allant de un à n, de x indice i.",
      "On remplace i par chaque entier de un à n, puis on additionne les termes obtenus.",
      "L'indice dit de quel jour, de quelle personne ou de quelle mesure on parle."],
     ["Definition. Let n numbers be x one, x two, up to x n. The big sigma denotes their sum.",
      "We read, sum for i from one to n of x sub i.",
      "Replace i by each integer from one to n, then add up the terms.",
      "The subscript says which day, which person or which measurement we mean."]),
3: T(["Exemple résolu. Une vendeuse note ses pots vendus pendant cinq jours.",
      "Douze plus quinze plus neuf plus vingt plus quatorze égale soixante-dix pots.",
      "La moyenne vaut un cinquième de cette somme, soixante-dix divisé par cinq, soit quatorze pots par jour.",
      "C'est la moyenne de la leçon un, écrite en une seule ligne."],
     ["Worked example. A seller records the jars sold over five days.",
      "Twelve plus fifteen plus nine plus twenty plus fourteen equals seventy jars.",
      "The mean is one fifth of that sum, seventy divided by five, so fourteen jars a day.",
      "It is the mean from lesson one, written in a single line."]),
4: T(["Démonstration. Chaque pot coûte mille cinq cents francs. Quelle est la recette ?",
      "La somme des mille cinq cents fois x i, c'est mille cinq cents fois x un, plus et cetera, jusqu'à mille cinq cents fois x cinq.",
      "On met mille cinq cents en facteur, c'est la distributivité. Il reste mille cinq cents fois la somme des x i.",
      "Mille cinq cents fois soixante-dix donne cent cinq mille francs.",
      "Une constante sort donc de la somme."],
     ["Proof. Each jar costs one thousand five hundred francs. What are the takings?",
      "The sum of fifteen hundred times x i is fifteen hundred times x one, plus and so on, up to fifteen hundred times x five.",
      "We factor out fifteen hundred, that is distributivity. What remains is fifteen hundred times the sum of the x i.",
      "Fifteen hundred times seventy gives one hundred and five thousand francs.",
      "So a constant comes out of the sum."]),
5: T(["Mais attention, le carré, lui, ne sort pas.",
      "La somme des carrés de un, deux et trois vaut un plus quatre plus neuf, soit quatorze.",
      "Le carré de la somme vaut six au carré, soit trente-six.",
      "Quatorze n'est pas trente-six. Cette différence servira plus tard pour la variance."],
     ["But careful, the square does not come out.",
      "The sum of the squares of one, two and three is one plus four plus nine, so fourteen.",
      "The square of the sum is six squared, so thirty-six.",
      "Fourteen is not thirty-six. This gap will matter later for the variance."]),
6: T(["Définition. Une variable continue, comme un temps de trajet, se regroupe en classes.",
      "Une classe va de a compris à b exclu.",
      "La fréquence f j est l'effectif de la classe divisé par l'effectif total. La fréquence cumulée F j additionne les fréquences des classes un à j.",
      "Fermé à gauche, ouvert à droite, chaque valeur tombe dans une seule classe."],
     ["Definition. A continuous variable, like a travel time, is grouped into classes.",
      "A class goes from a included to b excluded.",
      "The frequency f j is the class count divided by the total count. The cumulative frequency F j adds the frequencies of classes one to j.",
      "Closed on the left, open on the right, each value falls in one class only."]),
7: T(["Deuxième exemple résolu. On range quarante temps de trajet en classes de dix minutes.",
      "Six, quatorze, dix, six, trois et un élèves. Chaque effectif divisé par quarante donne la fréquence.",
      "On cumule. Zéro virgule quinze, plus zéro virgule trente-cinq, plus zéro virgule vingt-cinq, donne zéro virgule soixante-quinze.",
      "Soixante-quinze pour cent des élèves mettent donc moins de trente minutes."],
     ["Second worked example. We sort forty travel times into ten-minute classes.",
      "Six, fourteen, ten, six, three and one students. Each count divided by forty gives the frequency.",
      "We accumulate. Zero point one five, plus zero point three five, plus zero point two five, gives zero point seven five.",
      "So seventy-five percent of the students take less than thirty minutes."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, des classes fermées des deux côtés. Vingt minutes tombe alors dans deux classes.",
      "Deuxième erreur, croire que la somme des carrés égale le carré de la somme.",
      "Troisième erreur, des fréquences qui ne font pas un. Vérifie toujours que le total fait cent pour cent."],
     ["Here are the three common mistakes.",
      "First mistake, classes closed on both sides. Twenty minutes then falls in two classes.",
      "Second mistake, thinking the sum of squares equals the square of the sum.",
      "Third mistake, frequencies that do not add up to one. Always check the total is one hundred percent."]),
9: T(["À toi ! Voici quatre questions de type examen.",
      "Un. Avec douze, quinze, neuf, vingt et quatorze, que vaut la somme pour i allant de deux à quatre de x i ?",
      "Deux. Que vaut la somme pour i allant de un à cinq de deux ?",
      "Trois. Un élève met exactement trente minutes. Dans quelle classe tombe-t-il ?",
      "Quatre. F deux vaut zéro virgule cinquante. Quelle part des élèves met vingt minutes ou plus ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are four exam-style questions.",
      "One. With twelve, fifteen, nine, twenty and fourteen, what is the sum for i from two to four of x i?",
      "Two. What is the sum for i from one to five of two?",
      "Three. A student takes exactly thirty minutes. Which class does he fall in?",
      "Four. F two is zero point five. What share of students takes twenty minutes or more?",
      "Take your time to answer, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. Quinze plus neuf plus vingt donne quarante-quatre.",
       "Deux. Deux, cinq fois, donne cinq fois deux, soit dix.",
       "Trois. Trente est compris à gauche, donc il tombe dans la classe de trente à quarante.",
       "Quatre. Un moins zéro virgule cinquante donne zéro virgule cinquante, soit cinquante pour cent.",
       "À retenir. Une constante sort de la somme, un carré non. Et les classes sont fermées à gauche, ouvertes à droite."],
      ["Here are the answers.",
       "One. Fifteen plus nine plus twenty gives forty-four.",
       "Two. Two, five times, gives five times two, so ten.",
       "Three. Thirty is included on the left, so it falls in the class from thirty to forty.",
       "Four. One minus zero point five gives zero point five, so fifty percent.",
       "Remember this. A constant comes out of the sum, a square does not. And classes are closed on the left, open on the right."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
