# Carrousel Actu-Basics FR et EN de rattrapage (31/12/2026, 19 h) : Parcours actuariel 2, « Intérêt simple et intérêt
# composé » (Shorts sortis le 28/12). Source : labs/contenus/actuariat/a1/s01.yaml. Notions : puissances, logarithme
# népérien (vus dans la leçon). Définition formelle d'abord (JG, 29/11). Entreprise fictive (DEC-037).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("PARCOURS ACTUARIEL · LEÇON 2", "ACTUARIAL PATH · LESSON 2")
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



S = {}

S[1] = ("dark", rf"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">{T("Le temps, c'est de l'argent", "Time is money")}</div>
<h1 style="font-size:70px;max-width:720px">{T("1 000 € à 10 % pendant 5 ans : <span class='hl'>1 500 € ou 1 610,51 €</span> ?", "€1,000 at 10% for 5 years: <span class='hl'>€1,500 or €1,610.51</span>?")}</h1>
<div style="display:flex;gap:20px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Intérêt simple", "Simple interest")}</div><div style="font-size:40px;font-weight:700;margin-top:6px">{T("1 500 €", "€1,500")}</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Intérêt composé", "Compound interest")}</div><div style="font-size:40px;font-weight:700;margin-top:6px" class="hl">{T("1 610,51 €", "€1,610.51")}</div></div>
</div>
<p class="lead" style="margin-top:34px">{T("L'écart, ce sont les intérêts gagnés par les intérêts.", "The gap is interest earned on interest.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définitions", "Definitions")}</div>
<h2>{T("Simple ou composé", "Simple or compound")}</h2>
<div class="card" style="margin-top:28px;font-size:30px;line-height:1.5">{T("Un capital \\(C\\) est placé au taux annuel \\(i\\) pendant \\(t\\) années. \\(A_t\\) est sa valeur à la date \\(t\\).", "A capital \\(C\\) is invested at the annual rate \\(i\\) for \\(t\\) years. \\(A_t\\) is its value at time \\(t\\).")}</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:40px"><div class="lab">{T("Simple : les intérêts ne rapportent rien", "Simple: interest earns nothing")}</div>\(A_t = C \times (1 + i \times t)\)</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:40px"><div class="lab">{T("Composé : les intérêts rapportent à leur tour", "Compound: interest earns interest")}</div>\(A_t = C \times (1 + i)^t\)</div>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 1 · les deux calculs", "Worked example 1 · both calculations")}</div>
<h2 style="font-size:54px">{T("1 000 € à 10 % pendant 5 ans", "€1,000 at 10% for 5 years")}</h2>
<div class="card" style="margin-top:26px;text-align:center;font-size:36px">\({n("1 000")} \times (1 + {n("0.10")} \times 5) = {n("1 000")} \times {n("1.5")} = {n("1 500")}{EUR}\)</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:36px">\({n("1 000")} \times {n("1.1")}^5 = {n("1 000")} \times {n("1.61051")} = {n("1 610.51")}{EUR}\)</div>
<div class="card" style="margin-top:18px;font-size:31px;line-height:1.5">{T("Écart : 1 610,51 − 1 500 = <b class='hl'>110,51 €</b>, les intérêts des intérêts.", "Gap: 1,610.51 − 1,500 = <b class='hl'>€110.51</b>, interest on interest.")}</div>
""")

ANS = [("0", "1 000"), ("1", "1 100"), ("2", "1 210"), ("3", "1 331"), ("4", "1 464.10"), ("5", "1 610.51")]
TAB = "".join(rf"<tr><td>{a}</td><td>\({n(b)}\)</td></tr>" for a, b in ANS)

S[4] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 2 · année par année", "Worked example 2 · year by year")}</div>
<h2 style="font-size:54px">{T("Chaque année, × 1,1", "Every year, × 1.1")}</h2>
<table class="xl" style="margin-top:24px;width:100%;font-size:32px;text-align:center">
<tr><th>{T("Année", "Year")}</th><th>{T("Valeur (€)", "Value (€)")}</th></tr>{TAB}</table>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.5">{T("Année 2 : 1 100 × 1,1 = 1 210. Les 100 € d'intérêt de l'année 1 rapportent 10 € à leur tour.", "Year 2: 1,100 × 1.1 = 1,210. The €100 of year-1 interest earns €10 in turn.")}</div>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Définition · actualiser", "Definition · discounting")}</div>
<h2 style="font-size:56px">{T("Reculer dans le temps", "Going back in time")}</h2>
<div class="card" style="margin-top:26px;text-align:center;font-size:42px">\(v = \dfrac{{1}}{{1 + i}} \qquad VA = F \times v^t\)
<div class="note">{T("valeur aujourd'hui d'un montant F payé dans t années", "today's value of an amount F paid in t years")}</div></div>
<div class="card" style="margin-top:20px;font-size:31px;line-height:1.5">{T("Capitaliser multiplie par \\((1 + i)^t\\). Actualiser fait l'inverse : on divise.", "Accumulating multiplies by \\((1 + i)^t\\). Discounting does the reverse: divide.")}</div>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 3 · 10 000 € dans 5 ans", "Worked example 3 · €10,000 in 5 years")}</div>
<h2 style="font-size:52px">{T("Combien placer aujourd'hui, à 4 % ?", "How much to invest today, at 4%?")}</h2>
<div class="card" style="margin-top:24px;text-align:center;font-size:36px">\(v^5 = \dfrac{{1}}{{{n("1.04")}^5}} = {n("0.821927")}\)
<div style="margin-top:16px">\({n("10 000")} \times {n("0.821927")} = {n("8 219.27")}{EUR}\)</div></div>
<div class="card" style="margin-top:18px;font-size:31px;line-height:1.5">{T("Contrôle : 8 219,27 × 1,04⁵ = 10 000 €.", "Check: 8,219.27 × 1.04⁵ = €10,000.")}</div>
""")

S[7] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 4 · le temps de doublement", "Worked example 4 · doubling time")}</div>
<h2 style="font-size:54px">{T("À 5 %, quand le capital double-t-il ?", "At 5%, when does capital double?")}</h2>
<div class="card" style="margin-top:24px;text-align:center;font-size:36px">\({n("1.05")}^t = 2 \iff t \times \ln {n("1.05")} = \ln 2\)
<div style="margin-top:16px">\(t = \dfrac{{\ln 2}}{{\ln {n("1.05")}}} = \dfrac{{{n("0.693147")}}}{{{n("0.048790")}}} = {n("14.21")}\) {T("ans", "years")}</div></div>
<div class="card" style="margin-top:18px;font-size:31px;line-height:1.5">{T("Le capital de départ a disparu du calcul : le doublement ne dépend que du taux. Une boule de neige qui grossit d'elle-même.", "The starting capital has vanished from the calculation: doubling depends only on the rate. A snowball that grows by itself.")}</div>
""")

S[8] = ("light", rf"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege(r"\(C \times (1 + i \times t)\) " + T("pour du composé", "for compound"), r"\(C \times (1 + i)^t\)", T("En composé, le taux s'applique au capital déjà grossi.", "With compound interest, the rate applies to the grown capital."))}
{piege(T("Actualiser : × (1 + i)ᵗ", "Discounting: × (1 + i)ᵗ"), T("Actualiser : × vᵗ, on divise", "Discounting: × vᵗ, divide"), T("Le montant d'aujourd'hui est plus petit.", "Today's amount is smaller."))}
{piege(T("Le doublement dépend du capital", "Doubling depends on capital"), T("Il ne dépend que du taux", "It depends only on the rate"), T("C disparaît : (1 + i)ᵗ = 2.", "C cancels out: (1 + i)ᵗ = 2."))}
</div>
""")

S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Trois questions, type examen.", "Three exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
{q(1, T("2 000 € à 5 % pendant 2 ans, intérêt composé : valeur finale ?", "€2,000 at 5% for 2 years, compound: final value?"))}
{q(2, T("Même placement, intérêt simple : valeur finale ?", "Same investment, simple interest: final value?"))}
{q(3, T("1 210 € payés dans 2 ans, à 10 % : valeur aujourd'hui ?", "€1,210 paid in 2 years, at 10%: value today?"))}
</div>
<p class="lead" style="margin-top:24px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")

S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:14px">
{r(1, T("2 205 €", "€2,205"), rf"\({n('2 000')} \times {n('1.05')}^2 = {n('2 000')} \times {n('1.1025')} = {n('2 205')}\)")}
{r(2, T("2 200 €", "€2,200"), rf"\({n('2 000')} \times (1 + {n('0.05')} \times 2) = {n('2 200')}\)")}
{r(3, T("1 000 €", "€1,000"), rf"\({n('1 210')} \div {n('1.1')}^2 = {n('1 210')} \div {n('1.21')} = {n('1 000')}\)")}
</div>
<div class="card" style="margin-top:24px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:26px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">{T("Capitaliser : × (1 + i)ᵗ. Actualiser : × vᵗ.<br>Le doublement ne dépend que du taux.", "Accumulate: × (1 + i)ᵗ. Discount: × vᵗ.<br>Doubling depends only on the rate.")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçon complète et exercices :", "Full lesson and exercises:")}</b><br>{T("Parcours actuariel 2 · lien en bio", "Actuarial path 2 · link in bio")}</div>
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
1: T(["Mille euros placés à dix pour cent pendant cinq ans. Obtient-on mille cinq cents euros, ou mille six cent dix euros et cinquante et un centimes ?",
      "Avec l'intérêt simple, mille cinq cents. Avec l'intérêt composé, mille six cent dix virgule cinquante et un.",
      "L'écart, ce sont les intérêts gagnés par les intérêts."],
     ["One thousand euros invested at ten percent for five years. Do we get one thousand five hundred euros, or one thousand six hundred and ten euros fifty-one?",
      "With simple interest, one thousand five hundred. With compound interest, one thousand six hundred and ten point five one.",
      "The gap is interest earned on interest."]),
2: T(["Définitions. Un capital C est placé au taux annuel i pendant t années. A t est sa valeur à la date t.",
      "Avec l'intérêt simple, les intérêts ne rapportent rien. A t vaut C fois un plus i fois t.",
      "Avec l'intérêt composé, les intérêts rapportent à leur tour. A t vaut C fois un plus i, puissance t."],
     ["Definitions. A capital C is invested at the annual rate i for t years. A t is its value at time t.",
      "With simple interest, interest earns nothing. A t equals C times one plus i times t.",
      "With compound interest, interest earns interest in turn. A t equals C times one plus i, to the power t."]),
3: T(["Premier exemple, les deux calculs.",
      "En simple, mille fois un plus zéro virgule dix fois cinq, soit mille fois un virgule cinq, donne mille cinq cents euros.",
      "En composé, mille fois un virgule un puissance cinq, soit mille fois un virgule six cent dix mille cinq cent dix, donne mille six cent dix virgule cinquante et un euros.",
      "L'écart vaut cent dix euros et cinquante et un centimes. Ce sont les intérêts des intérêts."],
     ["First example, both calculations.",
      "With simple interest, one thousand times one plus zero point one times five, so one thousand times one point five, gives one thousand five hundred euros.",
      "With compound interest, one thousand times one point one to the power five, so one thousand times one point six one zero five one, gives one thousand six hundred and ten point five one euros.",
      "The gap is one hundred and ten euros fifty-one. That is interest on interest."]),
4: T(["Deuxième exemple, année par année. Chaque année, on multiplie par un virgule un.",
      "Mille, puis mille cent, puis mille deux cent dix, puis mille trois cent trente et un.",
      "Ensuite mille quatre cent soixante-quatre virgule dix, et enfin mille six cent dix virgule cinquante et un.",
      "En année deux, mille cent fois un virgule un donne mille deux cent dix. Les cent euros d'intérêt de l'année un rapportent dix euros à leur tour."],
     ["Second example, year by year. Every year, we multiply by one point one.",
      "One thousand, then one thousand one hundred, then one thousand two hundred and ten, then one thousand three hundred and thirty-one.",
      "Then one thousand four hundred and sixty-four point one, and finally one thousand six hundred and ten point five one.",
      "In year two, one thousand one hundred times one point one gives one thousand two hundred and ten. The hundred euros of year one interest earn ten euros in turn."]),
5: T(["Définition. Actualiser, c'est reculer dans le temps.",
      "Le facteur d'actualisation v vaut un divisé par un plus i.",
      "La valeur aujourd'hui d'un montant F payé dans t années vaut F fois v puissance t.",
      "Capitaliser multiplie par un plus i puissance t. Actualiser fait l'inverse, on divise."],
     ["Definition. Discounting means going back in time.",
      "The discount factor v equals one divided by one plus i.",
      "Today's value of an amount F paid in t years is F times v to the power t.",
      "Accumulating multiplies by one plus i to the power t. Discounting does the reverse, we divide."]),
6: T(["Troisième exemple. On veut dix mille euros dans cinq ans, à quatre pour cent. Combien placer aujourd'hui ?",
      "V puissance cinq vaut un divisé par un virgule zéro quatre puissance cinq, soit zéro virgule huit deux un neuf deux sept.",
      "Dix mille fois zéro virgule huit deux un neuf deux sept donne huit mille deux cent dix-neuf virgule vingt-sept euros.",
      "Contrôle. Huit mille deux cent dix-neuf virgule vingt-sept fois un virgule zéro quatre puissance cinq redonne dix mille euros."],
     ["Third example. We want ten thousand euros in five years, at four percent. How much should we invest today?",
      "V to the power five is one divided by one point zero four to the power five, so zero point eight two one nine two seven.",
      "Ten thousand times zero point eight two one nine two seven gives eight thousand two hundred and nineteen point two seven euros.",
      "Check. Eight thousand two hundred and nineteen point two seven times one point zero four to the power five gives back ten thousand euros."]),
7: T(["Quatrième exemple. À cinq pour cent, au bout de combien de temps le capital double-t-il ?",
      "On cherche t tel que un virgule zéro cinq puissance t égale deux. On prend le logarithme, t fois logarithme de un virgule zéro cinq égale logarithme de deux.",
      "T vaut zéro virgule six neuf trois, divisé par zéro virgule zéro quatre huit huit, soit quatorze virgule vingt et un ans.",
      "Le capital de départ a disparu du calcul. Le doublement ne dépend que du taux, comme une boule de neige qui grossit d'elle-même."],
     ["Fourth example. At five percent, how long does it take for capital to double?",
      "We look for t such that one point zero five to the power t equals two. Taking the logarithm, t times the log of one point zero five equals the log of two.",
      "T equals zero point six nine three, divided by zero point zero four eight eight, so fourteen point two one years.",
      "The starting capital has vanished from the calculation. Doubling depends only on the rate, like a snowball that grows by itself."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, utiliser la formule simple pour un placement composé. En composé, le taux s'applique au capital déjà grossi.",
      "Deuxième erreur, multiplier par un plus i puissance t pour actualiser. On multiplie par v puissance t, donc on divise.",
      "Troisième erreur, croire que le temps de doublement dépend du capital. Il ne dépend que du taux."],
     ["Here are the three common mistakes.",
      "First mistake, using the simple formula for a compound investment. With compound interest, the rate applies to the grown capital.",
      "Second mistake, multiplying by one plus i to the power t to discount. We multiply by v to the power t, so we divide.",
      "Third mistake, thinking the doubling time depends on the capital. It depends only on the rate."]),
9: T(["À toi ! Voici trois questions de type examen.",
      "Un. Deux mille euros à cinq pour cent pendant deux ans, en intérêt composé. Quelle est la valeur finale ?",
      "Deux. Le même placement, en intérêt simple. Quelle est la valeur finale ?",
      "Trois. Mille deux cent dix euros payés dans deux ans, à dix pour cent. Quelle est leur valeur aujourd'hui ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are three exam-style questions.",
      "One. Two thousand euros at five percent for two years, with compound interest. What is the final value?",
      "Two. The same investment, with simple interest. What is the final value?",
      "Three. One thousand two hundred and ten euros paid in two years, at ten percent. What is their value today?",
      "Take your time, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. Deux mille fois un virgule zéro cinq au carré, soit deux mille fois un virgule un zéro deux cinq, donne deux mille deux cent cinq euros.",
       "Deux. Deux mille fois un plus zéro virgule zéro cinq fois deux donne deux mille deux cents euros.",
       "Trois. Mille deux cent dix divisé par un virgule vingt et un donne mille euros.",
       "À retenir. Capitaliser, c'est multiplier par un plus i puissance t. Actualiser, c'est multiplier par v puissance t."],
      ["Here are the answers.",
       "One. Two thousand times one point zero five squared, so two thousand times one point one zero two five, gives two thousand two hundred and five euros.",
       "Two. Two thousand times one plus zero point zero five times two gives two thousand two hundred euros.",
       "Three. One thousand two hundred and ten divided by one point two one gives one thousand euros.",
       "Remember this. Accumulating means multiplying by one plus i to the power t. Discounting means multiplying by v to the power t."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
