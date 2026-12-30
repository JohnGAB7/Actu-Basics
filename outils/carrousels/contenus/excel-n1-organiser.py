# Carrousel Excel (FR) de rattrapage, Niveau 1, leçon 5 « Organiser une feuille de calcul » (05/01/2027, 19 h ;
# vidéo du Niveau 1 déjà sortie). Notions utilisées : leçons 1 à 4 (cellules, plages, saisie, formats).
# Source : labs/contenus/excel/xl-1-05/s01.yaml. Données fictives.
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
<div class="kicker" style="max-width:640px">La poignée de recopie</div>
<h1 style="font-size:72px;max-width:720px">Tu tires sous le 1… et tu obtiens <span class="hl">1, 1, 1</span>&nbsp;?</h1>
<div style="display:flex;gap:30px;margin-top:34px;align-items:flex-start">
<div>{feuille([(1, [("1", "")]), (2, [("1", "err")]), (3, [("1", "err")]), (4, [("1", "err")])], entete=("A",), larg=(200,))}</div>
<div>{feuille([(1, [("1", "")]), (2, [("2", "")]), (3, [("3", "ok")]), (4, [("4", "ok")])], entete=("B",), larg=(200,))}</div>
</div>
<p class="lead" style="margin-top:26px">Excel prolonge le <b class="hl">motif</b> que tu lui montres. Une seule cellule, c'est une copie.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions · leçon 5</div>
<h2>Trois outils pour une feuille en ordre</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px"><div class="lab">Poignée de recopie</div><div style="font-size:29px">le petit carré en bas à droite de la sélection : on la tire pour <b>recopier</b> ou <b>prolonger une série</b>.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Figer les volets</div><div style="font-size:29px">garde la ligne d'en-têtes <b>visible</b> pendant le défilement.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Tableau structuré (Ctrl + T)</div><div style="font-size:29px">des en-têtes filtrables, et le tableau <b>s'agrandit tout seul</b>.</div></div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · prolonger une série</div>
<h2 style="font-size:56px">1 et 2, puis on tire jusqu'en A5</h2>
<div style="display:flex;gap:24px;margin-top:24px;align-items:flex-start">
<div>{feuille([(1, [("1", "")]), (2, [("2", "")]), (3, [("3", "ok")]), (4, [("4", "ok")]), (5, [("5", "ok")])], entete=("A",), larg=(200,))}</div>
<div class="card" style="flex:1;font-size:30px;line-height:1.6">On sélectionne <b>A1:A2</b>, les deux cellules.<br>Le pas vaut 2 − 1 = <b>1</b>.<br>A3 = 3, A4 = 4, A5 = <b class="hl">5</b>.</div>
</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · une seule cellule</div>
<h2 style="font-size:56px">Une valeur seule est recopiée</h2>
<div style="display:flex;gap:24px;margin-top:24px;align-items:flex-start">
<div>{feuille([(1, [("Stylo", "")]), (2, [("Stylo", "ok")]), (3, [("Stylo", "ok")])], entete=("A",), larg=(200,))}</div>
<div>{feuille([(1, [("1", "")]), (2, [("1", "ok")]), (3, [("1", "ok")])], entete=("B",), larg=(160,))}</div>
</div>
<div class="card" style="margin-top:20px;font-size:30px;line-height:1.55">Depuis une seule cellule, Excel <b>recopie</b>. Pour une série, montre-lui <b>deux</b> valeurs.<br><span class="note">Une date seule, elle, avance d'un jour à chaque ligne.</span></div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · masquer une colonne</div>
<h2 style="font-size:54px">Masquer, ce n'est pas supprimer</h2>
<div class="card" style="margin-top:24px;font-size:31px;line-height:1.6">La plage <b>A1:G10</b> a 7 colonnes. On masque la colonne <b>C</b>.<br>On en <b>voit</b> 7 − 1 = 6.<br>Le classeur en <b>contient</b> toujours <b class="hl">7</b>.</div>
<div class="card" style="margin-top:18px;font-size:29px;line-height:1.55">Les données de C restent dans les calculs : <span class="mono">=SOMME(A2:G2)</span> les compte encore.</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · une feuille lisible</div>
<h2 style="font-size:56px">Des <span class="mono">####</span> et des en-têtes perdus</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="card" style="padding:20px 28px;font-size:30px"><span class="num">1</span> <span class="mono">####</span> : colonne trop étroite. <b>Double-clic</b> sur la limite droite de l'en-tête : la largeur s'ajuste.</div>
  <div class="card" style="padding:20px 28px;font-size:30px"><span class="num">2</span> <b>Affichage › Figer les volets › Figer la ligne supérieure</b> : les en-têtes restent en haut.</div>
  <div class="card" style="padding:20px 28px;font-size:30px"><span class="num">3</span> <b>Ctrl + T</b> : la plage devient un tableau structuré, avec ses filtres.</div>
</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Excel continue ta comptine.</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:36px">
  <div class="card" style="font-size:34px;text-align:center"><span class="mono">1, 2</span> → <span class="mono hl">3, 4, 5…</span></div>
  <div class="card" style="font-size:34px;text-align:center"><span class="mono">10, 20</span> → <span class="mono hl">30, 40, 50…</span></div>
  <div class="card" style="font-size:34px;text-align:center"><span class="mono">1</span> → <span class="mono hl">1, 1, 1…</span></div>
</div>
<p class="lead" style="margin-top:30px">Il ne devine pas : il <b class="hl">répète le pas</b> que tu lui montres.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Tirer depuis 1 seule cellule", "Sélectionner 2 valeurs", "Une seule cellule est recopiée, pas prolongée.")}
{piege("Colonne masquée = supprimée", "Elle est toujours là", "Ses valeurs comptent encore dans les calculs.")}
{piege("Titre fusionné sur les données", "Titre au-dessus, ligne vide", "Les cellules fusionnées gênent le tri.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">1</span><div>B1 = <b class="mono">5</b>, B2 = <b class="mono">10</b>. Tu tires B1:B2 jusqu'en B6. Que vaut B6&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">2</span><div>La plage A1:H20 ; tu masques 2 colonnes. Combien en vois-tu, et combien le classeur en garde-t-il&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">3</span><div>C1 = <b class="mono">0</b>, C2 = <b class="mono">0,5</b>. Tu tires jusqu'en C5. Que vaut C5&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">30</div><div class="note" style="margin-top:2px">Pas 10 − 5 = 5 : 5, 10, 15, 20, 25, 30.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">6 visibles, 8 dans le classeur</div><div class="note" style="margin-top:2px">A à H : 8 colonnes ; 8 − 2 = 6.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">2</div><div class="note" style="margin-top:2px">Pas 0,5 : 0 ; 0,5 ; 1 ; 1,5 ; 2.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Deux valeurs pour une série.<br>Masquer n'est pas supprimer.</div>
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
1: ["Tu tires la poignée sous le chiffre un, et tu obtiens un, un, un ?",
    "Excel prolonge le motif que tu lui montres.",
    "Depuis une seule cellule, il fait une simple copie."],
2: ["Définitions. La poignée de recopie est le petit carré en bas à droite de la sélection.",
    "En la tirant, on recopie une valeur ou une formule, ou on prolonge une série.",
    "Figer les volets garde la ligne d'en-têtes visible pendant le défilement.",
    "Et un tableau structuré, avec Contrôle plus T, donne des en-têtes filtrables. Il s'agrandit tout seul quand on ajoute une ligne."],
3: ["Premier exemple résolu, prolonger une série.",
    "A un contient un, et A deux contient deux. On sélectionne les deux cellules.",
    "Le pas vaut deux moins un, soit un.",
    "On tire la poignée jusqu'en A cinq. A trois vaut trois, A quatre vaut quatre, et A cinq vaut cinq."],
4: ["Deuxième exemple résolu, une seule cellule.",
    "Depuis le mot Stylo, ou depuis le seul nombre un, Excel recopie la même valeur.",
    "Pour obtenir une série de nombres, montre-lui deux valeurs.",
    "Une date seule, elle, avance d'un jour à chaque ligne."],
5: ["Troisième exemple résolu, masquer une colonne.",
    "La plage de A un à G dix a sept colonnes. On masque la colonne C.",
    "On en voit sept moins un, soit six. Mais le classeur en contient toujours sept.",
    "Les données de la colonne C restent dans les calculs. Une somme de A deux à G deux les compte encore."],
6: ["Quatrième exemple résolu, une feuille lisible.",
    "Des dièses à la place d'un nombre, cela veut dire que la colonne est trop étroite. Un double-clic sur la limite droite de l'en-tête ajuste la largeur.",
    "Ensuite, Affichage, Figer les volets, puis Figer la ligne supérieure. Les en-têtes restent en haut.",
    "Enfin, Contrôle plus T transforme la plage en tableau structuré, avec ses filtres."],
7: ["Pour t'en souvenir, imagine qu'Excel continue ta comptine.",
    "Un, deux, donne trois, quatre, cinq. Dix, vingt, donne trente, quarante, cinquante.",
    "Et un seul nombre donne un, un, un. Excel ne devine pas, il répète le pas que tu lui montres."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, tirer depuis une seule cellule en attendant une série. Il faut sélectionner deux valeurs.",
    "Deuxième erreur, croire qu'une colonne masquée est supprimée. Ses valeurs comptent encore dans les calculs.",
    "Troisième erreur, fusionner un titre au-dessus des données. Les cellules fusionnées gênent le tri."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. B un vaut cinq, et B deux vaut dix. Tu tires jusqu'en B six. Que vaut B six ?",
    "Deux. Dans la plage de A un à H vingt, tu masques deux colonnes. Combien en vois-tu, et combien le classeur en garde-t-il ?",
    "Trois. C un vaut zéro, et C deux vaut zéro virgule cinq. Tu tires jusqu'en C cinq. Que vaut C cinq ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Le pas vaut dix moins cinq, soit cinq. On obtient cinq, dix, quinze, vingt, vingt-cinq, puis trente.",
     "Deux. De A à H, il y a huit colonnes. Tu en vois huit moins deux, soit six, et le classeur en garde huit.",
     "Trois. Le pas vaut zéro virgule cinq. On obtient zéro, zéro virgule cinq, un, un virgule cinq, puis deux.",
     "À retenir. Deux valeurs pour une série, et masquer n'est pas supprimer."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
