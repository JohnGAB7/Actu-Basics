# Carrousel Excel (FR) de rattrapage, Niveau 2, compétence 1 « Opérateurs et priorité des calculs » (31/12/2026, 12 h ;
# vidéo du Niveau 2 sortie le 26/12). Notions : Niveau 1 (cellules, références, saisie d'une formule).
# Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
TAG = "EXCEL · NIVEAU 2"
CHAINE = "excel-fr"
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


def piege(faux, vrai, pourquoi):
    return f"""<div class="card" style="padding:24px 32px">
<div class="wrong" style="font-size:34px"><span class="mark">✕</span><span class="t mono">{faux}</span></div>
<div class="right" style="font-size:34px;margin-top:10px"><span class="mark">✓</span><span class="mono">{vrai}</span></div>
<div class="note" style="margin-left:76px">{pourquoi}</div></div>"""




S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">L'ordre des calculs</div>
<h1 style="font-size:76px;max-width:720px">Pourquoi <span class="hl mono">=-2^2</span> donne <span class="hl">4</span>&nbsp;?</h1>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center"><div class="mono" style="font-size:40px">=2+3*4</div><div style="font-size:44px;font-weight:800;margin-top:8px" class="hl">14</div><div class="note">et non 20</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="mono" style="font-size:40px">=-2^2</div><div style="font-size:44px;font-weight:800;margin-top:8px" class="hl">4</div><div class="note">et non −4</div></div>
</div>
<p class="lead" style="margin-top:32px">Excel suit un ordre précis. Le connaître évite des erreurs <b class="hl">silencieuses</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 1</div>
<h2 style="font-size:58px">Les opérateurs et leur ordre</h2>
<div class="card" style="margin-top:26px;font-size:30px;line-height:1.6"><span class="mono">+ − * / ^ %</span> : additionner, soustraire, <b>multiplier</b>, <b>diviser</b>, élever à une <b>puissance</b>, diviser par 100.</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:20px">
<div class="card" style="padding:20px 30px;font-size:31px"><span class="num">1</span> Les <b>parenthèses</b></div>
<div class="card" style="padding:20px 30px;font-size:31px"><span class="num">2</span> Le signe moins devant un nombre, puis les <b>puissances</b></div>
<div class="card" style="padding:20px 30px;font-size:31px"><span class="num">3</span> Les <b>multiplications</b> et les <b>divisions</b></div>
<div class="card" style="padding:20px 30px;font-size:31px"><span class="num">4</span> Les <b>additions</b> et les <b>soustractions</b></div>
</div>
<p class="lead" style="margin-top:18px">À priorité égale : de <b>gauche à droite</b>.</p>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · la multiplication d'abord</div>
<h2 style="font-size:58px">14 ou 20&nbsp;?</h2>
<div style="margin-top:24px">{barre("A1", "=2+3*4")}</div>
<div class="card" style="margin-top:16px;font-size:32px;line-height:1.6">3 × 4 = 12, puis 2 + 12 = <b class="hl">14</b>.</div>
<div style="margin-top:22px">{barre("A2", "=(2+3)*4")}</div>
<div class="card" style="margin-top:16px;font-size:32px;line-height:1.6">Parenthèses d'abord : 2 + 3 = 5, puis 5 × 4 = <b class="hl">20</b>.</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · le signe moins</div>
<h2 style="font-size:58px">Le piège de <span class="mono">=-2^2</span></h2>
<div style="margin-top:24px">{barre("A1", "=-2^2")}</div>
<div class="card" style="margin-top:16px;font-size:32px;line-height:1.6">Le moins s'attache au 2 <b>avant</b> la puissance : (−2)² = (−2) × (−2) = <b class="hl">4</b>.</div>
<div style="margin-top:22px">{barre("A2", "=-(2^2)")}</div>
<div class="card" style="margin-top:16px;font-size:32px;line-height:1.6">Pour obtenir −4 : la puissance entre parenthèses, 2² = 4, puis le moins : <b class="hl">−4</b>.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · une remise</div>
<h2 style="font-size:54px">Prime de 400 €, remise de 10 %</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:14px">{feuille([(1, [("Prime", ""), ("Remise", ""), ("À payer", "")]), (2, [("400", ""), ("10%", ""), ("360", "ok")])], entete=("B", "C", "D"), larg=(200, 200, 220))}</div>
<div style="margin-top:18px">{barre("D2", "=B2*(1-C2)")}</div>
<div class="card" style="margin-top:14px;font-size:30px;line-height:1.55">1 − 10 % = 0,9, puis 400 × 0,9 = <b class="hl">360</b>.
<div class="note">Sans parenthèses, <span class="mono">=B2*1-C2</span> donne 400 × 1 − 0,1 = 399,9.</div></div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · de gauche à droite</div>
<h2 style="font-size:58px">Que vaut <span class="mono">=12/3*2</span>&nbsp;?</h2>
<div style="margin-top:24px">{barre("A1", "=12/3*2")}</div>
<div class="card" style="margin-top:18px;font-size:32px;line-height:1.6">Division et multiplication ont la même priorité : on lit de gauche à droite.<br>12 ÷ 3 = 4, puis 4 × 2 = <b class="hl">8</b>.
<div class="note">Et non 12 ÷ 6 = 2. Pour diviser par 3 × 2, écris <span class="mono">=12/(3*2)</span>.</div></div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Un escalier à quatre marches.</h2>
<div style="display:flex;align-items:flex-end;gap:12px;margin-top:44px;height:330px">
  <div class="card" style="flex:1;height:100%;text-align:center;padding:20px 10px"><div style="font-size:40px;font-weight:800" class="mono">( )</div><div class="note">1. parenthèses</div></div>
  <div class="card" style="flex:1;height:78%;text-align:center;padding:20px 10px"><div style="font-size:40px;font-weight:800" class="mono">^</div><div class="note">2. puissances</div></div>
  <div class="card" style="flex:1;height:56%;text-align:center;padding:20px 10px"><div style="font-size:40px;font-weight:800" class="mono">* /</div><div class="note">3. produits</div></div>
  <div class="card" style="flex:1;height:36%;text-align:center;padding:20px 10px"><div style="font-size:40px;font-weight:800" class="mono">+ −</div><div class="note">4. sommes</div></div>
</div>
<p class="lead" style="margin-top:30px">On descend toujours l'escalier depuis le haut. Dans le doute : <b class="hl">des parenthèses</b>.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("=B2*1-C2", "=B2*(1-C2)", "Sans parenthèses, la remise n'est pas appliquée à la prime.")}
{piege("=-2^2 donne −4", "=-2^2 donne 4", "Le moins passe avant la puissance.")}
{piege("=12/3*2 donne 2", "=12/3*2 donne 8", "Même priorité : de gauche à droite.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Que renvoie <span class="mono">=10-2*3</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Que renvoie <span class="mono">=(10-2)*3</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Que renvoie <span class="mono">=2^3*2</span>&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">4</div><div class="note" style="margin-top:2px">2 × 3 = 6 d'abord, puis 10 − 6 = 4.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">24</div><div class="note" style="margin-top:2px">Parenthèses : 10 − 2 = 8, puis 8 × 3 = 24.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">16</div><div class="note" style="margin-top:2px">Puissance : 2³ = 8, puis 8 × 2 = 16.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Parenthèses, puissances, produits, sommes.<br>À égalité, de gauche à droite.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:24px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 2 complet, avec ses exercices :<br>« Excel, formules essentielles » ·</b><br>lien en bio</div>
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
1: ["Pourquoi la formule moins deux puissance deux donne-t-elle quatre ?",
    "Et pourquoi deux plus trois fois quatre donne quatorze, et non vingt ?",
    "Excel suit un ordre précis. Le connaître évite des erreurs silencieuses."],
2: ["Définition. Un opérateur indique à Excel quel calcul faire entre deux valeurs.",
    "Le plus additionne, le moins soustrait, l'astérisque multiplie, la barre oblique divise, l'accent circonflexe élève à une puissance, et le signe pour cent divise par cent.",
    "Excel calcule d'abord les parenthèses, puis le signe moins devant un nombre et les puissances.",
    "Viennent ensuite les multiplications et les divisions, et enfin les additions et les soustractions.",
    "À priorité égale, il va de gauche à droite."],
3: ["Premier exemple résolu. Deux plus trois fois quatre.",
    "La multiplication passe d'abord. Trois fois quatre donne douze, puis deux plus douze donne quatorze.",
    "Avec des parenthèses, deux plus trois donne cinq, puis cinq fois quatre donne vingt."],
4: ["Deuxième exemple, le piège du signe moins.",
    "Dans moins deux puissance deux, le moins s'attache au deux avant la puissance.",
    "On calcule moins deux fois moins deux, ce qui donne quatre.",
    "Pour obtenir moins quatre, on met la puissance entre parenthèses. Deux au carré donne quatre, puis le moins donne moins quatre."],
5: ["Troisième exemple, avec Actu-Basics Assurance, une entreprise fictive.",
    "La prime vaut quatre cents euros, avec une remise de dix pour cent.",
    "En D deux, on écrit B deux fois, entre parenthèses, un moins C deux.",
    "Un moins dix pour cent donne zéro virgule neuf, puis quatre cents fois zéro virgule neuf donne trois cent soixante euros.",
    "Sans les parenthèses, Excel calcule quatre cents fois un, moins zéro virgule un, soit trois cent quatre-vingt-dix-neuf virgule neuf."],
6: ["Quatrième exemple. Que vaut douze divisé par trois, fois deux ?",
    "La division et la multiplication ont la même priorité. On lit donc de gauche à droite.",
    "Douze divisé par trois donne quatre, puis quatre fois deux donne huit.",
    "Pour diviser par trois fois deux, il faut écrire des parenthèses autour de trois fois deux."],
7: ["Pour t'en souvenir, imagine un escalier à quatre marches.",
    "En haut, les parenthèses. Puis les puissances, puis les produits, et en bas les sommes.",
    "On descend toujours l'escalier depuis le haut. Et dans le doute, on ajoute des parenthèses."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, oublier les parenthèses autour de un moins C deux. La remise n'est alors pas appliquée à la prime.",
    "Deuxième erreur, croire que moins deux puissance deux donne moins quatre. Le moins passe avant la puissance, et on obtient quatre.",
    "Troisième erreur, croire que douze divisé par trois fois deux donne deux. À priorité égale, on va de gauche à droite, et on obtient huit."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. Que renvoie dix moins deux fois trois ?",
    "Deux. Que renvoie, entre parenthèses, dix moins deux, le tout fois trois ?",
    "Trois. Que renvoie deux puissance trois, fois deux ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Deux fois trois donne six d'abord, puis dix moins six donne quatre.",
     "Deux. Les parenthèses d'abord, dix moins deux donne huit, puis huit fois trois donne vingt-quatre.",
     "Trois. La puissance d'abord, deux au cube donne huit, puis huit fois deux donne seize.",
     "À retenir. Parenthèses, puissances, produits, puis sommes. Et à égalité, de gauche à droite."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
