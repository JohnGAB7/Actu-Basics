# Carrousel Excel (FR), tiré de la leçon publiée « Excel, les formules essentielles (Niveau 2) »,
# compétence « références absolues et recopie » (YouTube @actu_basics_excel, 26/12/2026).
# Notions utilisées : Niveau 1 (cellules, saisie, première formule) et Niveau 2 (opérateurs, SOMME,
# références absolues). Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
CHAINE = "excel-fr"
TAG = "EXCEL · NIVEAU 2"
EXO = 9
JOHN = f"file://{PERSOS}/john-prof-montre.png"
LOGO = f"file://{MARQUE}/icones/icone-carree-excel-dark-1024.png"


def feuille(lignes, entete=("A", "B", "C", "D", "E"), larg=(260, 150, 190, 60, 150)):
    """Mini-feuille : lignes = [(n° de ligne, [(texte, classe)…])]."""
    th = "<th></th>" + "".join(f"<th style='width:{w}px'>{c}</th>" for c, w in zip(entete, larg))
    corps = ""
    for n, cases in lignes:
        corps += f"<tr><td class='rh'>{n}</td>" + "".join(
            f"<td class='{k}' style='text-align:{'left' if i == 0 else 'right'}'>{t}</td>" for i, (t, k) in enumerate(cases)) + "</tr>"
    return f"<table class='xl'><tr>{th}</tr>{corps}</table>"


def barre(nom, formule):
    return f"<div class='barre'><span class='nom'>{nom}</span><span class='fx'>fx</span><span class='fo'>{formule}</span></div>"


S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">L'erreur classique</div>
<h1 style="font-size:80px">Ta formule marche en C2… et plus du tout <span class="hl">une fois recopiée</span>&nbsp;?</h1>
<div class="card" style="margin-top:50px">
  <div class="wrong" style="font-size:42px"><span class="mark">✕</span><span class="t mono">=B2*E1</span></div>
  <div class="right" style="font-size:42px;margin-top:18px"><span class="mark">✓</span><span class="mono">=B2*<span class="hl">$E$1</span></span></div>
</div>
<p class="lead" style="margin-top:46px">Le coupable : la référence relative. La solution tient en un signe : <b class="hl">$</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition</div>
<h2>Relative ou absolue&nbsp;?</h2>
<div class="card" style="margin-top:44px">
  <div class="lab">Référence relative · <span class="mono" style="font-size:26px">B2</span></div>
  <div style="font-size:33px;line-height:1.4;margin-top:12px;font-weight:600">Excel la retient par sa position par rapport à la formule. Quand on recopie, elle se décale d'autant.</div>
</div>
<div class="card" style="margin-top:22px">
  <div class="lab">Référence absolue · <span class="mono dollar" style="font-size:26px">$E$1</span></div>
  <div style="font-size:33px;line-height:1.4;margin-top:12px;font-weight:600">Le <span class="dollar">$</span> fige la colonne et la ligne. Recopiée où l'on veut, elle désigne toujours la même cellule.</div>
</div>
""")

ROUTE = """<svg viewBox="0 0 300 160" width="300" height="160"><g fill="none" stroke="#33C481" stroke-width="7" stroke-linecap="round">
<path d="M40 120 H200"/><path d="M200 120 V40"/><path d="M188 54 L200 38 L212 54"/></g>
<circle cx="40" cy="120" r="12" fill="#F5F3EE"/></svg>"""
PUNAISE = """<svg viewBox="0 0 300 160" width="300" height="160"><circle cx="150" cy="62" r="34" fill="#F2B134"/>
<path d="M150 96 L150 150" stroke="#F2B134" stroke-width="7" stroke-linecap="round"/><circle cx="150" cy="62" r="12" fill="#0B1526"/></svg>"""

S[3] = ("dark", f"""
<div class="kicker">L'image à retenir</div>
<h2>Un itinéraire ou une adresse.</h2>
<div style="display:flex;gap:24px;margin-top:50px">
  <div class="card" style="flex:1;text-align:center">{ROUTE}
    <div style="font-weight:800;font-size:36px;margin-top:10px">B2</div>
    <div class="note" style="font-size:28px">« la case juste à gauche » : un itinéraire, qui change avec le point de départ</div></div>
  <div class="card" style="flex:1;text-align:center">{PUNAISE}
    <div style="font-weight:800;font-size:36px;margin-top:10px" class="hl">$E$1</div>
    <div class="note" style="font-size:28px">« la case E1, point final » : une adresse, la même pour tout le monde</div></div>
</div>
<p class="lead" style="margin-top:40px">Une valeur que toutes les lignes partagent (un taux, un total) mérite une <b class="hl">adresse</b>.</p>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 1 · ce qui se passe</div>
<h2 style="font-size:54px">Taxe de 9 % sur les primes d'Actu-Basics Assurance</h2>
<p class="note" style="margin-top:6px">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:26px">{barre("C3", "=B3*E2")}
{feuille([(1, [("Contrat", ""), ("Prime", ""), ("Taxe", ""), ("", ""), ("9 %", "sel")]),
          (2, [("Auto", ""), ("400 €", ""), ("36,00 €", "ok"), ("", ""), ("", "")]),
          (3, [("Habitation", ""), ("300 €", ""), ("0,00 €", "err"), ("", ""), ("", "vide")]),
          (4, [("Santé", ""), ("500 €", ""), ("0,00 €", "err"), ("", ""), ("", "vide")]),
          (5, [("Vie", ""), ("800 €", ""), ("0,00 €", "err"), ("", ""), ("", "vide")])])}</div>
<p class="lead" style="margin-top:26px;font-size:31px">En C2, <span class="mono">=B2*E1</span> donne bien 400 × 9 % = 36 €. Recopiée en C3, elle devient <span class="mono">=B3*E2</span> : E2 est vide, donc 0. Aucune alerte.</p>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · la correction</div>
<h2 style="font-size:58px">On fige le taux : <span class="hl mono">$E$1</span></h2>
<div style="margin-top:30px">{barre("C3", "=B3*<span class='dollar'>$E$1</span>")}
{feuille([(1, [("Contrat", ""), ("Prime", ""), ("Taxe", ""), ("", ""), ("9 %", "sel")]),
          (2, [("Auto", ""), ("400 €", ""), ("36,00 €", "ok"), ("", ""), ("", "")]),
          (3, [("Habitation", ""), ("300 €", ""), ("27,00 €", "ok"), ("", ""), ("", "")]),
          (4, [("Santé", ""), ("500 €", ""), ("45,00 €", "ok"), ("", ""), ("", "")]),
          (5, [("Vie", ""), ("800 €", ""), ("72,00 €", "ok"), ("", ""), ("", "")])])}</div>
<div class="card" style="margin-top:26px;font-size:30px;line-height:1.6">
300 × 9 % = <b>27 €</b> · 500 × 9 % = <b>45 €</b> · 800 × 9 % = <b>72 €</b>
<div class="note">B2 suit chaque ligne ; $E$1 reste sur le taux.</div></div>
""")

S[6] = ("light", """
<div class="kicker">Le geste</div>
<h2>La touche <span class="hl">F4</span> pose les $ pour toi.</h2>
<p class="lead" style="margin-top:22px;font-size:32px">Clique dans la référence, dans la barre de formule, puis appuie sur F4. Chaque appui passe à l'étape suivante :</p>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
  <div class="card" style="padding:20px 32px;display:flex;justify-content:space-between;font-size:34px"><span class="mono">E1</span><span class="note" style="margin:0">relative</span></div>
  <div class="card" style="padding:20px 32px;display:flex;justify-content:space-between;font-size:34px"><span class="mono"><span class="dollar">$</span>E<span class="dollar">$</span>1</span><span class="note" style="margin:0">absolue : tout est figé</span></div>
  <div class="card" style="padding:20px 32px;display:flex;justify-content:space-between;font-size:34px"><span class="mono">E<span class="dollar">$</span>1</span><span class="note" style="margin:0">mixte : la ligne est figée</span></div>
  <div class="card" style="padding:20px 32px;display:flex;justify-content:space-between;font-size:34px"><span class="mono"><span class="dollar">$</span>E1</span><span class="note" style="margin:0">mixte : la colonne est figée</span></div>
</div>
<p class="note" style="margin-top:18px">Sur certains portables : Fn + F4.</p>
""")

S[7] = ("dark", f"""
<div class="kicker">Exemple résolu 2 · la part du total</div>
<h2 style="font-size:56px">Quelle part de toutes les primes&nbsp;?</h2>
<div style="margin-top:28px">{barre("D3", "=B3/<span class='dollar'>$B$6</span>")}
{feuille([(1, [("Contrat", ""), ("Prime", ""), ("", ""), ("Part", "")]),
          (2, [("Auto", ""), ("400 €", ""), ("", ""), ("20 %", "ok")]),
          (3, [("Habitation", ""), ("300 €", ""), ("", ""), ("15 %", "ok")]),
          (4, [("Santé", ""), ("500 €", ""), ("", ""), ("25 %", "ok")]),
          (5, [("Vie", ""), ("800 €", ""), ("", ""), ("40 %", "ok")]),
          (6, [("Total", ""), ("2 000 €", "sel"), ("", ""), ("100 %", "")])],
         entete=("A", "B", "C", "D"), larg=(260, 170, 40, 150))}</div>
<div class="card" style="margin-top:24px;font-size:30px;line-height:1.55">B6 : <span class="mono">=SOMME(B2:B5)</span> = 2 000 €.<br>300 ÷ 2 000 = <b>15 %</b> · Les quatre parts font bien 100 %.</div>
""")


def piege(faux, vrai, pourquoi):
    return f"""<div class="card" style="padding:24px 32px">
<div class="wrong" style="font-size:34px"><span class="mark">✕</span><span class="t mono">{faux}</span></div>
<div class="right" style="font-size:34px;margin-top:10px"><span class="mark">✓</span><span class="mono">{vrai}</span></div>
<div class="note" style="margin-left:76px">{pourquoi}</div></div>"""


S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("=B2*E1", "=B2*$E$1", "Oublier le $ : la recopie vise une case vide, et le résultat tombe à 0 sans alerte.")}
{piege("=$B$2*$E$1", "=B2*$E$1", "Des $ partout : chaque ligne reprend la prime de B2, 36 € partout.")}
{piege("=B2*9%", "=B2*$E$1", "Le taux tapé dans la formule : s'il change, il faut réécrire chaque formule.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Convertis des euros en francs CFA.</h2>
<div style="margin-top:28px">
{feuille([(1, [("Montant", ""), ("En euros", ""), ("En F CFA", ""), ("", ""), ("655,957", "sel")]),
          (2, [("Prime 1", ""), ("10 €", ""), ("?", "vide"), ("", ""), ("", "")]),
          (3, [("Prime 2", ""), ("25 €", ""), ("?", "vide"), ("", ""), ("", "")]),
          (4, [("Prime 3", ""), ("40 €", ""), ("?", "vide"), ("", ""), ("", "")])],
         larg=(200, 190, 190, 40, 150))}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:26px">
  <div class="card" style="padding:18px 30px;font-size:31px;display:flex;align-items:center"><span class="num">1</span>Quelle formule en C2, à recopier jusqu'en C4&nbsp;?</div>
  <div class="card" style="padding:18px 30px;font-size:31px;display:flex;align-items:center"><span class="num">2</span>Combien affiche C4&nbsp;?</div>
  <div class="card" style="padding:18px 30px;font-size:31px;display:flex;align-items:center"><span class="num">3</span>Avec <span class="mono" style="margin:0 10px">=B2*E1</span>, que vaut C3&nbsp;?</div>
</div>
<p class="lead" style="margin-top:24px;font-size:32px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:16px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:36px;font-weight:700" class="mono">=B2*$E$1</div><div class="note" style="margin-top:2px">Le taux de change est partagé par toutes les lignes : il reste figé.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:36px;font-weight:700">26 238,28 F CFA</div><div class="note" style="margin-top:2px">C4 = B4 × E1 = 40 × 655,957.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:36px;font-weight:700">0</div><div class="note" style="margin-top:2px">Recopiée, la formule devient =B3*E2, et E2 est vide.</div></div></div>
</div>
<div class="card" style="margin-top:30px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:30px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:36px;line-height:1.35;margin-top:12px;font-weight:700">Une valeur que toutes les lignes partagent ?<br>Fige-la : <span style="color:#33C481" class="mono">$</span>, touche F4.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:28px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 2 complet, avec ses exercices :</b><br>« Excel, les formules essentielles » · lien en bio</div>
</div>
""")

S[11] = ("dark", f"""
<div style="text-align:center">
  <img class="logo" src="{LOGO}" style="width:220px;height:220px;border-radius:36px">
  <div class="kicker" style="margin-top:30px">Ne rate pas la suivante</div>
  <h1 style="font-size:88px">Abonne-<span class="hl">toi</span></h1>
  <p class="lead" style="font-size:40px;margin-top:30px">Excel, du débutant à l'expert :<br>une astuce utile à chaque leçon.</p>
  <div class="card" style="margin-top:34px;padding:26px;font-size:34px;line-height:1.55">👍 J'aime · 💬 Commente tes réponses<br>🔔 <b class="hl">Abonne-toi</b> pour la prochaine leçon</div>
  <p class="lead" style="margin-top:26px;font-size:30px">Actu-Basics Excel · Éveiller par les chiffres.</p>
</div>
""")

# Voix (Qwen3, DEC-043) : morceaux d'au moins quatre mots, majuscule au début, fin par . ! ? (DEC-044).
V = {
1: ["Ta formule marche en C deux, mais plus du tout une fois recopiée ?",
    "Le coupable, c'est la référence relative.", "La solution tient en un seul signe, le dollar."],
2: ["Définition. Une référence relative, comme B deux, est retenue par sa position par rapport à la formule.",
    "Quand on recopie la formule, elle se décale d'autant.",
    "Une référence absolue, comme dollar E dollar un, fige la colonne et la ligne.",
    "Recopiée où l'on veut, elle désigne toujours la même cellule."],
3: ["L'image à retenir, c'est un itinéraire ou une adresse.",
    "B deux, c'est un itinéraire, comme la case juste à gauche. Il change avec le point de départ.",
    "Dollar E dollar un, c'est une adresse. Elle est la même pour tout le monde.",
    "Une valeur que toutes les lignes partagent, comme un taux ou un total, mérite une adresse."],
4: ["Exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "On calcule une taxe de neuf pour cent sur chaque prime. Le taux est en E un.",
    "En C deux, B deux fois E un donne quatre cents fois neuf pour cent, soit trente-six euros.",
    "Recopiée en C trois, la formule devient B trois fois E deux.",
    "Or E deux est vide. Le résultat tombe à zéro, sans aucune alerte."],
5: ["La correction consiste à figer le taux avec des dollars.",
    "On écrit B deux fois dollar E dollar un, puis on recopie.",
    "Trois cents fois neuf pour cent donnent vingt-sept euros. Cinq cents donnent quarante-cinq euros. Huit cents donnent soixante-douze euros.",
    "B deux suit chaque ligne, et dollar E dollar un reste sur le taux."],
6: ["Le geste à connaître, c'est la touche F quatre.",
    "Clique dans la référence, dans la barre de formule, puis appuie sur F quatre.",
    "Le premier appui fige tout. Le deuxième fige seulement la ligne. Le troisième fige seulement la colonne.",
    "Sur certains ordinateurs portables, il faut appuyer sur Fonction et F quatre."],
7: ["Deuxième exemple résolu, la part de chaque prime dans le total.",
    "En B six, la somme de B deux à B cinq donne deux mille euros.",
    "En D deux, on écrit B deux divisé par dollar B dollar six, puis on recopie.",
    "Trois cents divisé par deux mille donne quinze pour cent.",
    "Les quatre parts font bien cent pour cent."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, oublier le dollar. La recopie vise une case vide, et le résultat tombe à zéro.",
    "Deuxième erreur, mettre des dollars partout. Chaque ligne reprend alors la prime de B deux.",
    "Troisième erreur, taper le taux dans la formule. S'il change, il faut réécrire chaque formule."],
9: ["À toi ! Convertis des montants en euros en francs.", "Le taux, six cent cinquante-cinq virgule neuf cinq sept, est en E un.",
    "Un. Quelle formule écris-tu en C deux, pour la recopier jusqu'en C quatre ?",
    "Deux. Combien affiche la cellule C quatre ?", "Trois. Avec B deux fois E un, que vaut C trois ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.", "Un. On écrit B deux fois dollar E dollar un, car le taux est partagé par toutes les lignes.",
     "Deux. Quarante fois six cent cinquante-cinq virgule neuf cinq sept donnent vingt-six mille deux cent trente-huit francs, et vingt-huit centimes.",
     "Trois. La formule devient B trois fois E deux, et E deux est vide. On obtient zéro.",
     "À retenir. Une valeur que toutes les lignes partagent se fige avec la touche F quatre."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
