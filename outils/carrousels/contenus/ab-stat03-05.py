# Carrousel Actu-Basics FR et EN du 01/01/2027, qui couvre les deux Shorts du jour (rythme fixé par JG le 29/12) :
# « biais et bruit » (Parcours statistique 3, « Observer et mesurer ») et « l'axe qui ne part pas de zéro »
# (Parcours statistique 5, « Pourcentages, graphiques et hasard »). Notions utilisées : leçons 1 à 5 seulement
# (moyenne, pourcentage d'évolution). Définition formelle d'abord, puis l'image intuitive (JG, 29/11).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("STATISTIQUE · LEÇONS 3 ET 5", "STATISTICS · LESSONS 3 AND 5")
EXO = 9
LINA = f"file://{PERSOS}/lina-reflechie.png"
LOGO = f"file://{MARQUE}/{'logo-dark.png' if FR else 'logo-dark-en.png'}"


def barres(vals, bas, haut, w=260, h=230, noms=("2024", "2025")):
    lb = w / 5; svg = ""
    for i, v in enumerate(vals):
        hh = (v - bas) / (haut - bas) * (h - 34); x = lb * (1 + 2 * i)
        svg += f"<rect x='{x:.0f}' y='{h - 28 - hh:.0f}' width='{lb:.0f}' height='{hh:.0f}' rx='4' fill='#3BA3F5'/>"
        svg += f"<text x='{x + lb / 2:.0f}' y='{h - 6}' font-size='19' fill='#8A93A6' text-anchor='middle'>{noms[i]}</text>"
    svg += f"<line x1='0' y1='{h - 28}' x2='{w}' y2='{h - 28}' stroke='#8A93A6' stroke-width='2'/>"
    svg += f"<text x='4' y='{h - 34}' font-size='19' fill='#F2B134'>{bas}</text>"
    return f"<svg viewBox='0 0 {w} {h}' width='{w}' height='{h}'>{svg}</svg>"


def cible(points, titre, note):
    pts = "".join(f"<circle cx='{x}' cy='{y}' r='9' fill='#F2B134' stroke='#0B1526' stroke-width='2'/>" for x, y in points)
    svg = ("<svg viewBox='0 0 200 200' width='200' height='200'>"
           "<circle cx='100' cy='100' r='90' fill='none' stroke='#3BA3F5' stroke-width='3'/>"
           "<circle cx='100' cy='100' r='58' fill='none' stroke='#3BA3F5' stroke-width='3'/>"
           "<circle cx='100' cy='100' r='24' fill='#3BA3F5' opacity='.35'/>" + pts + "</svg>")
    return rf"""<div class="card" style="flex:1;text-align:center;padding:22px">{svg}
<div style="font-weight:800;font-size:31px;margin-top:8px">{titre}</div><div class="note" style="font-size:25px">{note}</div></div>"""


S = {}

S[1] = ("dark", rf"""
<img class="perso" src="{LINA}" style="right:-10px;top:-40px;width:200px">
<div class="kicker">{T("Deux pièges des chiffres", "Two number traps")}</div>
<h1 style="font-size:78px">{T("Une balance <span class='hl'>régulière</span>… et fausse. Un graphique <span class='hl'>exact</span>… et trompeur.", "A <span class='hl'>steady</span> scale… that is wrong. An <span class='hl'>exact</span> chart… that misleads.")}</h1>
<div style="display:flex;gap:20px;margin-top:44px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("5 pesées · vraie masse 60 kg", "5 weighings · true mass 60 kg")}</div>
    <div style="font-size:34px;line-height:1.45;margin-top:10px">{T("62,3 · 61,8 · 62,1<br>61,9 · 61,9", "62.3 · 61.8 · 62.1<br>61.9 · 61.9")}</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("480 puis 492 sinistres", "480 then 492 claims")}</div>
    {barres([480, 492], 476, 494, w=230, h=170)}</div>
</div>
<p class="lead" style="margin-top:34px">{T("Deux idées pour ne plus se faire avoir : <b>biais et bruit</b>, puis l'<b>axe tronqué</b>.", "Two ideas so you're never fooled again: <b>bias and noise</b>, then the <b>truncated axis</b>.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définition · leçon 3", "Definition · lesson 3")}</div>
<h2>{T("Toute mesure a trois morceaux.", "Every measurement has three pieces.")}</h2>
<div class="card" style="margin-top:34px;text-align:center;font-size:46px">\(x_i = v + b + e_i\)
<div class="note" style="font-size:27px">{T("mesure n° i = vraie valeur + biais + bruit", "measurement no. i = true value + bias + noise")}</div></div>
<div class="card" style="margin-top:20px"><div class="lab">{T("Bruit · erreur aléatoire", "Noise · random error")} \(e_i\)</div>
<div style="font-size:31px;line-height:1.4;margin-top:8px;font-weight:600">{T("Change d'une mesure à l'autre, tantôt +, tantôt −.", "Changes from one measurement to the next, sometimes +, sometimes −.")}</div></div>
<div class="card" style="margin-top:18px"><div class="lab">{T("Biais · erreur systématique", "Bias · systematic error")} \(b\)</div>
<div style="font-size:31px;line-height:1.4;margin-top:8px;font-weight:600">{T("Toujours dans le même sens, de la même taille.", "Always in the same direction, with the same size.")}</div></div>
<p class="note" style="margin-top:16px">{T("Erreur de mesure = valeur mesurée − vraie valeur.", "Measurement error = measured value − true value.")}</p>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("L'image à retenir", "The picture to remember")}</div>
<h2>{T("Une cible et des fléchettes.", "A target and darts.")}</h2>
<div style="display:flex;gap:18px;margin-top:40px">
{cible([(150, 62), (162, 74), (146, 80), (158, 58)], T("Biais", "Bias"), T("groupées, mais à côté", "grouped, but off target"))}
{cible([(60, 70), (138, 66), (88, 146), (130, 132)], T("Bruit", "Noise"), T("autour du centre, dispersées", "around the centre, scattered"))}
</div>
<p class="lead" style="margin-top:34px">{T("Une balance <b>fiable</b> mesure pareil deux fois. Elle n'est <b>valide</b> que si elle vise le centre.", "A <b>reliable</b> scale measures the same twice. It is only <b>valid</b> if it aims at the centre.")}</p>
""")

S[4] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 1 · les pesées d'Awa", "Worked example 1 · Awa's weighings")}</div>
<h2 style="font-size:56px">{T("Vraie masse : 60 kg. Où est l'erreur ?", "True mass: 60 kg. Where is the error?")}</h2>
<div class="card" style="margin-top:30px;font-size:36px;text-align:center">\(\bar x = \dfrac{{{d("62.3")} + {d("61.8")} + {d("62.1")} + {d("61.9")} + {d("61.9")}}}{{5}} = \dfrac{{310}}{{5}} = 62\)</div>
<div class="card" style="margin-top:18px;font-size:36px;text-align:center">{T("biais", "bias")} \(= 62 - 60 = +2\ \mathrm{{kg}}\)</div>
<div class="card" style="margin-top:18px;font-size:34px;text-align:center">{T("bruit", "noise")} \(e_i = x_i - 62 :\ +{d("0.3")},\ -{d("0.2")},\ +{d("0.1")},\ -{d("0.1")},\ -{d("0.1")}\)
<div class="note">{T("Les bruits font 0 au total. Les 2 kg de trop restent à chaque pesée.", "The noises add up to 0. The 2 extra kilos stay on every weighing.")}</div></div>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Démonstration", "Proof")}</div>
<h2 style="font-size:56px">{T("Plus de mesures : le bruit s'efface, le biais reste.", "More measurements: noise fades, bias stays.")}</h2>
<div class="card" style="margin-top:30px;font-size:32px;line-height:1.6">
\(\bar x = \dfrac{{x_1 + \dots + x_n}}{{n}} = \dfrac{{(v + b + e_1) + \dots + (v + b + e_n)}}{{n}}\)<div style="margin-top:20px"></div>
\(\phantom{{\bar x}} = \dfrac{{n \times v + n \times b + (e_1 + \dots + e_n)}}{{n}} = v + b + \bar e\)
<div class="note">{T("On regroupe les n fois v et les n fois b, puis on divise chaque morceau par n.", "Group the n copies of v and of b, then divide each piece by n.")}</div></div>
<div class="card" style="margin-top:20px;font-size:31px;line-height:1.45">{T(r"Les bruits, tantôt + tantôt −, se compensent : \(\bar e\) se rapproche de 0. Mais \(b\) ne bouge pas : <b>plus de données ne corrige jamais un biais</b>.", r"The noises, sometimes + sometimes −, cancel out: \(\bar e\) gets closer to 0. But \(b\) does not move: <b>more data never fixes a bias</b>.")}</div>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Définition · leçon 5", "Definition · lesson 5")}</div>
<h2>{T("L'axe tronqué", "The truncated axis")}</h2>
<div class="card" style="margin-top:34px"><div style="font-size:33px;line-height:1.45;font-weight:600">{T("Un axe est <b>tronqué</b> quand il ne commence pas à zéro.", "An axis is <b>truncated</b> when it does not start at zero.")}</div></div>
<div class="card" style="margin-top:20px;text-align:center;font-size:44px">\(\text{{{T("hauteur visible", "visible height")}}} = v - \min\)
<div class="note" style="font-size:27px">{T("au lieu de v : les écarts paraissent agrandis", "instead of v: gaps look magnified")}</div></div>
<p class="lead" style="margin-top:30px">{T("Permis pour une courbe, qui montre de petites variations. <b>Trompeur pour des barres</b>, dont on compare les longueurs.", "Fine for a line, which shows small changes. <b>Misleading for bars</b>, whose lengths we compare.")}</p>
""")

S[7] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 2 · le graphique du journal", "Worked example 2 · the newspaper's chart")}</div>
<h2 style="font-size:54px">{T("« Les sinistres explosent ! »", "“Claims are exploding!”")}</h2>
<div style="display:flex;gap:18px;margin-top:26px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Axe à 476", "Axis from 476")}</div>{barres([480, 492], 476, 494)}</div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Axe à 0", "Axis from 0")}</div>{barres([480, 492], 0, 510)}</div>
</div>
<div class="card" style="margin-top:20px;font-size:32px;line-height:1.6">
<div>\(480 - 476 = 4 \qquad 492 - 476 = 16\)</div><div style="margin-top:16px">\(\dfrac{{16}}{{4}} = 4\)</div><div style="margin-top:16px">
\(\dfrac{{492 - 480}}{{480}} \times 100 = \dfrac{{12}}{{480}} \times 100 = +{d("2.5")}\ \%\)</div>
<div class="note">{T("4 fois plus haute à l'œil, 2,5 % de hausse en vrai.", "4 times taller to the eye, a 2.5% rise in reality.")}</div></div>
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
{piege(T("Mille pesées corrigent le biais", "A thousand weighings fix the bias"), T("Elles réduisent le bruit seulement", "They only reduce the noise"), T("Le biais b est le même à chaque mesure.", "The bias b is the same in every measurement."))}
{piege(T("Fiable, donc juste", "Reliable, so right"), T("Fiable et valide", "Reliable and valid"), T("62 kg à chaque fois : fiable, mais pas valide.", "62 kg every time: reliable, but not valid."))}
{piege(T("Comparer des barres à l'œil", "Comparing bars by eye"), T("Regarder où part l'axe", "Checking where the axis starts"), T("Puis calculer la vraie évolution.", "Then compute the real change."))}
</div>
""")


def q(n, txt):
    return rf"""<div class="card" style="padding:22px 30px;display:flex;align-items:flex-start"><span class="num">{n}</span><span style="font-size:31px;font-weight:600;line-height:1.4">{txt}</span></div>"""


S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Trois questions, type examen.", "Three exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:34px">
{q(1, T("Un thermomètre donne 37,4 · 37,6 · 37,5 · 37,3 · 37,7 °C pour une vraie température de 37,0 °C. Quels sont la moyenne et le biais ?", "A thermometer reads 37.4 · 37.6 · 37.5 · 37.3 · 37.7 °C for a true temperature of 37.0 °C. What are the mean and the bias?"))}
{q(2, T("On prend 100 mesures de plus. Le biais change-t-il ?", "We take 100 more readings. Does the bias change?"))}
{q(3, T("Barres de 300 et 315, axe qui part de 295. Combien de fois plus haute paraît la 2<sup>e</sup> ? Quelle est la vraie hausse ?", "Bars of 300 and 315, axis from 295. How many times taller does the 2nd look? What is the real rise?"))}
</div>
<p class="lead" style="margin-top:28px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")


def r(n, txt, pourquoi):
    return rf"""<div style="display:flex;align-items:flex-start;gap:4px"><span class="num" style="margin-top:4px">{n}</span>
<div><div style="font-size:33px;font-weight:700">{txt}</div><div class="note" style="margin-top:2px">{pourquoi}</div></div></div>"""


S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:16px">
{r(1, T("Moyenne 37,5 °C · biais +0,5 °C", "Mean 37.5 °C · bias +0.5 °C"), T("Somme 187,5 ; 187,5 ÷ 5 = 37,5 ; 37,5 − 37,0 = +0,5.", "Sum 187.5; 187.5 ÷ 5 = 37.5; 37.5 − 37.0 = +0.5."))}
{r(2, T("Non", "No"), T("Le bruit moyen se rapproche de 0, le biais reste +0,5 °C.", "The average noise gets closer to 0, the bias stays +0.5 °C."))}
{r(3, T("4 fois · vraie hausse 5 %", "4 times · real rise 5%"), T("(315 − 295) ÷ (300 − 295) = 20 ÷ 5 = 4 ; 15 ÷ 300 × 100 = 5 %.", "(315 − 295) ÷ (300 − 295) = 20 ÷ 5 = 4; 15 ÷ 300 × 100 = 5%."))}
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:34px;line-height:1.35;margin-top:10px;font-weight:700">{T("Plus de données : moins de bruit, même biais.<br>Avant de croire des barres : où part l'axe ?", "More data: less noise, same bias.<br>Before trusting bars: where does the axis start?")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:24px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçons complètes et exercices :", "Full lessons and exercises:")}</b><br>{T("Parcours statistique 3 et 5 · lien en bio", "Statistics path 3 and 5 · link in bio")}</div>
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
1: T(["Une balance très régulière peut être fausse, et un graphique exact peut tromper.",
      "Awa pèse soixante kilos, mais la balance indique environ soixante-deux à chaque fois.",
      "Et sur ce graphique, quatre cent quatre-vingt-douze sinistres paraissent quatre fois plus que quatre cent quatre-vingts.",
      "Voici deux idées pour ne plus se faire avoir, le biais et le bruit, puis l'axe tronqué."],
     ["A very steady scale can be wrong, and an exact chart can mislead.",
      "Awa weighs sixty kilos, but the scale shows about sixty-two every time.",
      "And on this chart, four hundred and ninety-two claims look four times more than four hundred and eighty.",
      "Here are two ideas so you're never fooled again, bias and noise, then the truncated axis."]),
2: T(["Définition. L'erreur de mesure est la valeur mesurée moins la vraie valeur.",
      "Toute mesure se découpe en trois morceaux. La mesure x i vaut la vraie valeur v, plus le biais b, plus le bruit e i.",
      "Le bruit, ou erreur aléatoire, change d'une mesure à l'autre, tantôt positif, tantôt négatif.",
      "Le biais, ou erreur systématique, va toujours dans le même sens et garde la même taille."],
     ["Definition. The measurement error is the measured value minus the true value.",
      "Every measurement splits into three pieces. Measurement x i equals the true value v, plus the bias b, plus the noise e i.",
      "Noise, or random error, changes from one measurement to the next, sometimes positive, sometimes negative.",
      "Bias, or systematic error, always goes in the same direction and keeps the same size."]),
3: T(["Pour s'en souvenir, imagine une cible et des fléchettes.",
      "Avec un biais, les fléchettes sont groupées, mais à côté du centre.",
      "Avec du bruit, elles sont dispersées tout autour du centre.",
      "Une balance fiable mesure pareil deux fois. Elle n'est valide que si elle vise le centre."],
     ["To remember it, picture a target and some darts.",
      "With bias, the darts are grouped, but away from the centre.",
      "With noise, they are scattered all around the centre.",
      "A reliable scale measures the same twice. It is only valid if it aims at the centre."]),
4: T(["Exemple résolu. Awa se pèse cinq fois, et sa vraie masse est de soixante kilos.",
      "La somme des cinq pesées vaut trois cent dix, et trois cent dix divisé par cinq égale soixante-deux.",
      "Le biais vaut soixante-deux moins soixante, soit plus deux kilos.",
      "Les bruits valent plus zéro virgule trois, moins zéro virgule deux, plus zéro virgule un, et deux fois moins zéro virgule un.",
      "Ils font zéro au total, alors que les deux kilos de trop restent à chaque pesée."],
     ["Worked example. Awa weighs herself five times, and her true mass is sixty kilos.",
      "The five weighings add up to three hundred and ten, and three hundred and ten divided by five is sixty-two.",
      "The bias is sixty-two minus sixty, so plus two kilos.",
      "The noises are plus zero point three, minus zero point two, plus zero point one, and twice minus zero point one.",
      "They add up to zero, while the two extra kilos stay on every weighing."]),
5: T(["Démonstration. On fait la moyenne de n mesures, et chaque mesure vaut v plus b plus son bruit.",
      "On regroupe les n fois v et les n fois b, puis on divise chaque morceau par n.",
      "La moyenne vaut donc v plus b plus la moyenne des bruits.",
      "Les bruits, tantôt positifs, tantôt négatifs, se compensent, et leur moyenne se rapproche de zéro.",
      "Mais b ne bouge pas. Plus de données ne corrige jamais un biais."],
     ["Proof. We average n measurements, and each one equals v plus b plus its noise.",
      "We group the n copies of v and the n copies of b, then divide each piece by n.",
      "So the mean equals v plus b plus the average noise.",
      "The noises, sometimes positive, sometimes negative, cancel out, and their average gets closer to zero.",
      "But b does not move. More data never fixes a bias."]),
6: T(["Définition. Un axe est tronqué quand il ne commence pas à zéro.",
      "Sur des barres, la hauteur visible devient la valeur moins le minimum de l'axe, et les écarts paraissent agrandis.",
      "Un axe tronqué est permis pour une courbe, qui montre de petites variations.",
      "Mais il trompe pour des barres, dont on compare les longueurs."],
     ["Definition. An axis is truncated when it does not start at zero.",
      "On bars, the visible height becomes the value minus the axis minimum, and the gaps look magnified.",
      "A truncated axis is fine for a line, which shows small changes.",
      "But it misleads with bars, whose lengths we compare."]),
7: T(["Deuxième exemple résolu. Le journal titre que les sinistres explosent.",
      "Au-dessus de quatre cent soixante-seize, la première barre mesure quatre unités, et la seconde seize. Seize divisé par quatre donne quatre fois plus haute.",
      "Calculons la vraie évolution. Quatre cent quatre-vingt-douze moins quatre cent quatre-vingts, divisé par quatre cent quatre-vingts, fois cent.",
      "Douze divisé par quatre cent quatre-vingts, fois cent, donne deux virgule cinq pour cent seulement.",
      "Avec un axe qui part de zéro, les deux barres ont presque la même hauteur."],
     ["Second worked example. The newspaper says that claims are exploding.",
      "Above four hundred and seventy-six, the first bar is four units tall, and the second is sixteen. Sixteen divided by four makes it four times taller.",
      "Let's compute the real change. Four hundred and ninety-two minus four hundred and eighty, divided by four hundred and eighty, times one hundred.",
      "Twelve divided by four hundred and eighty, times one hundred, gives only two point five percent.",
      "With an axis that starts at zero, the two bars are almost the same height."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, croire que mille pesées corrigent le biais. Elles réduisent seulement le bruit.",
      "Deuxième erreur, croire qu'une mesure fiable est juste. Soixante-deux kilos à chaque fois, c'est fiable, mais pas valide.",
      "Troisième erreur, comparer des barres à l'œil. Regarde d'abord où part l'axe, puis calcule la vraie évolution."],
     ["Here are the three common mistakes.",
      "First mistake, thinking that a thousand weighings fix the bias. They only reduce the noise.",
      "Second mistake, thinking that a reliable measurement is right. Sixty-two kilos every time is reliable, but not valid.",
      "Third mistake, comparing bars by eye. First check where the axis starts, then compute the real change."]),
9: T(["À toi ! Voici trois questions de type examen.",
      "Un. Un thermomètre donne trente-sept virgule quatre, trente-sept virgule six, trente-sept virgule cinq, trente-sept virgule trois et trente-sept virgule sept, pour une vraie température de trente-sept degrés. Quels sont la moyenne et le biais ?",
      "Deux. On prend cent mesures de plus. Le biais change-t-il ?",
      "Trois. Deux barres valent trois cents et trois cent quinze, avec un axe qui part de deux cent quatre-vingt-quinze. Combien de fois plus haute paraît la deuxième, et quelle est la vraie hausse ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are three exam-style questions.",
      "One. A thermometer reads thirty-seven point four, thirty-seven point six, thirty-seven point five, thirty-seven point three and thirty-seven point seven, for a true temperature of thirty-seven degrees. What are the mean and the bias?",
      "Two. We take one hundred more readings. Does the bias change?",
      "Three. Two bars are three hundred and three hundred and fifteen, with an axis that starts at two hundred and ninety-five. How many times taller does the second look, and what is the real rise?",
      "Take your time to answer, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. La somme vaut cent quatre-vingt-sept virgule cinq, et divisée par cinq, on obtient trente-sept virgule cinq. Le biais vaut plus zéro virgule cinq degré.",
       "Deux. Non. Le bruit moyen se rapproche de zéro, mais le biais reste le même.",
       "Trois. Vingt divisé par cinq donne quatre fois plus haute. La vraie hausse vaut quinze divisé par trois cents, fois cent, soit cinq pour cent.",
       "À retenir. Plus de données, c'est moins de bruit, mais le même biais. Et avant de croire des barres, regarde où part l'axe."],
      ["Here are the answers.",
       "One. The sum is one hundred and eighty-seven point five, and divided by five, we get thirty-seven point five. The bias is plus zero point five degrees.",
       "Two. No. The average noise gets closer to zero, but the bias stays the same.",
       "Three. Twenty divided by five makes it four times taller. The real rise is fifteen divided by three hundred, times one hundred, so five percent.",
       "Remember this. More data means less noise, but the same bias. And before trusting bars, check where the axis starts."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
