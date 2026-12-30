# Carrousel Excel (FR) de rattrapage, Niveau 1, leçon 6 « Références et premier calcul » (06/01/2027, 19 h ;
# vidéo du Niveau 1 déjà sortie). Notions utilisées : leçons 1 à 5 (cellules, saisie, formats, poignée de recopie).
# Source : labs/contenus/excel/xl-1-06/s01.yaml. Données fictives.
TAG = "EXCEL · NIVEAU 1"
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





def touche(k):
    return ("<span class='mono' style='display:inline-block;border:2px solid #9AA3B5;border-bottom-width:5px;border-radius:10px;"
            f"padding:2px 14px;background:#fff;color:#0B1526;font-weight:800'>{k}</span>")



S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Ta première formule</div>
<h1 style="font-size:72px;max-width:720px">Tu tapes 13,50 à la main… et la quantité <span class="hl">change</span>&nbsp;?</h1>
<div style="display:flex;gap:18px;margin-top:36px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">Saisi à la main</div><div class="mono" style="font-size:40px;font-weight:800;color:#E5484D">13,50</div><div class="note">reste faux</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">Formule</div><div class="mono hl" style="font-size:40px;font-weight:800">=B2*C2</div><div class="note">se met à jour</div></div>
</div>
<p class="lead" style="margin-top:30px">Une formule <b class="hl">recalcule</b> dès qu'une donnée change.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions · leçon 6</div>
<h2>Formule et référence</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px"><div class="lab">Formule</div><div style="font-size:30px">une expression qui commence par <b class="mono">=</b> et qu'Excel calcule : <span class="mono">=B2*C2</span>.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Référence relative · B2</div><div style="font-size:30px">se <b>décale</b> comme la recopie : une ligne plus bas, <span class="mono">B3</span>.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Référence absolue · $F$1</div><div style="font-size:30px">le <b class="mono">$</b> la <b>bloque</b> : elle ne bouge pas. Touche <b>F4</b> sous Windows.</div></div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · le premier calcul</div>
<h2 style="font-size:56px">3 stylos à 4,50 €</h2>
<div style="margin-top:24px">{barre("D2", "=B2*C2")}</div>
<div class="card" style="margin-top:16px;font-size:32px;line-height:1.6">3 × 4,50 = <b class="hl">13,50</b>.</div>
<div class="card" style="margin-top:16px;font-size:32px;line-height:1.6">On change B2 en <b>4</b> : D2 devient 4 × 4,50 = <b class="hl">18,00</b>, sans rien réécrire.</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · recopier vers le bas</div>
<h2 style="font-size:56px">Une formule pour toutes les lignes</h2>
<div style="margin-top:20px">{feuille([(1, [("Produit", ""), ("Quantité", ""), ("Prix", ""), ("Total", "")]), (2, [("Stylo", ""), ("3", ""), ("4,50", ""), ("13,50", "ok")]), (3, [("Cahier", ""), ("2", ""), ("1,20", ""), ("2,40", "ok")]), (4, [("Gomme", ""), ("5", ""), ("2,75", ""), ("13,75", "ok")])], entete=("A", "B", "C", "D"), larg=(180, 160, 130, 150))}</div>
<div style="margin-top:16px">{barre("D3", "=B3*C3")}</div>
<div class="card" style="margin-top:14px;font-size:29px;line-height:1.55">En D3, la formule recopiée devient <span class="mono">=B3*C3</span> : 2 × 1,20 = 2,40. En D4 : 5 × 2,75 = 13,75.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · un taux fixe</div>
<h2 style="font-size:56px">10 % en F1, pour toutes les lignes</h2>
<div style="margin-top:24px">{barre("D2", "=B2*C2*(1+$F$1)")}</div>
<div class="card" style="margin-top:16px;font-size:31px;line-height:1.6">3 × 4,50 × 1,10 = <b class="hl">14,85</b>.</div>
<div class="card" style="margin-top:16px;font-size:30px;line-height:1.55">Recopiée en D3 : <span class="mono">=B3*C3*(1+$F$1)</span>. B et C suivent la ligne, <b>$F$1 reste</b>.</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · le $ oublié</div>
<h2 style="font-size:56px">Sans $, le taux devient 0</h2>
<div style="margin-top:22px">{barre("D3", "=B3*C3*(1+F2)")}</div>
<div class="card" style="margin-top:16px;font-size:30px;line-height:1.6">La référence <b>F1</b> a glissé en <b>F2</b>, une cellule vide qui vaut 0.<br>2 × 1,20 × (1 + 0) = <b style="color:#E5484D">2,40</b> au lieu de 2 × 1,20 × 1,10 = <b class="hl">2,64</b>.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Un chemin ou une adresse.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🧭</div><div style="font-weight:800;font-size:30px">B2</div><div class="note">« deux cases à gauche » : le chemin suit la recopie</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">📍</div><div style="font-weight:800;font-size:30px">$F$1</div><div class="note">une adresse fixe : on y retourne toujours</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("B2*C2", "=B2*C2", "Sans le =, Excel garde du texte.")}
{piege("=B2*C2*(1+F1)", "=B2*C2*(1+$F$1)", "Recopié, F1 glisse vers une cellule vide.")}
{piege("=B2*C2*1+$F$1", "=B2*C2*(1+$F$1)", "Sans parenthèses, on ajoute 0,1 au lieu d'appliquer 10 %.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">1</span><div>B2 = <b class="mono">4</b>, C2 = <b class="mono">2,50</b>. Que donne <span class="mono">=B2*C2</span>&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">2</span><div><span class="mono">=A1+B1</span> en C1, recopiée en C2. Que devient la formule&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">3</span><div>F1 = <b class="mono">20 %</b>. <span class="mono">=B2*(1+$F$1)</span> est recopiée en ligne 3, où B3 = <b class="mono">50</b>. Résultat&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">10</div><div class="note" style="margin-top:2px">4 × 2,50 = 10.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700"><span class="mono">=A2+B2</span></div><div class="note" style="margin-top:2px">Les références relatives descendent d'une ligne.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">60</div><div class="note" style="margin-top:2px">=B3*(1+$F$1) : 50 × 1,20 = 60.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Une formule commence par =.<br>Relative suit la recopie, $ bloque.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:24px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 1 complet, avec ses exercices :<br>« Excel, les fondations » ·</b><br>lien en bio</div>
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
1: ["Tu tapes treize euros cinquante à la main, et la quantité change ?",
    "Le nombre tapé reste faux. Une formule, elle, recalcule dès qu'une donnée change."],
2: ["Définitions. Une formule est une expression qui commence par le signe égal, et qu'Excel calcule.",
    "Une référence relative, comme B deux, se décale comme la recopie. Une ligne plus bas, elle devient B trois.",
    "Une référence absolue, comme dollar F dollar un, est bloquée par le signe dollar. Elle ne bouge pas.",
    "Sous Windows, la touche F quatre ajoute les signes dollar pendant l'écriture de la formule."],
3: ["Premier exemple résolu, trois stylos à quatre euros cinquante.",
    "En D deux, on écrit égal B deux fois C deux. Trois fois quatre virgule cinquante donne treize virgule cinquante.",
    "On change B deux en quatre. D deux devient quatre fois quatre virgule cinquante, soit dix-huit, sans rien réécrire."],
4: ["Deuxième exemple résolu, recopier vers le bas.",
    "On tire la poignée de D deux jusqu'en D quatre. Une seule formule sert pour toutes les lignes.",
    "En D trois, la formule devient B trois fois C trois. Deux fois un virgule vingt donne deux virgule quarante.",
    "En D quatre, cinq fois deux virgule soixante-quinze donne treize virgule soixante-quinze."],
5: ["Troisième exemple résolu, un taux fixe de dix pour cent, rangé en F un.",
    "En D deux, on écrit B deux fois C deux, fois, entre parenthèses, un plus dollar F dollar un.",
    "Trois fois quatre virgule cinquante fois un virgule dix donne quatorze virgule quatre-vingt-cinq.",
    "Recopiée vers le bas, la formule fait suivre B et C, mais dollar F dollar un reste en place."],
6: ["Quatrième exemple résolu, le signe dollar oublié.",
    "Sans dollar, la référence F un glisse en F deux à la recopie. F deux est vide, elle vaut zéro.",
    "On obtient deux fois un virgule vingt fois un, soit deux virgule quarante.",
    "Le bon résultat était deux fois un virgule vingt fois un virgule dix, soit deux virgule soixante-quatre."],
7: ["Pour t'en souvenir, pense à un chemin ou à une adresse.",
    "B deux est un chemin, deux cases à gauche par exemple. Le chemin suit la recopie.",
    "Dollar F dollar un est une adresse fixe. On y retourne toujours."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, oublier le signe égal. Sans lui, Excel garde du texte.",
    "Deuxième erreur, oublier les signes dollar sur la cellule du taux. Recopiée, la référence glisse vers une cellule vide.",
    "Troisième erreur, oublier les parenthèses. On ajoute alors zéro virgule un, au lieu d'appliquer dix pour cent."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. B deux vaut quatre, et C deux vaut deux virgule cinquante. Que donne égal B deux fois C deux ?",
    "Deux. La formule A un plus B un, écrite en C un, est recopiée en C deux. Que devient-elle ?",
    "Trois. F un vaut vingt pour cent. La formule B deux fois un plus dollar F dollar un est recopiée en ligne trois, où B trois vaut cinquante. Quel est le résultat ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Quatre fois deux virgule cinquante donne dix.",
     "Deux. Les références relatives descendent d'une ligne. La formule devient A deux plus B deux.",
     "Trois. La formule devient B trois fois un plus dollar F dollar un. Cinquante fois un virgule vingt donne soixante.",
     "À retenir. Une formule commence par égal. La référence relative suit la recopie, et le dollar bloque."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
