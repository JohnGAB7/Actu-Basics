# Carrousel Actu-Basics FR et EN, tiré de la leçon publiée « Décrire une étude : population, échantillon,
# variables et échelles de mesure » (Parcours statistique 1, en ligne depuis le 14/12/2026).
# Notions utilisées : seulement celles de cette leçon (types de variables, échelles de mesure, moyenne et
# médiane rappelées du lycée). Définition formelle d'abord, puis l'image intuitive (JG, 29/11).
# LANG ("fr" | "en") est fourni par build.py.
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


TAG = T("STATISTIQUE · LEÇON 1", "STATISTICS · LESSON 1")
EXO = 9
LINA = f"file://{PERSOS}/lina-reflechie.png"
LINA_SALUE = f"file://{PERSOS}/lina-salue.png"
LOGO = f"file://{MARQUE}/{'logo-dark.png' if FR else 'logo-dark-en.png'}"

S = {}

S[1] = ("dark", f"""
<img class="perso" src="{LINA}" style="right:-10px;top:-40px;width:210px">
<div class="kicker">{T("Le piège classique", "The classic trap")}</div>
<h1>{T("20 °C, deux fois plus <span class='hl'>chaud</span> que 10 °C ?", "Is 20 °C twice as <span class='hl'>hot</span> as 10 °C?")}</h1>
<div class="card" style="margin-top:60px">
  <div class="wrong"><span class="mark">✕</span><span class="t">{T("Il fait deux fois plus chaud.", "It is twice as hot.")}</span></div>
  <div class="right" style="margin-top:20px"><span class="mark">✓</span><span>{T("Il fait <span class='hl'>10 degrés de plus</span>.", "It is <span class='hl'>10 degrees warmer</span>.")}</span></div>
</div>
<p class="lead" style="margin-top:54px">{T("Un nombre ne permet pas tous les calculs. C'est l'<b>échelle de mesure</b> qui décide.", "A number does not allow every calculation. The <b>measurement scale</b> decides.")}</p>
""")

def carte_type(titre, defi, ex):
    return f"""<div class="card" style="padding:26px 30px"><div class="lab">{titre}</div>
<div style="font-size:31px;line-height:1.35;margin-top:10px;font-weight:600">{defi}</div><div class="note" style="margin-top:8px">{ex}</div></div>"""

S[2] = ("light", f"""
<div class="kicker">{T("Définition", "Definition")}</div>
<h2>{T("Qualitative ou quantitative ?", "Qualitative or quantitative?")}</h2>
<p class="lead" style="margin-top:24px;font-size:32px">{T("Une variable est <b>qualitative</b> si ses valeurs sont des catégories, <b>quantitative</b> si ce sont des nombres qui mesurent une quantité.",
 "A variable is <b>qualitative</b> if its values are categories, <b>quantitative</b> if they are numbers that measure an amount.")}</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:34px">
{carte_type(T("Nominale", "Nominal"), T("Catégories sans ordre", "Categories with no order"), T("ville, n° de contrat", "city, policy number"))}
{carte_type(T("Ordinale", "Ordinal"), T("Catégories ordonnées", "Ordered categories"), T("satisfaction de 1 à 5", "satisfaction from 1 to 5"))}
{carte_type(T("Discrète", "Discrete"), T("Valeurs que l'on compte", "Values you count"), T("nombre de sinistres", "number of claims"))}
{carte_type(T("Continue", "Continuous"), T("Tout un intervalle", "Any value in an interval"), T("montant, durée, température", "amount, duration, temperature"))}
</div>
""")

def ligne_echelle(nom, op, texte):
    return f"""<div class="card" style="display:flex;gap:26px;align-items:center;padding:24px 32px">
<div style="width:250px;flex:none;font-weight:800;font-size:34px" class="hl">{nom}</div>
<div style="width:150px;flex:none;font-size:38px">{op}</div><div style="font-size:29px;line-height:1.35">{texte}</div></div>"""

S[3] = ("dark", f"""
<div class="kicker">{T("Définition", "Definition")}</div>
<h2>{T("L'échelle de mesure dit quelles opérations ont un sens.", "The measurement scale tells which operations make sense.")}</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:44px">
{ligne_echelle(T("Nominale", "Nominal"), r"\(=,\ \neq\)", T("seulement égal ou différent", "only equal or different"))}
{ligne_echelle(T("Ordinale", "Ordinal"), r"\(<\)", T("on peut aussi ranger", "we can also rank"))}
{ligne_echelle(T("Intervalle", "Interval"), r"\(x_1-x_2\)", T("les écarts ont un sens ; le zéro est une convention", "differences make sense; zero is a convention"))}
{ligne_echelle(T("Rapport", "Ratio"), r"\(\dfrac{x_1}{x_2}\)", T("un vrai zéro : « deux fois plus » a un sens", "a true zero: “twice as much” makes sense"))}
</div>
""")

MARCHES = [(T("Nominale", "Nominal"), T("effectifs, mode", "counts, mode")),
           (T("Ordinale", "Ordinal"), T("+ médiane", "+ median")),
           (T("Intervalle", "Interval"), T("+ écarts, moyenne", "+ differences, mean")),
           (T("Rapport", "Ratio"), T("+ « deux fois plus »", "+ “twice as much”"))]
ESC = "".join(f"""<div style="position:absolute;left:{i*226}px;bottom:0;width:226px;height:{170+i*125}px;background:{'#F2B134' if i==3 else '#0B1526'};
color:{'#0B1526' if i==3 else '#F5F3EE'};border-radius:18px 18px 0 0;border:2px solid #F2B134;padding:20px 16px">
<div style="font-weight:800;font-size:31px">{m}</div><div style="font-size:27px;line-height:1.3;margin-top:10px;opacity:.92">{r}</div></div>"""
              for i, (m, r) in enumerate(MARCHES))

S[4] = ("light", f"""
<div class="kicker">{T("L'image à retenir", "The picture to remember")}</div>
<h2>{T("Un escalier : chaque marche garde tout, et ajoute une opération.", "A staircase: each step keeps everything, and adds one operation.")}</h2>
<div style="position:relative;height:560px;margin-top:56px">{ESC}</div>
<p class="lead" style="margin-top:34px;font-size:32px">{T("Plus on monte, plus on a le droit de calculer.", "The higher you climb, the more you may calculate.")}</p>
""")

S[5] = ("dark", f"""
<div class="kicker">{T("Exemple résolu 1 · la température", "Worked example 1 · temperature")}</div>
<h2 style="font-size:58px">{T("Changeons d'unité : degrés Fahrenheit.", "Let's change units: degrees Fahrenheit.")}</h2>
<div class="card" style="margin-top:34px;text-align:center;font-size:44px">\\(F = 1{T("{,}", ".")}8 \\times C + 32\\)</div>
<div class="card" style="margin-top:20px;font-size:34px;line-height:1.7">
  \\(10\\ °\\mathrm{{C}} \\to 1{T("{,}", ".")}8 \\times 10 + 32 = 50\\ °\\mathrm{{F}}\\)<br>
  \\(20\\ °\\mathrm{{C}} \\to 1{T("{,}", ".")}8 \\times 20 + 32 = 68\\ °\\mathrm{{F}}\\)
</div>
<div style="display:flex;gap:20px;margin-top:20px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("En °C", "In °C")}</div><div style="font-size:40px;margin-top:10px">\\(\\dfrac{{20}}{{10}} = 2\\)</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("En °F", "In °F")}</div><div style="font-size:40px;margin-top:10px">\\(\\dfrac{{68}}{{50}} = 1{T("{,}", ".")}36\\)</div></div>
</div>
<p class="lead" style="margin-top:28px;font-size:32px">{T("Même matinée, deux rapports différents : le rapport n'a <b>aucun sens</b> ici.", "Same morning, two different ratios: here the ratio has <b>no meaning</b>.")}</p>
""")

S[6] = ("light", f"""
<div class="kicker">{T("Démonstration", "Proof")}</div>
<h2 style="font-size:56px">{T("Pourquoi les écarts tiennent, et pas les rapports", "Why differences hold, and ratios don't")}</h2>
<p class="lead" style="margin-top:20px;font-size:30px">{T("Changer d'unité, c'est appliquer \\(y = a \\times x + b\\), avec \\(a > 0\\).", "Changing units means applying \\(y = a \\times x + b\\), with \\(a > 0\\).")}</p>
<div class="card" style="margin-top:26px;font-size:34px;line-height:1.9">
  \\(y_1 - y_2 = (a \\times x_1 + b) - (a \\times x_2 + b)\\)<br>
  \\(\\phantom{{y_1 - y_2}} = a \\times (x_1 - x_2)\\)
  <div class="note">{T("Les deux b s'annulent : un écart est seulement multiplié par a, donc deux écarts gardent le même rapport.", "The two b cancel out: a difference is only multiplied by a, so two differences keep the same ratio.")}</div>
</div>
<div class="card" style="margin-top:20px;font-size:34px">
  \\(\\dfrac{{y_1}}{{y_2}} = \\dfrac{{a \\times x_1 + b}}{{a \\times x_2 + b}} \\neq \\dfrac{{x_1}}{{x_2}}\\) {T("si", "if")} \\(b \\neq 0\\)
  <div class="note">{T("Le b ne s'annule pas. Le coupable : le zéro choisi par convention.", "The b does not cancel. The culprit: a zero chosen by convention.")}</div>
</div>
""")

S[7] = ("dark", f"""
<div class="kicker">{T("Exemple résolu 2 · les montants", "Worked example 2 · amounts")}</div>
<h2 style="font-size:58px">{T("Francs CFA en euros : ici, b = 0.", "CFA francs to euros: here, b = 0.")}</h2>
<div class="card" style="margin-top:34px;text-align:center;font-size:42px">\\(y = \\dfrac{{x}}{{655{T("{,}", ".")}957}}\\)
<div class="note">{T("Zéro franc vaut zéro euro : un vrai zéro.", "Zero francs is zero euros: a true zero.")}</div></div>
<div class="card" style="margin-top:20px;font-size:34px;line-height:1.7">
  \\({T("300\\,000", "300{,}000")}\\ \\mathrm{{F}} \\to {T("457{,}35", "457.35")}\\ €\\)<br>
  \\({T("150\\,000", "150{,}000")}\\ \\mathrm{{F}} \\to {T("228{,}67", "228.67")}\\ €\\)
</div>
<div class="card" style="margin-top:20px;text-align:center;font-size:40px">\\(\\dfrac{{{T("300\\,000", "300{,}000")}}}{{{T("150\\,000", "150{,}000")}}} = 2 \\qquad \\dfrac{{{T("457{,}35", "457.35")}}}{{{T("228{,}67", "228.67")}}} \\approx 2\\)</div>
<p class="lead" style="margin-top:26px;font-size:32px">{T("Le même rapport dans les deux unités : « deux fois plus cher » a un sens. Échelle de <b>rapport</b>.", "The same ratio in both units: “twice as expensive” makes sense. A <b>ratio</b> scale.")}</p>
""")

def piege(faux, vrai, pourquoi):
    return f"""<div class="card" style="padding:26px 34px">
<div class="wrong" style="font-size:36px"><span class="mark">✕</span><span class="t">{faux}</span></div>
<div class="right" style="font-size:36px;margin-top:10px"><span class="mark">✓</span><span>{vrai}</span></div>
<div class="note" style="margin-left:76px">{pourquoi}</div></div>"""

S[8] = ("light", f"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:20px;margin-top:36px">
{piege(T("Ville moyenne : 2,1", "Average city: 2.1"), T("Effectifs et mode", "Counts and mode"), T("1 = Dakar, 2 = Abidjan… : un code, pas une quantité.", "1 = Dakar, 2 = Abidjan…: a code, not an amount."))}
{piege(T("20 °C = 2 × 10 °C", "20 °C = 2 × 10 °C"), T("10 degrés de plus", "10 degrees warmer"), T("Échelle d'intervalle : on compare des écarts.", "Interval scale: compare differences."))}
{piege(T("Contrat n° 1047 « plus grand » que n° 512", "Policy 1047 “bigger” than policy 512"), T("Une simple étiquette", "Just a label"), T("Un nombre n'est pas forcément une quantité.", "A number is not always an amount."))}
</div>
""")

def q(n, txt):
    return f"""<div class="card" style="padding:24px 34px;display:flex;align-items:center"><span class="num">{n}</span><span style="font-size:36px;font-weight:600">{txt}</span></div>"""

S[9] = ("dark", f"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:60px">{T("Type et échelle de chaque variable ?", "Type and scale of each variable?")}</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:38px">
{q(1, T("le code postal 75011", "the postcode 75011"))}
{q(2, T("la taille en centimètres", "height in centimetres"))}
{q(3, T("le niveau : débutant, moyen, expert", "level: beginner, intermediate, expert"))}
{q(4, T("la température en °F", "temperature in °F"))}
</div>
<p class="lead" style="margin-top:34px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")

def r(n, txt, pourquoi):
    return f"""<div style="display:flex;align-items:flex-start;gap:4px"><span class="num" style="margin-top:4px">{n}</span>
<div><div style="font-size:34px;font-weight:700">{txt}</div><div class="note" style="margin-top:2px">{pourquoi}</div></div></div>"""

S[10] = ("light", f"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:18px">
{r(1, T("Qualitative nominale", "Qualitative, nominal"), T("Un code : la moyenne de deux codes postaux ne veut rien dire.", "A code: the mean of two postcodes means nothing."))}
{r(2, T("Quantitative continue, échelle de rapport", "Quantitative, continuous, ratio scale"), T("0 cm = aucune taille : un vrai zéro.", "0 cm = no height at all: a true zero."))}
{r(3, T("Qualitative ordinale", "Qualitative, ordinal"), T("Un ordre, mais pas d'écarts égaux.", "An order, but no equal gaps."))}
{r(4, T("Quantitative continue, échelle d'intervalle", "Quantitative, continuous, interval scale"), T("0 °F est une convention.", "0 °F is a convention."))}
</div>
<div class="card" style="margin-top:34px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:30px 30px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:36px;line-height:1.35;margin-top:12px;font-weight:700">{T("Avant de calculer, demande-toi :<br>quelle échelle ?", "Before you calculate, ask:<br>which scale?")}</div>
  <div style="font-size:26px;line-height:1.4;margin-top:10px;color:#A9B6CB">{T("vrai zéro → rapports · zéro conventionnel → écarts seulement", "true zero → ratios · conventional zero → differences only")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:28px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçon complète, exemples et exercices :", "Full lesson, examples and exercises:")}</b><br>{T("Parcours statistique 1 · lien en bio", "Statistics path 1 · link in bio")}</div>
</div>
""")

S[11] = ("dark", f"""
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
# Aucun sigle prononcé ; nombres écrits en lettres quand la synthèse pourrait hésiter.
V = {
1: T(["Vingt degrés, est-ce deux fois plus chaud que dix degrés ?", "Non. Il fait simplement dix degrés de plus.",
      "Un nombre ne permet pas tous les calculs. C'est l'échelle de mesure qui décide."],
     ["Is twenty degrees twice as hot as ten degrees?", "No. It is simply ten degrees warmer.",
      "A number does not allow every calculation. The measurement scale decides."]),
2: T(["Définition. Une variable est qualitative si ses valeurs sont des catégories.",
      "Elle est quantitative si ce sont des nombres qui mesurent une quantité.",
      "Une variable qualitative est nominale, sans ordre, comme la ville, ou ordinale, avec un ordre, comme la satisfaction.",
      "Une variable quantitative est discrète si on compte ses valeurs, ou continue si elle prend tout un intervalle."],
     ["Definition. A variable is qualitative if its values are categories.",
      "It is quantitative if they are numbers that measure an amount.",
      "A qualitative variable is nominal, with no order, like the city, or ordinal, with an order, like satisfaction.",
      "A quantitative variable is discrete if you count its values, or continuous if it takes any value in an interval."]),
3: T(["Définition. L'échelle de mesure dit quelles opérations ont un sens.",
      "Sur une échelle nominale, on dit seulement égal ou différent.", "Sur une échelle ordinale, on peut aussi ranger.",
      "Sur une échelle d'intervalle, les écarts ont un sens, mais le zéro est une convention.",
      "Sur une échelle de rapport, il existe un vrai zéro, et deux fois plus a un sens."],
     ["Definition. The measurement scale tells which operations make sense.",
      "On a nominal scale, we can only say equal or different.", "On an ordinal scale, we can also rank.",
      "On an interval scale, differences make sense, but zero is a convention.",
      "On a ratio scale, there is a true zero, and twice as much makes sense."]),
4: T(["L'image à retenir est un escalier.", "Chaque marche garde les opérations de la marche du dessous, et en ajoute une.",
      "Effectifs et mode, puis la médiane, puis les écarts et la moyenne, et enfin les rapports.",
      "Plus on monte, plus on a le droit de calculer."],
     ["The picture to remember is a staircase.", "Each step keeps the operations of the step below, and adds one.",
      "Counts and mode, then the median, then differences and the mean, and finally ratios.",
      "The higher you climb, the more you may calculate."]),
5: T(["Exemple résolu. Passons des degrés Celsius aux degrés Fahrenheit.",
      "On multiplie par un virgule huit, puis on ajoute trente-deux.",
      "Dix degrés Celsius donnent un virgule huit fois dix, plus trente-deux, soit cinquante.",
      "Vingt degrés Celsius donnent trente-six plus trente-deux, soit soixante-huit.",
      "En Celsius, vingt divisé par dix donne deux. En Fahrenheit, soixante-huit divisé par cinquante donne un virgule trente-six.",
      "Le même fait donne deux rapports différents. Le rapport n'a donc aucun sens ici."],
     ["Worked example. Let's go from degrees Celsius to degrees Fahrenheit.",
      "We multiply by one point eight, then add thirty-two.",
      "Ten degrees Celsius give one point eight times ten, plus thirty-two, which is fifty.",
      "Twenty degrees Celsius give thirty-six plus thirty-two, which is sixty-eight.",
      "In Celsius, twenty divided by ten gives two. In Fahrenheit, sixty-eight divided by fifty gives one point three six.",
      "The same fact gives two different ratios. So the ratio has no meaning here."]),
6: T(["Démonstration. Changer d'unité, c'est appliquer y égale a fois x plus b, avec a positif.",
      "La différence y un moins y deux vaut a fois x un plus b, moins a fois x deux plus b.",
      "Les deux b s'annulent, il reste a fois x un moins x deux.",
      "Un écart est seulement multiplié par a, donc deux écarts gardent le même rapport.",
      "Dans un rapport de valeurs, le b reste en haut et en bas, et ne s'annule pas.",
      "Le coupable, c'est le zéro choisi par convention."],
     ["Proof. Changing units means applying y equals a times x plus b, with a positive.",
      "The difference y one minus y two is a times x one plus b, minus a times x two plus b.",
      "The two b cancel out, leaving a times x one minus x two.",
      "A difference is only multiplied by a, so two differences keep the same ratio.",
      "In a ratio of values, b stays at the top and the bottom, and does not cancel.",
      "The culprit is the zero chosen by convention."]),
7: T(["Deuxième exemple résolu, avec des montants.",
      "Pour passer des francs aux euros, on divise par six cent cinquante-cinq virgule neuf cinq sept.",
      "Ici, b vaut zéro, car zéro franc vaut zéro euro. C'est un vrai zéro.",
      "Trois cent mille francs valent environ quatre cent cinquante-sept euros. Cent cinquante mille francs valent environ deux cent vingt-huit euros.",
      "Le rapport vaut deux dans les deux unités. Dire deux fois plus cher a un sens."],
     ["Second worked example, with amounts.",
      "To go from francs to euros, we divide by six hundred fifty-five point nine five seven.",
      "Here, b is zero, because zero francs is zero euros. It is a true zero.",
      "Three hundred thousand francs are about four hundred fifty-seven euros. One hundred fifty thousand francs are about two hundred twenty-eight euros.",
      "The ratio is two in both units. Saying twice as expensive makes sense."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, calculer la ville moyenne. Un code de ville n'est pas une quantité, on donne les effectifs et le mode.",
      "Deuxième erreur, dire deux fois plus chaud. Sur une échelle d'intervalle, on compare des écarts.",
      "Troisième erreur, croire qu'un numéro de contrat est une quantité. C'est une simple étiquette."],
     ["Here are the three common mistakes.",
      "First mistake, computing the average city. A city code is not an amount, so report counts and the mode.",
      "Second mistake, saying twice as hot. On an interval scale, we compare differences.",
      "Third mistake, treating a policy number as an amount. It is just a label."]),
9: T(["À toi ! Donne le type et l'échelle de chaque variable.", "Un. Le code postal soixante-quinze zéro onze.",
      "Deux. La taille en centimètres.", "Trois. Le niveau, débutant, moyen ou expert.",
      "Quatre. La température en degrés Fahrenheit.", "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Give the type and the scale of each variable.", "One. The postcode seven five zero one one.",
      "Two. Height in centimetres.", "Three. The level, beginner, intermediate or expert.",
      "Four. Temperature in degrees Fahrenheit.", "Take your time to answer, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.", "Un. Le code postal est qualitatif nominal. C'est un code, pas une quantité.",
       "Deux. La taille est quantitative continue, sur une échelle de rapport, car zéro centimètre est un vrai zéro.",
       "Trois. Le niveau est qualitatif ordinal. Il a un ordre, mais pas d'écarts égaux.",
       "Quatre. La température en Fahrenheit est quantitative continue, sur une échelle d'intervalle.",
       "À retenir. Avant de calculer, demande-toi toujours quelle est l'échelle."],
      ["Here are the answers.", "One. The postcode is qualitative and nominal. It is a code, not an amount.",
       "Two. Height is quantitative and continuous, on a ratio scale, because zero centimetres is a true zero.",
       "Three. The level is qualitative and ordinal. It has an order, but no equal gaps.",
       "Four. Temperature in Fahrenheit is quantitative and continuous, on an interval scale.",
       "Remember this. Before you calculate, always ask which scale it is."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
