# Carrousel Actu-Basics FR et EN de rattrapage (31/12/2026, 12 h) : Parcours actuariel 1, « Risque, contrat d'assurance
# et prime pure » (Shorts sortis les 27/12). Source : labs/contenus/actuariat/a0/s01.yaml. Notions : probabilité d'un
# événement, moyenne pondérée (Parcours statistique). Définition formelle d'abord (JG, 29/11). Entreprise fictive (DEC-037).
FR = LANG == "fr"
CHAINE = "ab-fr" if FR else "ab-en"


def T(fr, en):
    return fr if FR else en


def d(x):
    """Nombre décimal pour KaTeX : virgule en français, point en anglais."""
    return x.replace(".", "{,}") if FR else x


TAG = T("PARCOURS ACTUARIEL · LEÇON 1", "ACTUARIAL PATH · LESSON 1")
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
<div class="kicker">{T("Le prix d'un risque", "The price of a risk")}</div>
<h1 style="font-size:70px;max-width:720px">{T("2 000 téléphones, 3 % de vols, 400 € par vol : <span class='hl'>combien par contrat</span> ?", "2,000 phones, 3% stolen, €400 per theft: <span class='hl'>how much per policy</span>?")}</h1>
<div class="card" style="margin-top:40px;text-align:center;font-size:42px">\({n("0.03")} \times 400 = 12{EUR}\)
<div class="note">{T("La prime pure : ce que coûte un contrat, en moyenne.", "The pure premium: what one policy costs, on average.")}</div></div>
<p class="lead" style="margin-top:30px">{T("Le premier calcul de l'actuaire, en dix cartes.", "The actuary's first calculation, in ten cards.")}</p>
""")

S[2] = ("light", rf"""
<div class="kicker">{T("Définition · prime pure", "Definition · pure premium")}</div>
<h2>{T("Une espérance", "An expected value")}</h2>
<div class="card" style="margin-top:30px;font-size:31px;line-height:1.5">{T("Soit \\(S\\) le coût annuel des sinistres d'un contrat. Un sinistre de coût \\(c_k\\) arrive avec la probabilité \\(p_k\\).", "Let \\(S\\) be the yearly claim cost of one policy. A claim of cost \\(c_k\\) happens with probability \\(p_k\\).")}</div>
<div class="card" style="margin-top:20px;text-align:center;font-size:46px">\(\Pi = \mathbb{{E}}[S] = \displaystyle\sum_k p_k \times c_k\)
<div class="note" style="font-size:26px">{T("« aucun sinistre » coûte 0 et disparaît de la somme", "“no claim” costs 0 and drops out of the sum")}</div></div>
<p class="lead" style="margin-top:26px">{T("Simplement : la probabilité fois le coût, pour chaque risque, puis on additionne.", "Simply: probability times cost, for each risk, then add up.")}</p>
""")

S[3] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 1 · les téléphones", "Worked example 1 · phones")}</div>
<h2 style="font-size:54px">{T("Deux chemins, le même résultat", "Two routes, the same result")}</h2>
<p class="note" style="margin-top:0">{T(f"{ENT} est une entreprise fictive.", f"{ENT} is a fictitious company.")}</p>
<div class="card" style="margin-top:18px;font-size:32px;line-height:1.5"><b>{T("Portefeuille", "Portfolio")}</b>{T(" :", ":")} \({n("2 000")} \times {n("0.03")} = 60\) {T("vols", "thefts")}<br>\(60 \times 400 = {n("24 000")}{EUR}\)<br>\({n("24 000")} \div {n("2 000")} = 12{EUR}\) {T("par contrat", "per policy")}</div>
<div class="card" style="margin-top:18px;font-size:32px;line-height:1.5"><b>{T("Un contrat", "One policy")}</b>{T(" :", ":")} \(\Pi = {n("0.03")} \times 400 = 12{EUR}\)</div>
""")

S[4] = ("light", rf"""
<div class="kicker">{T("Exemple résolu 2 · deux risques", "Worked example 2 · two risks")}</div>
<h2 style="font-size:54px">{T("Écran cassé et vol", "Broken screen and theft")}</h2>
<div style="display:flex;gap:18px;margin-top:28px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Écran cassé", "Broken screen")}</div><div style="font-size:34px">6 % · 150 €</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">{T("Vol", "Theft")}</div><div style="font-size:34px">2 % · 600 €</div></div>
</div>
<div class="card" style="margin-top:22px;text-align:center;font-size:40px">\(\Pi = {n("0.06")} \times 150 + {n("0.02")} \times 600\)
<div style="margin-top:14px">\(= 9 + 12 = 21{EUR}\)</div></div>
""")

S[5] = ("dark", rf"""
<div class="kicker">{T("Exemple résolu 3 · la franchise", "Worked example 3 · the deductible")}</div>
<h2 style="font-size:54px">{T("Franchise de 50 € par sinistre", "€50 deductible per claim")}</h2>
<div class="card" style="margin-top:26px;font-size:31px;line-height:1.5">{T("L'assureur paie seulement ce qui dépasse 50 € : \\((X - 50)_+ = \\max(X - 50\\,;\\,0)\\).", "The insurer pays only what is above €50: \\((X - 50)_+ = \\max(X - 50, 0)\\).")}</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:38px">\(150 - 50 = 100 \quad 600 - 50 = 550\)
<div style="margin-top:14px">\(\Pi = {n("0.06")} \times 100 + {n("0.02")} \times 550 = 6 + 11 = 17{EUR}\)</div></div>
<p class="lead" style="margin-top:22px">{T("On recalcule chaque paiement, puis la somme.", "Recompute each payment, then the sum.")}</p>
""")

S[6] = ("light", rf"""
<div class="kicker">{T("Pourquoi ça marche · la mutualisation", "Why it works · pooling")}</div>
<h2 style="font-size:54px">{T("Un contrat est imprévisible, 2 000 ne le sont pas.", "One policy is unpredictable, 2,000 are not.")}</h2>
<div class="card" style="margin-top:26px;font-size:31px;line-height:1.5">{T("Un téléphone coûte 0 €, 100 € ou 550 € dans l'année : impossible à prévoir.", "One phone costs €0, €100 or €550 in a year: impossible to predict.")}</div>
<div class="card" style="margin-top:18px;text-align:center;font-size:38px">\({n("2 000")} \times 17 = {n("34 000")}{EUR}\)
<div class="note">{T("sinistres attendus du portefeuille : n × Π", "expected claims of the portfolio: n × Π")}</div></div>
<p class="lead" style="margin-top:22px">{T("Plus il y a de contrats, plus le coût moyen se rapproche de Π.", "The more policies, the closer the average cost gets to Π.")}</p>
""")

S[7] = ("dark", rf"""
<div class="kicker">{T("L'image à retenir", "The picture to remember")}</div>
<h2>{T("Une cagnotte commune.", "A shared pot.")}</h2>
<div style="display:flex;gap:16px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:60px">🪙</div><div style="font-weight:800;font-size:30px;margin-top:8px">{T("Tous versent", "Everyone pays")}</div><div class="note">17 €</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:60px">🏺</div><div style="font-weight:800;font-size:30px;margin-top:8px">{T("La cagnotte", "The pot")}</div><div class="note">{T("34 000 €", "€34,000")}</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:60px">📱</div><div style="font-weight:800;font-size:30px;margin-top:8px">{T("Quelques-uns", "A few")}</div><div class="note">{T("sont remboursés", "get paid")}</div></div>
</div>
<p class="lead" style="margin-top:36px">{T("La prime pure, c'est la part juste de chacun dans la cagnotte.", "The pure premium is each person's fair share of the pot.")}</p>
""")

S[8] = ("light", rf"""
<div class="kicker">{T("Les 3 erreurs fréquentes", "The 3 common mistakes")}</div>
<h2 style="font-size:58px">{T("Repère-les avant l'examen.", "Spot them before the exam.")}</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege(r"\(\Pi = p + c\)", r"\(\Pi = p \times c\)", T("La probabilité pondère le coût.", "The probability weights the cost."))}
{piege(r"\(21 - 50\)", r"\(\sum p_k \times (c_k - 50)_+\)", T("La franchise s'applique à chaque sinistre.", "The deductible applies to each claim."))}
{piege(T("Prime pure = prix payé", "Pure premium = price paid"), T("Prix = prime pure + chargements", "Price = pure premium + loadings"), T("Les frais et la marge s'ajoutent.", "Costs and margin come on top."))}
</div>
""")

S[9] = ("dark", rf"""
<div class="kicker">{T("À toi", "Your turn")}</div>
<h2 style="font-size:58px">{T("Trois questions, type examen.", "Three exam-style questions.")}</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
{q(1, T("Accident : 5 %, 800 €. Quelle prime pure ?", "Accident: 5%, €800. What pure premium?"))}
{q(2, T("Même risque, franchise de 100 €. Nouvelle prime pure ?", "Same risk, €100 deductible. New pure premium?"))}
{q(3, T("1 000 contrats à cette prime : sinistres attendus ?", "1,000 policies at that premium: expected claims?"))}
</div>
<p class="lead" style="margin-top:24px">{T("Écris tes réponses en commentaire avant de glisser !", "Write your answers in the comments before you swipe!")}</p>
""")

S[10] = ("light", rf"""
<div class="kicker">{T("Corrigé", "Answers")}</div>
<div style="display:flex;flex-direction:column;gap:14px">
{r(1, "40 €", rf"\({n('0.05')} \times 800 = 40\)")}
{r(2, "35 €", rf"\({n('0.05')} \times (800 - 100) = {n('0.05')} \times 700 = 35\)")}
{r(3, T("35 000 €", "€35,000"), rf"\({n('1 000')} \times 35 = {n('35 000')}\)")}
</div>
<div class="card" style="margin-top:24px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:26px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#F2B134">{T("À RETENIR", "REMEMBER THIS")}</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">{T("Prime pure = somme des probabilités × coûts payés.<br>La mutualisation la rend fiable.", "Pure premium = sum of probabilities × amounts paid.<br>Pooling makes it reliable.")}</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
  <img class="logo" src="{LOGO}" style="width:120px;height:120px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>{T("Leçon complète et exercices :", "Full lesson and exercises:")}</b><br>{T("Parcours actuariel 1 · lien en bio", "Actuarial path 1 · link in bio")}</div>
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
1: T(["Deux mille téléphones, trois pour cent de vols, quatre cents euros par vol. Combien faut-il demander par contrat ?",
      "Zéro virgule zéro trois fois quatre cents donne douze euros.",
      "C'est la prime pure, le premier calcul de l'actuaire."],
     ["Two thousand phones, three percent stolen, four hundred euros per theft. How much should each policy pay?",
      "Zero point zero three times four hundred gives twelve euros.",
      "That is the pure premium, the actuary's first calculation."]),
2: T(["Définition. Soit S le coût annuel des sinistres d'un contrat. Un sinistre de coût c k arrive avec la probabilité p k.",
      "La prime pure, notée pi, est l'espérance de S. C'est la somme des p k fois c k.",
      "Le cas aucun sinistre coûte zéro, et il disparaît de la somme.",
      "Plus simplement, on multiplie la probabilité par le coût, pour chaque risque, puis on additionne."],
     ["Definition. Let S be the yearly claim cost of one policy. A claim of cost c k happens with probability p k.",
      "The pure premium, written pi, is the expected value of S. It is the sum of p k times c k.",
      "The no claim case costs zero, so it drops out of the sum.",
      "Simply put, multiply the probability by the cost for each risk, then add up."]),
3: T(["Premier exemple, avec Actu-Basics Assurance, une entreprise fictive.",
      "Sur le portefeuille, deux mille fois zéro virgule zéro trois donne soixante vols. Soixante fois quatre cents donne vingt-quatre mille euros.",
      "Vingt-quatre mille divisé par deux mille donne douze euros par contrat.",
      "Pour un seul contrat, zéro virgule zéro trois fois quatre cents donne aussi douze euros. Les deux chemins se rejoignent."],
     ["First example, with Actu-Basics Insurance, a fictitious company.",
      "On the portfolio, two thousand times zero point zero three gives sixty thefts. Sixty times four hundred gives twenty-four thousand euros.",
      "Twenty-four thousand divided by two thousand gives twelve euros per policy.",
      "For one policy, zero point zero three times four hundred also gives twelve euros. Both routes meet."]),
4: T(["Deuxième exemple, avec deux risques.",
      "L'écran cassé arrive avec six pour cent de chances et coûte cent cinquante euros. Le vol arrive avec deux pour cent et coûte six cents euros.",
      "Zéro virgule zéro six fois cent cinquante donne neuf. Zéro virgule zéro deux fois six cents donne douze.",
      "La prime pure vaut neuf plus douze, soit vingt et un euros."],
     ["Second example, with two risks.",
      "A broken screen has a six percent chance and costs one hundred and fifty euros. Theft has a two percent chance and costs six hundred euros.",
      "Zero point zero six times one hundred and fifty gives nine. Zero point zero two times six hundred gives twelve.",
      "The pure premium is nine plus twelve, so twenty-one euros."]),
5: T(["Troisième exemple, une franchise de cinquante euros par sinistre.",
      "L'assureur ne paie que ce qui dépasse cinquante euros, c'est le maximum de X moins cinquante et de zéro.",
      "L'écran coûte alors cent euros à l'assureur, et le vol cinq cent cinquante.",
      "Zéro virgule zéro six fois cent, plus zéro virgule zéro deux fois cinq cent cinquante, donne six plus onze, soit dix-sept euros."],
     ["Third example, a fifty euro deductible per claim.",
      "The insurer pays only what is above fifty euros, the maximum of X minus fifty and zero.",
      "The screen then costs the insurer one hundred euros, and theft five hundred and fifty.",
      "Zero point zero six times one hundred, plus zero point zero two times five hundred and fifty, gives six plus eleven, so seventeen euros."]),
6: T(["Pourquoi ce calcul marche-t-il ? Grâce à la mutualisation.",
      "Un seul téléphone coûte zéro, cent ou cinq cent cinquante euros dans l'année. C'est imprévisible.",
      "Sur deux mille contrats, les sinistres attendus valent deux mille fois dix-sept, soit trente-quatre mille euros.",
      "Plus il y a de contrats, plus le coût moyen par contrat se rapproche de la prime pure."],
     ["Why does this calculation work? Thanks to pooling.",
      "One phone costs zero, one hundred or five hundred and fifty euros in a year. That is unpredictable.",
      "Over two thousand policies, the expected claims are two thousand times seventeen, so thirty-four thousand euros.",
      "The more policies there are, the closer the average cost per policy gets to the pure premium."]),
7: T(["Pour t'en souvenir, pense à une cagnotte commune.",
      "Tout le monde verse dix-sept euros. La cagnotte rassemble trente-quatre mille euros. Et quelques-uns seulement sont remboursés.",
      "La prime pure, c'est la part juste de chacun dans la cagnotte."],
     ["To remember it, picture a shared pot.",
      "Everyone pays seventeen euros. The pot collects thirty-four thousand euros. And only a few people get paid.",
      "The pure premium is each person's fair share of the pot."]),
8: T(["Voici les trois erreurs fréquentes.",
      "Première erreur, additionner la probabilité et le coût. On les multiplie.",
      "Deuxième erreur, retirer la franchise de la prime totale. On l'applique à chaque sinistre, puis on refait la somme.",
      "Troisième erreur, croire que la prime pure est le prix payé. Le prix ajoute les frais et la marge."],
     ["Here are the three common mistakes.",
      "First mistake, adding the probability and the cost. We multiply them.",
      "Second mistake, taking the deductible off the total premium. It applies to each claim, then we redo the sum.",
      "Third mistake, thinking the pure premium is the price paid. The price adds costs and margin."]),
9: T(["À toi ! Voici trois questions de type examen.",
      "Un. Un accident arrive avec cinq pour cent de chances et coûte huit cents euros. Quelle est la prime pure ?",
      "Deux. Avec le même risque et une franchise de cent euros, quelle est la nouvelle prime pure ?",
      "Trois. Pour mille contrats à cette prime, quels sont les sinistres attendus ?",
      "Prends le temps de répondre, puis écris tes réponses en commentaire."],
     ["Your turn! Here are three exam-style questions.",
      "One. An accident has a five percent chance and costs eight hundred euros. What is the pure premium?",
      "Two. With the same risk and a one hundred euro deductible, what is the new pure premium?",
      "Three. For one thousand policies at that premium, what are the expected claims?",
      "Take your time, then write your answers in the comments."]),
10: T(["Voici maintenant le corrigé.",
       "Un. Zéro virgule zéro cinq fois huit cents donne quarante euros.",
       "Deux. Zéro virgule zéro cinq fois sept cents donne trente-cinq euros.",
       "Trois. Mille fois trente-cinq donne trente-cinq mille euros.",
       "À retenir. La prime pure est la somme des probabilités fois les montants payés, et la mutualisation la rend fiable."],
      ["Here are the answers.",
       "One. Zero point zero five times eight hundred gives forty euros.",
       "Two. Zero point zero five times seven hundred gives thirty-five euros.",
       "Three. One thousand times thirty-five gives thirty-five thousand euros.",
       "Remember this. The pure premium is the sum of probabilities times amounts paid, and pooling makes it reliable."]),
11: T(["Abonne-toi pour une nouvelle leçon chaque jour.", "Clique sur j'aime, et écris tes réponses en commentaire.",
       "Actu-Basics. Éveiller par les chiffres."],
      ["Subscribe for a new lesson every day.", "Like this video, and write your answers in the comments.",
       "Actu-Basics. Enlightening through numbers."]),
}
