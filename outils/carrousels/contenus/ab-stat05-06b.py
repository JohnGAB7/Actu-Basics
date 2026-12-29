# Carrousel Actu-Basics FR et EN du 03/01/2027, qui couvre les deux Shorts du jour (rythme fixé par JG le 29/12) :
# « 1 chance sur 25 chaque année » (Parcours statistique 5, taux pour 1 000) et « barres séparées ou rectangles accolés »
# (Parcours statistique 6, diagramme en barres ou histogramme). Notions utilisées : leçons 1 à 6 seulement.
# Définition formelle d'abord, puis l'image intuitive (JG, 29/11). Entreprise fictive annoncée (DEC-037).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("STATISTIQUE · LEÇONS 5 ET 6", "STATISTICS · LESSONS 5 AND 6")
EXO = 9
LINA = f"file://{PERSOS}/lina-reflechie.png"
LOGO = f"file://{MARQUE}/{'logo-dark.png' if FR else 'logo-dark-en.png'}"
SEP = r"\,;\," if FR else ","
MIL = T(r"1\,000", r"1{,}000")
ENT = T("Actu-Basics Assurance", "Actu-Basics Insurance")


def graphe(vals, noms, accole, w=820, h=300, coul="#3BA3F5", axe=""):
    """Diagramme en barres séparées (accole=False) ou histogramme à rectangles accolés (accole=True)."""
    n = len(vals); m = max(vals); lb = w / n
    svg = ""
    for i, v in enumerate(vals):
        hh = (h - 60) * v / m
        x = i * lb + (0 if accole else lb * 0.25)
        larg = lb if accole else lb * 0.5
        svg += f"<rect x='{x:.0f}' y='{h - 34 - hh:.0f}' width='{larg:.0f}' height='{hh:.0f}' fill='{coul}' stroke='#0B1526' stroke-width='2'/>"
        svg += f"<text x='{x + larg / 2:.0f}' y='{h - 40 - hh:.0f}' font-size='24' font-weight='700' fill='#F5F3EE' text-anchor='middle'>{v}</text>"
        if not accole:
            svg += f"<text x='{x + larg / 2:.0f}' y='{h - 8}' font-size='24' fill='#8A93A6' text-anchor='middle'>{noms[i]}</text>"
    if accole:
        for i, b in enumerate(noms):
            svg += f"<text x='{min(max(i * lb, 14), w - 14):.0f}' y='{h - 8}' font-size='24' fill='#8A93A6' text-anchor='middle'>{b}</text>"
    svg += f"<line x1='0' y1='{h - 34}' x2='{w}' y2='{h - 34}' stroke='#8A93A6' stroke-width='2'/>"
    return f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' style='display:block;margin:0 auto'>{svg}</svg><div class='note' style='text-align:center'>{axe}</div>"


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



S = {}

S[1] = ("dark", rf"""
<img class="perso" src="{LINA}" style="right:-10px;top:-40px;width:200px">
<div class="kicker">{T("Deux lectures à ne pas rater", "Two readings not to miss")}</div>
<h1 style="font-size:72px;max-width:760px">{T("1 chance sur 25 par an : volée <span class='hl'>la 25<sup>e</sup> année</span> ?", "A 1 in 25 chance a year: stolen <span class='hl'>in year 25</span>?")}</h1>
<div style="display:flex;gap:20px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Un taux", "A rate")}</div>
    <div style="font-size:40px;line-height:1.6;margin-top:8px;font-weight:700">\(\dfrac{{1}}{{25}} = {d("0.04")}\)</div>
    <div class="note">{T("chaque année, pas un compte à rebours", "every year, not a countdown")}</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Un graphique", "A chart")}</div>
    <div style="font-size:40px;line-height:1.6;margin-top:8px">▮ ▮ ▮ &nbsp;{T("ou", "or")}&nbsp; ▮▮▮</div>
    <div class="note">{T("barres séparées ou accolées ?", "separate or touching bars?")}</div></div>
</div>
<p class="lead" style="margin-top:34px">{T("Le <b>taux pour 1 000</b> et le bon graphique pour chaque variable.", "The <b>rate per 1,000</b> and the right chart for each variable.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définition · leçon 5", "Definition · lesson 5")}</div>
<h2>{T("Le taux pour 1 000", "The rate per 1,000")}</h2>
<div class="card" style="margin-top:34px;text-align:center;font-size:44px">\(\text{{{T("taux", "rate")}}} = {MIL} \times \dfrac{{\text{{{T("événements", "events")}}}}}{{\text{{{T("effectif exposé", "number exposed")}}}}}\)
<div class="note" style="font-size:27px">{T("lu « pour 1 000 », noté ‰", "read “per 1,000”, written ‰")}</div></div>
<div class="card" style="margin-top:22px"><div style="font-size:31px;line-height:1.45;font-weight:600">{T("1 chance sur 25 par an : \\(1\\,000 \\times \\dfrac{{1}}{{25}} = 40\\) ‰.", "A 1 in 25 chance a year: \\(1{{,}}000 \\times \\dfrac{{1}}{{25}} = 40\\) ‰.")}</div></div>
<p class="lead" style="margin-top:28px">{T("Simplement : sur 1 000 voitures, environ <b>40 vols par an</b>, en moyenne.", "Simply put: out of 1,000 cars, about <b>40 thefts a year</b>, on average.")}</p>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 1 · la 25e année ?", "Worked example 1 · year 25?")}</div>
<h2 style="font-size:54px">{T("Ce que dit vraiment « 1 sur 25 »", "What “1 in 25” really says")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
  <div class="card" style="padding:20px 28px;font-size:31px"><span class="num">1</span> {T("C'est une moyenne sur <b>beaucoup</b> de voitures : 40 sur 1 000, chaque année.", "It is an average over <b>many</b> cars: 40 out of 1,000, every year.")}</div>
  <div class="card" style="padding:20px 28px;font-size:31px"><span class="num">2</span> {T("La 1<sup>re</sup> année est aussi exposée que la 25<sup>e</sup> : même taux.", "Year 1 is as exposed as year 25: same rate.")}</div>
  <div class="card" style="padding:20px 28px;font-size:31px"><span class="num">3</span> {T("Ce n'est <b>pas une date</b> : aucune voiture n'attend son tour.", "It is <b>not a date</b>: no car waits for its turn.")}</div>
</div>
<p class="lead" style="margin-top:26px">{T("Un taux décrit un groupe, pas le calendrier d'une voiture.", "A rate describes a group, not one car's calendar.")}</p>
""")

S[4] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 2 · deux agences", "Worked example 2 · two branches")}</div>
<h2 style="font-size:52px">{T("Qui est le plus exposé&nbsp;?", "Who is more exposed?")}</h2>
<p class="note" style="margin-top:0">{T(f"{ENT} est une entreprise fictive.", f"{ENT} is a fictitious company.")}</p>
<div class="card" style="margin-top:16px;font-size:34px;text-align:center"><div>{T("Nord :", "North:")} \({MIL} \times \dfrac{{18}}{{600}} = 30\) ‰</div><div style="margin-top:22px">{T("Sud :", "South:")} \({MIL} \times \dfrac{{25}}{{{MIL}}} = 25\) ‰</div></div>
<div class="card" style="margin-top:20px;font-size:31px;line-height:1.5">{T("Le Nord a <b>moins de vols</b> (18 contre 25), mais un <b class='hl'>taux plus élevé</b>.", "The North has <b>fewer thefts</b> (18 vs 25), but a <b class='hl'>higher rate</b>.")}
<div class="note">{T("Groupes de tailles différentes : on compare les taux, pas les effectifs bruts.", "Groups of different sizes: compare rates, not raw counts.")}</div></div>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Définition · leçon 6", "Definition · lesson 6")}</div>
<h2 style="font-size:58px">{T("Barres ou histogramme", "Bar chart or histogram")}</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:30px">
  <div class="card" style="padding:22px 30px"><div class="lab">{T("Variable discrète", "Discrete variable")}</div><div style="font-size:31px;line-height:1.45">{T("peu de valeurs (un nombre de sinistres) : <b>diagramme en barres</b>, une barre par valeur, <b>séparées</b>.", "few values (a number of claims): <b>bar chart</b>, one bar per value, <b>separate</b>.")}</div></div>
  <div class="card" style="padding:22px 30px"><div class="lab">{T("Variable continue", "Continuous variable")}</div><div style="font-size:31px;line-height:1.45">{T("une durée, un montant : <b>histogramme</b>, un rectangle par classe [a ; b[, <b>accolés</b>.", "a duration, an amount: <b>histogram</b>, one rectangle per class [a, b[, <b>touching</b>.")}</div></div>
</div>
<p class="lead" style="margin-top:26px">{T("Accolés, car entre deux classes il n'y a aucun trou.", "Touching, because there is no gap between two classes.")}</p>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 3 · sinistres par contrat", "Worked example 3 · claims per policy")}</div>
<h2 style="font-size:52px">{T("100 contrats : 0, 1, 2 ou 3 sinistres", "100 policies: 0, 1, 2 or 3 claims")}</h2>
<div class="card" style="margin-top:24px;background:#0B1526!important;padding:24px">{graphe([60, 25, 10, 5], ["0", "1", "2", "3"], False, axe=T("Nombre de sinistres · effectif", "Number of claims · count"))}</div>
<div class="card" style="margin-top:18px;font-size:31px;line-height:1.5">{T("Entre 1 et 2 sinistres, aucune valeur possible : les barres restent <b>séparées</b>.", "No value between 1 and 2 claims: the bars stay <b>separate</b>.")}
<div class="note">{T("Contrôle : 60 + 25 + 10 + 5 = 100.", "Check: 60 + 25 + 10 + 5 = 100.")}</div></div>
""")

S[7] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 4 · durée des appels", "Worked example 4 · call length")}</div>
<h2 style="font-size:52px">{T("40 appels, classes de 5 minutes", "40 calls, 5-minute classes")}</h2>
<div class="card" style="margin-top:24px;padding:24px">{graphe([12, 20, 8], ["0", "5", "10", "15"], True, coul="#F2B134", axe=T("Durée (min) · effectif", "Length (min) · count"))}</div>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.5">\({cl(0, 5)}\) : 12 · \({cl(5, 10)}\) : 20 · \({cl(10, 15)}\) : 8.<br>{T("Une durée peut valoir 4,9 ou 5 minutes : les rectangles sont <b>accolés</b>.", "A call can last 4.9 or 5 minutes: the rectangles <b>touch</b>.")}
<div class="note">{T("Classes de même largeur : la hauteur peut être l'effectif. Contrôle : 12 + 20 + 8 = 40.", "Equal-width classes: the height can be the count. Check: 12 + 20 + 8 = 40.")}</div></div>
""")

S[8] = ("light", rf"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege(T("1 sur 25 = volée la 25<sup>e</sup> année", "1 in 25 = stolen in year 25"), T("40 ‰ chaque année", "40 ‰ every year"), T("Un taux est une moyenne sur un groupe.", "A rate is an average over a group."))}
{piege(T("18 vols &lt; 25 vols, donc moins exposé", "18 thefts &lt; 25 thefts, so less exposed"), T("30 ‰ &gt; 25 ‰", "30 ‰ &gt; 25 ‰"), T("Comparer des taux, pas des effectifs bruts.", "Compare rates, not raw counts."))}
{piege(T("Barres accolées pour 0, 1, 2, 3", "Touching bars for 0, 1, 2, 3"), T("Barres séparées", "Separate bars"), T("Variable discrète : aucune valeur entre deux barres.", "Discrete variable: no value between two bars."))}
</div>
""")

S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Quatre questions, type examen.", "Four exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
{q(1, T("12 sinistres pour 400 contrats : quel taux pour 1 000 ?", "12 claims for 400 policies: what rate per 1,000?"))}
{q(2, T("1 chance sur 50 par an : quel taux pour 1 000 ?", "A 1 in 50 chance a year: what rate per 1,000?"))}
{q(3, T("Nombre d'enfants par foyer : barres ou histogramme ?", "Number of children per household: bar chart or histogram?"))}
{q(4, T("Montant des sinistres en euros : barres ou histogramme ?", "Claim amounts in euros: bar chart or histogram?"))}
</div>
<p class="lead" style="margin-top:24px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")

S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:14px">
{r(1, "30 ‰", T(r"\(1\,000 \times \dfrac{12}{400} = 30\)", r"\(1{,}000 \times \dfrac{12}{400} = 30\)"))}
{r(2, "20 ‰", T(r"\(1\,000 \times \dfrac{1}{50} = 20\)", r"\(1{,}000 \times \dfrac{1}{50} = 20\)"))}
{r(3, T("Barres séparées", "Separate bars"), T("Variable discrète : 0, 1, 2, 3 enfants…", "Discrete variable: 0, 1, 2, 3 children…"))}
{r(4, T("Histogramme", "Histogram"), T("Variable continue : des classes accolées.", "Continuous variable: touching classes."))}
</div>
<div class="card" style="margin-top:24px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:26px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">{T("Un taux se compare, il ne se compte pas à rebours.<br>Discrète : barres séparées. Continue : accolées.", "A rate is compared, not counted down.<br>Discrete: separate bars. Continuous: touching.")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçons complètes et exercices :", "Full lessons and exercises:")}</b><br>{T("Parcours statistique 5 et 6 · lien en bio", "Statistics path 5 and 6 · link in bio")}</div>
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
1: T(["Une chance sur vingt-cinq d'être volée chaque année. Est-ce que la voiture sera volée la vingt-cinquième année ?",
      "Et sur un graphique, faut-il des barres séparées ou des rectangles accolés ?",
      "Voici le taux pour mille, et le bon graphique pour chaque variable."],
     ["A one in twenty-five chance of being stolen every year. Will the car be stolen in year twenty-five?",
      "And on a chart, should the bars be separate or touching?",
      "Here is the rate per thousand, and the right chart for each variable."]),
2: T(["Définition. Le taux pour mille vaut mille fois le nombre d'événements, divisé par l'effectif exposé.",
      "On le lit pour mille, et on le note avec le signe pour mille.",
      "Une chance sur vingt-cinq par an donne mille fois un vingt-cinquième, soit quarante pour mille.",
      "Plus simplement, sur mille voitures, environ quarante sont volées chaque année, en moyenne."],
     ["Definition. The rate per thousand is one thousand times the number of events, divided by the number exposed.",
      "We read it per thousand, and write it with the per mille sign.",
      "A one in twenty-five chance a year gives one thousand times one twenty-fifth, so forty per thousand.",
      "Simply put, out of a thousand cars, about forty are stolen every year, on average."]),
3: T(["Premier exemple résolu. Que dit vraiment une chance sur vingt-cinq ?",
      "Un. C'est une moyenne sur beaucoup de voitures, quarante sur mille, chaque année.",
      "Deux. La première année est aussi exposée que la vingt-cinquième, avec le même taux.",
      "Trois. Ce n'est pas une date. Aucune voiture n'attend son tour.",
      "Un taux décrit un groupe, pas le calendrier d'une voiture."],
     ["First worked example. What does one in twenty-five really say?",
      "One. It is an average over many cars, forty out of a thousand, every year.",
      "Two. Year one is as exposed as year twenty-five, with the same rate.",
      "Three. It is not a date. No car is waiting for its turn.",
      "A rate describes a group, not the calendar of one car."]),
4: T(["Deuxième exemple, avec Actu-Basics Assurance, une entreprise fictive. Quelle agence est la plus exposée ?",
      "Au Nord, dix-huit vols pour six cents voitures. Mille fois dix-huit sur six cents donne trente pour mille.",
      "Au Sud, vingt-cinq vols pour mille voitures. Mille fois vingt-cinq sur mille donne vingt-cinq pour mille.",
      "Le Nord a moins de vols, mais un taux plus élevé. Avec des groupes de tailles différentes, on compare les taux, pas les effectifs bruts."],
     ["Second example, with Actu-Basics Insurance, a fictitious company. Which branch is more exposed?",
      "In the North, eighteen thefts for six hundred cars. One thousand times eighteen over six hundred gives thirty per thousand.",
      "In the South, twenty-five thefts for a thousand cars. One thousand times twenty-five over a thousand gives twenty-five per thousand.",
      "The North has fewer thefts, but a higher rate. With groups of different sizes, we compare rates, not raw counts."]),
5: T(["Définition. Pour une variable discrète, qui prend peu de valeurs, on trace un diagramme en barres, avec une barre séparée par valeur.",
      "Pour une variable continue, comme une durée ou un montant, on trace un histogramme, avec un rectangle accolé par classe.",
      "Les rectangles sont accolés, car entre deux classes il n'y a aucun trou."],
     ["Definition. For a discrete variable, which takes few values, we draw a bar chart, with one separate bar per value.",
      "For a continuous variable, like a duration or an amount, we draw a histogram, with one touching rectangle per class.",
      "The rectangles touch, because there is no gap between two classes."]),
6: T(["Troisième exemple. Sur cent contrats, on compte zéro, un, deux ou trois sinistres.",
      "Soixante contrats n'ont aucun sinistre, vingt-cinq en ont un, dix en ont deux, et cinq en ont trois.",
      "Entre un et deux sinistres, aucune valeur n'est possible. Les barres restent donc séparées.",
      "Contrôle. Soixante plus vingt-cinq plus dix plus cinq donne bien cent."],
     ["Third example. Out of one hundred policies, we count zero, one, two or three claims.",
      "Sixty policies have no claim, twenty-five have one, ten have two, and five have three.",
      "No value is possible between one and two claims. So the bars stay separate.",
      "Check. Sixty plus twenty-five plus ten plus five does give one hundred."]),
7: T(["Quatrième exemple. On mesure la durée de quarante appels, en classes de cinq minutes.",
      "Douze appels durent de zéro à moins de cinq minutes, vingt de cinq à moins de dix, et huit de dix à moins de quinze.",
      "Une durée peut valoir quatre virgule neuf ou cinq minutes. Les rectangles sont donc accolés.",
      "Les classes ont la même largeur, donc la hauteur peut être l'effectif. Contrôle, douze plus vingt plus huit donne quarante."],
     ["Fourth example. We measure the length of forty calls, in five-minute classes.",
      "Twelve calls last from zero to under five minutes, twenty from five to under ten, and eight from ten to under fifteen.",
      "A call can last four point nine or five minutes. So the rectangles touch.",
      "The classes have the same width, so the height can be the count. Check, twelve plus twenty plus eight gives forty."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, croire qu'une chance sur vingt-cinq veut dire la vingt-cinquième année. C'est quarante pour mille, chaque année.",
      "Deuxième erreur, comparer dix-huit vols et vingt-cinq vols. Il faut comparer trente pour mille et vingt-cinq pour mille.",
      "Troisième erreur, accoler les barres d'une variable discrète. Il n'y a aucune valeur entre deux barres."],
     ["Here are the three common mistakes.",
      "First mistake, thinking one in twenty-five means year twenty-five. It is forty per thousand, every year.",
      "Second mistake, comparing eighteen thefts and twenty-five thefts. Compare thirty per thousand and twenty-five per thousand instead.",
      "Third mistake, making the bars of a discrete variable touch. There is no value between two bars."]),
9: T(["À toi ! Voici quatre questions de type examen.",
      "Un. Douze sinistres pour quatre cents contrats. Quel est le taux pour mille ?",
      "Deux. Une chance sur cinquante par an. Quel est le taux pour mille ?",
      "Trois. Pour le nombre d'enfants par foyer, faut-il des barres ou un histogramme ?",
      "Quatre. Pour le montant des sinistres en euros, faut-il des barres ou un histogramme ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are four exam-style questions.",
      "One. Twelve claims for four hundred policies. What is the rate per thousand?",
      "Two. A one in fifty chance a year. What is the rate per thousand?",
      "Three. For the number of children per household, a bar chart or a histogram?",
      "Four. For claim amounts in euros, a bar chart or a histogram?",
      "Take your time, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. Mille fois douze sur quatre cents donne trente pour mille.",
       "Deux. Mille fois un cinquantième donne vingt pour mille.",
       "Trois. Des barres séparées, car le nombre d'enfants est une variable discrète.",
       "Quatre. Un histogramme, car un montant est une variable continue.",
       "À retenir. Un taux se compare, il ne se compte pas à rebours. Discrète, barres séparées. Continue, rectangles accolés."],
      ["Here are the answers.",
       "One. One thousand times twelve over four hundred gives thirty per thousand.",
       "Two. One thousand times one fiftieth gives twenty per thousand.",
       "Three. Separate bars, because the number of children is a discrete variable.",
       "Four. A histogram, because an amount is a continuous variable.",
       "Remember this. A rate is compared, not counted down. Discrete, separate bars. Continuous, touching rectangles."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
