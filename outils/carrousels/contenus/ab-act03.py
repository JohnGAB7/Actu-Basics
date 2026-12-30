# Carrousel Actu-Basics FR et EN de rattrapage (01/01/2027, 19 h) : Parcours actuariel 3, « Annuités certaines »
# (Shorts sortis le 29/12). Source : labs/contenus/actuariat/a1/s01.yaml (sections 4 à 6). Notions : capitalisation et
# actualisation (Parcours actuariel 2). Définition formelle d'abord (JG, 29/11). Entreprise fictive (DEC-037).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("PARCOURS ACTUARIEL · LEÇON 3", "ACTUARIAL PATH · LESSON 3")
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



AN = r"a_{\overline{n}|}"
AD = r"\ddot{a}_{\overline{n}|}"
SN = r"s_{\overline{n}|}"

S = {}

S[1] = ("dark", rf"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">{T("Des paiements réguliers", "Regular payments")}</div>
<h1 style="font-size:70px;max-width:720px">{T("100 € par an pendant 3 ans : <span class='hl'>300 € aujourd'hui</span> ?", "€100 a year for 3 years: <span class='hl'>worth €300 today</span>?")}</h1>
<div style="display:flex;gap:20px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Somme brute", "Raw total")}</div><div style="font-size:40px;font-weight:700;margin-top:6px">{T("300 €", "€300")}</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Valeur à 5 %", "Value at 5%")}</div><div style="font-size:40px;font-weight:700;margin-top:6px" class="hl">{T("272,32 €", "€272.32")}</div></div>
</div>
<p class="lead" style="margin-top:34px">{T("Chaque paiement futur s'actualise à sa propre date.", "Each future payment is discounted from its own date.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définition · annuité immédiate", "Definition · annuity-immediate")}</div>
<h2 style="font-size:54px">{T("Une annuité certaine", "An annuity certain")}</h2>
<div class="card" style="margin-top:24px;font-size:30px;line-height:1.5">{T("Des paiements de 1, <b>certains</b> (sans condition de survie), aux dates 1, 2, …, n : en <b>fin</b> d'année.", "Payments of 1, <b>certain</b> (no survival condition), at times 1, 2, …, n: at the <b>end</b> of each year.")}</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:42px">\({AN} = v + v^2 + \dots + v^n = \dfrac{{1 - v^n}}{{i}}\)
<div class="note">{T("valeur à la date 0, avec v = 1 / (1 + i) (leçon 2)", "value at time 0, with v = 1 / (1 + i) (lesson 2)")}</div></div>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.5">{T("Pour une rente de R € par an : valeur = R × ", "For R per year: value = R × ")}\({AN}\).</div>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("Démonstration · d'où vient la formule", "Proof · where the formula comes from")}</div>
<h2 style="font-size:52px">{T("Une somme qui se replie", "A sum that folds up")}</h2>
<div class="card" style="margin-top:22px;font-size:33px;line-height:1.9;text-align:center">
\(S = v + v^2 + \dots + v^n\)<br>
\((1 + i) \times S = 1 + v + \dots + v^{{n-1}}\)<br>
<span class="note" style="font-size:24px">{T("car (1 + i) × v = 1 : chaque puissance de v perd un degré", "because (1 + i) × v = 1: each power of v drops by one")}</span><br>
\((1 + i) \times S - S = 1 - v^n\)<br>
\(i \times S = 1 - v^n \;\Rightarrow\; S = \dfrac{{1 - v^n}}{{i}}\)</div>
<p class="lead" style="margin-top:20px">{T("Tous les termes du milieu s'annulent.", "All the middle terms cancel out.")}</p>
""")

S[4] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 1 · terme par terme", "Worked example 1 · term by term")}</div>
<h2 style="font-size:52px">{T("100 € par an, 3 ans, à 5 %", "€100 a year, 3 years, at 5%")}</h2>
<table class="xl" style="margin-top:22px;width:100%;font-size:30px;text-align:center">
<tr><th>{T("Date", "Time")}</th><th>\(v^t\)</th><th>{T("Valeur (€)", "Value (€)")}</th></tr>
<tr><td>1</td><td>\({n("0.952381")}\)</td><td>\({n("95.24")}\)</td></tr>
<tr><td>2</td><td>\({n("0.907029")}\)</td><td>\({n("90.70")}\)</td></tr>
<tr><td>3</td><td>\({n("0.863838")}\)</td><td>\({n("86.38")}\)</td></tr></table>
<div class="card" style="margin-top:16px;text-align:center;font-size:32px">\({n("95.24")} + {n("90.70")} + {n("86.38")} = {n("272.32")}{EUR}\)</div>
<div class="card" style="margin-top:14px;text-align:center;font-size:30px">{T("Contrôle :", "Check:")} \(100 \times \dfrac{{1 - {n("0.863838")}}}{{{n("0.05")}}} = 100 \times {n("2.72325")} = {n("272.32")}\)</div>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Définition · annuité due · exemple 2", "Definition · annuity-due · example 2")}</div>
<h2 style="font-size:52px">{T("Payer en début d'année", "Paying at the start of the year")}</h2>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.5">{T("Mêmes n paiements, aux dates 0, 1, …, n − 1 : chacun arrive <b>un an plus tôt</b>, donc vaut \\(1 + i\\) fois plus.", "Same n payments, at times 0, 1, …, n − 1: each arrives <b>one year earlier</b>, so is worth \\(1 + i\\) times more.")}</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:42px">\({AD} = (1 + i) \times {AN}\)</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:31px;line-height:1.7">\({n("272.32")} \times {n("1.05")} = {n("285.94")}{EUR}\)<br>
<span class="note" style="font-size:25px">{T("Contrôle : 100 + 95,24 + 90,70 = 285,94", "Check: 100 + 95.24 + 90.70 = 285.94")}</span></div>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 3 · valeur accumulée", "Worked example 3 · accumulated value")}</div>
<h2 style="font-size:52px">{T("Combien à la date 3 ?", "How much at time 3?")}</h2>
<div class="card" style="margin-top:22px;text-align:center;font-size:42px">\({SN} = (1 + i)^n \times {AN}\)
<div class="note">{T("valeur à la date n, et non à la date 0", "value at time n, not at time 0")}</div></div>
<div class="card" style="margin-top:18px;text-align:center;font-size:31px;line-height:1.8">\(100 \times {n("1.05")}^2 + 100 \times {n("1.05")} + 100\)<br>\(= {n("110.25")} + 105 + 100 = {n("315.25")}{EUR}\)</div>
<div class="card" style="margin-top:16px;font-size:29px">{T("Contrôle : 272,32 × 1,05³ = 315,25 €.", "Check: 272.32 × 1.05³ = €315.25.")}</div>
""")

S[7] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 4 · une indemnité en 5 versements", "Worked example 4 · a claim paid in 5 instalments")}</div>
<h2 style="font-size:46px">{T(ENT + " doit 10 000 € : 5 versements égaux en fin d'année, à 4 %", ENT + " owes €10,000: 5 equal end-of-year payments, at 4%")}</h2>
<p class="note" style="margin-top:0">{T("Actu-Basics Assurance est une entreprise fictive.", "Actu-Basics Insurance is a fictitious company.")}</p>
<div class="card" style="margin-top:14px;text-align:center;font-size:34px;line-height:1.8">\(a_{{\overline{{5}}|}} = \dfrac{{1 - {n("1.04")}^{{-5}}}}{{{n("0.04")}}} = \dfrac{{1 - {n("0.821927")}}}{{{n("0.04")}}} = {n("4.451822")}\)<br>
\(R = \dfrac{{{n("10 000")}}}{{{n("4.451822")}}} = {n("2 246.27")}{EUR}\)</div>
<div class="card" style="margin-top:16px;font-size:29px">{T("La valeur aujourd'hui des 5 versements égale bien la dette.", "The present value of the 5 payments equals the debt.")}</div>
""")

S[8] = ("light", rf"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege(T("3 × 100 € = 300 € aujourd'hui", "3 × €100 = €300 today"), T("Actualiser chaque paiement : 272,32 €", "Discount each payment: €272.32"), T("Un euro futur vaut moins qu'un euro aujourd'hui.", "A future euro is worth less than one today."))}
{piege(T("Début d'année : formule de \\(", "Start of year: formula for \\(") + AN + r"\)", r"\(" + AD + r" = (1 + i) \times " + AN + r"\)", T("Chaque paiement arrive un an plus tôt.", "Each payment arrives one year earlier."))}
{piege(r"\(" + SN + T(r"\) à la date 0", r"\) at time 0"), r"\(" + SN + T(r"\) à la date n", r"\) at time n"), T("Toujours dire à quelle date on évalue.", "Always state the valuation date."))}
</div>
""")

S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Trois questions, type examen.", "Three exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
{q(1, T("À 10 %, combien vaut \\(a_{\\overline{2}|}\\) ?", "At 10%, what is \\(a_{\\overline{2}|}\\)?"))}
{q(2, T("2 paiements de 1 000 € en début d'année, à 10 % : valeur aujourd'hui ?", "2 payments of €1,000 at the start of each year, at 10%: value today?"))}
{q(3, T("2 paiements de 1 000 € en fin d'année, à 10 % : valeur à la date 2 ?", "2 payments of €1,000 at the end of each year, at 10%: value at time 2?"))}
</div>
<p class="lead" style="margin-top:24px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")

S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:14px">
{r(1, n("1.7355").replace("{,}", ","), rf"\({n('0.909091')} + {n('0.826446')} = {n('1.735537')}\)")}
{r(2, T("1 909,09 €", "€1,909.09"), rf"\({n('1 000')} + {n('1 000')} \times {n('0.909091')} = {n('1 909.09')}\)")}
{r(3, T("2 100 €", "€2,100"), rf"\({n('1 000')} \times {n('1.1')} + {n('1 000')} = {n('2 100')}\)")}
</div>
<div class="card" style="margin-top:24px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:26px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:31px;line-height:1.45;margin-top:10px;font-weight:700">\({AN} = \dfrac{{1 - v^n}}{{i}} \quad {AD} = (1 + i) \times {AN}\)<br>{T("Et toujours la date d'évaluation.", "And always the valuation date.")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçon complète et exercices :", "Full lesson and exercises:")}</b><br>{T("Parcours actuariel 3 · lien en bio", "Actuarial path 3 · link in bio")}</div>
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
1: T(["Cent euros par an pendant trois ans. Est-ce que cela vaut trois cents euros aujourd'hui ?",
      "À cinq pour cent, non. Cela vaut deux cent soixante-douze euros et trente-deux centimes.",
      "Chaque paiement futur s'actualise à sa propre date."],
     ["One hundred euros a year for three years. Is that worth three hundred euros today?",
      "At five percent, no. It is worth two hundred and seventy-two euros thirty-two.",
      "Each future payment is discounted from its own date."]),
2: T(["Définition. Une annuité certaine immédiate verse un euro à chaque fin d'année, aux dates un, deux, jusqu'à n.",
      "Les paiements sont certains, ils ne dépendent d'aucune condition de survie.",
      "Sa valeur à la date zéro se note a angle n. Elle vaut v plus v au carré, et ainsi de suite jusqu'à v puissance n.",
      "Cette somme vaut un moins v puissance n, divisé par i. Rappel de la leçon deux, v vaut un divisé par un plus i.",
      "Pour une rente de R euros par an, on multiplie par R."],
     ["Definition. An annuity-immediate certain pays one euro at the end of each year, at times one, two, up to n.",
      "The payments are certain, they do not depend on any survival condition.",
      "Its value at time zero is written a angle n. It equals v plus v squared, and so on up to v to the power n.",
      "This sum equals one minus v to the power n, divided by i. Recall from lesson two that v equals one divided by one plus i.",
      "For an annuity of R euros a year, we multiply by R."]),
3: T(["Démonstration. D'où vient cette formule ?",
      "On appelle S la somme v plus v au carré, jusqu'à v puissance n.",
      "On multiplie S par un plus i. Comme un plus i fois v vaut un, chaque puissance de v perd un degré. On obtient un plus v, jusqu'à v puissance n moins un.",
      "On soustrait S. Tous les termes du milieu s'annulent, et il reste un moins v puissance n.",
      "Donc i fois S égale un moins v puissance n, et S égale un moins v puissance n, divisé par i."],
     ["Proof. Where does this formula come from?",
      "Call S the sum v plus v squared, up to v to the power n.",
      "Multiply S by one plus i. Since one plus i times v equals one, each power of v drops by one. We get one plus v, up to v to the power n minus one.",
      "Now subtract S. All the middle terms cancel out, leaving one minus v to the power n.",
      "So i times S equals one minus v to the power n, and S equals one minus v to the power n, divided by i."]),
4: T(["Premier exemple. Cent euros par an pendant trois ans, à cinq pour cent.",
      "Le paiement de la date un vaut quatre-vingt-quinze virgule vingt-quatre euros aujourd'hui.",
      "Celui de la date deux vaut quatre-vingt-dix virgule soixante-dix, et celui de la date trois, quatre-vingt-six virgule trente-huit.",
      "La somme donne deux cent soixante-douze virgule trente-deux euros.",
      "Contrôle avec la formule. Cent fois un moins zéro virgule huit six trois huit, divisé par zéro virgule zéro cinq, donne le même résultat."],
     ["First example. One hundred euros a year for three years, at five percent.",
      "The payment at time one is worth ninety-five point two four euros today.",
      "The one at time two is worth ninety point seven zero, and the one at time three, eighty-six point three eight.",
      "The total is two hundred and seventy-two point three two euros.",
      "Check with the formula. One hundred times one minus zero point eight six three eight, divided by zero point zero five, gives the same result."]),
5: T(["Définition de l'annuité due. Les mêmes paiements arrivent en début d'année, aux dates zéro, un, jusqu'à n moins un.",
      "Chaque paiement arrive un an plus tôt, donc vaut un plus i fois plus.",
      "La valeur de l'annuité due est donc un plus i, fois a angle n.",
      "Deuxième exemple. Deux cent soixante-douze virgule trente-deux fois un virgule zéro cinq donne deux cent quatre-vingt-cinq virgule quatre-vingt-quatorze euros.",
      "Contrôle. Cent, plus quatre-vingt-quinze virgule vingt-quatre, plus quatre-vingt-dix virgule soixante-dix, donne bien la même valeur."],
     ["Definition of the annuity-due. The same payments arrive at the start of each year, at times zero, one, up to n minus one.",
      "Each payment arrives one year earlier, so it is worth one plus i times more.",
      "The value of the annuity-due is therefore one plus i, times a angle n.",
      "Second example. Two hundred and seventy-two point three two times one point zero five gives two hundred and eighty-five point nine four euros.",
      "Check. One hundred, plus ninety-five point two four, plus ninety point seven zero, gives the same value."]),
6: T(["Troisième exemple, la valeur accumulée. Combien aurons-nous à la date trois ?",
      "La valeur accumulée s angle n vaut un plus i puissance n, fois a angle n. Elle se rapporte à la date n, et non à la date zéro.",
      "Le premier paiement grandit deux ans, le deuxième un an, et le dernier ne grandit pas.",
      "Cent dix virgule vingt-cinq, plus cent cinq, plus cent, donne trois cent quinze virgule vingt-cinq euros."],
     ["Third example, the accumulated value. How much will we have at time three?",
      "The accumulated value s angle n equals one plus i to the power n, times a angle n. It refers to time n, not time zero.",
      "The first payment grows for two years, the second for one year, and the last one does not grow.",
      "One hundred and ten point two five, plus one hundred and five, plus one hundred, gives three hundred and fifteen point two five euros."]),
7: T(["Quatrième exemple, avec Actu-Basics Assurance, une entreprise fictive.",
      "Elle doit dix mille euros d'indemnité, versés en cinq paiements égaux en fin d'année, à quatre pour cent.",
      "A angle cinq vaut un moins zéro virgule huit deux un neuf, divisé par zéro virgule zéro quatre, soit quatre virgule quatre cinq un huit.",
      "Chaque versement vaut dix mille divisé par quatre virgule quatre cinq un huit, soit deux mille deux cent quarante-six virgule vingt-sept euros.",
      "La valeur aujourd'hui des cinq versements égale bien la dette."],
     ["Fourth example, with Actu-Basics Insurance, a fictitious company.",
      "It owes a ten thousand euro claim, paid in five equal payments at the end of each year, at four percent.",
      "A angle five equals one minus zero point eight two one nine, divided by zero point zero four, so four point four five one eight.",
      "Each payment is ten thousand divided by four point four five one eight, so two thousand two hundred and forty-six point two seven euros.",
      "The present value of the five payments equals the debt."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, additionner les paiements sans les actualiser. Un euro futur vaut moins qu'un euro aujourd'hui.",
      "Deuxième erreur, utiliser la formule de l'annuité immédiate pour des paiements en début d'année. Il faut multiplier par un plus i.",
      "Troisième erreur, prendre la valeur accumulée pour une valeur à la date zéro. Dis toujours à quelle date tu évalues."],
     ["Here are the three common mistakes.",
      "First mistake, adding the payments without discounting them. A future euro is worth less than one today.",
      "Second mistake, using the annuity-immediate formula for payments at the start of the year. You must multiply by one plus i.",
      "Third mistake, treating the accumulated value as a value at time zero. Always state the valuation date."]),
9: T(["À toi ! Voici trois questions de type examen.",
      "Un. À dix pour cent, combien vaut a angle deux ?",
      "Deux. Deux paiements de mille euros en début d'année, à dix pour cent. Quelle est leur valeur aujourd'hui ?",
      "Trois. Deux paiements de mille euros en fin d'année, à dix pour cent. Quelle est leur valeur à la date deux ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are three exam-style questions.",
      "One. At ten percent, what is a angle two?",
      "Two. Two payments of one thousand euros at the start of each year, at ten percent. What is their value today?",
      "Three. Two payments of one thousand euros at the end of each year, at ten percent. What is their value at time two?",
      "Take your time, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. Zéro virgule neuf zéro neuf, plus zéro virgule huit deux six, donne un virgule sept trois cinq cinq.",
       "Deux. Mille, plus mille fois zéro virgule neuf zéro neuf, donne mille neuf cent neuf euros et neuf centimes.",
       "Trois. Mille fois un virgule un, plus mille, donne deux mille cent euros.",
       "À retenir. A angle n vaut un moins v puissance n, divisé par i. Et dis toujours la date d'évaluation."],
      ["Here are the answers.",
       "One. Zero point nine zero nine, plus zero point eight two six, gives one point seven three five five.",
       "Two. One thousand, plus one thousand times zero point nine zero nine, gives one thousand nine hundred and nine euros and nine cents.",
       "Three. One thousand times one point one, plus one thousand, gives two thousand one hundred euros.",
       "Remember this. A angle n equals one minus v to the power n, divided by i. And always state the valuation date."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
