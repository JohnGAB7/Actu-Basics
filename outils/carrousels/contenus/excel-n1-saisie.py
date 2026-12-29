# Carrousel Excel (FR) de rattrapage, Niveau 1, leçon 3 « Saisir et modifier des données » (03/01/2027, 19 h ;
# vidéo du Niveau 1 déjà sortie). Notions utilisées : leçons 1 et 2 (interface, cellule active, adresses, barre de formule).
# Source : labs/contenus/excel/xl-1-03/s01.yaml. Exemple fictif.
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


G = "<span style='float:left'>{}</span>"

S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Bien saisir dès le départ</div>
<h1 style="font-size:72px;max-width:720px">Trois prix… et une somme qui <span class="hl">refuse</span> de marcher&nbsp;?</h1>
<div style="margin-top:36px">{feuille([(1, [("Produit", ""), ("Prix", "")]), (2, [("Stylo", ""), (G.format("4,90 €"), "err")]), (3, [("Cahier", ""), (G.format("1,20 €"), "err")]), (4, [("Gomme", ""), (G.format("2,75 €"), "err")])], entete=("A", "B"), larg=(300, 240))}</div>
<p class="lead" style="margin-top:28px">Le « € » tapé à la main transforme chaque prix en <b class="hl">texte</b>. La structure se joue dès la saisie.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions · leçon 3</div>
<h2>Une liste bien construite</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
  <div class="card" style="padding:20px 28px"><div class="lab">Observation (enregistrement)</div><div style="font-size:31px">une <b>ligne</b> : une vente, un contrat, un client.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Caractéristique (champ)</div><div style="font-size:31px">une <b>colonne</b> : Date, Agence, Produit, Quantité.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">En-têtes</div><div style="font-size:31px">sur la <b>première ligne</b>, descriptifs et <b>uniques</b>.</div></div>
</div>
<p class="lead" style="margin-top:24px">Simplement : une fiche par ligne, une rubrique par colonne.</p>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · saisir et valider</div>
<h2 style="font-size:56px">Quatre touches à connaître.</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:34px">
  <div class="card" style="padding:22px 30px;font-size:32px">{touche("Entrée")} valide et <b>descend</b> d'une cellule</div>
  <div class="card" style="padding:22px 30px;font-size:32px">{touche("Tab")} valide et va <b>à droite</b></div>
  <div class="card" style="padding:22px 30px;font-size:32px">{touche("F2")} modifie la cellule sans tout retaper</div>
  <div class="card" style="padding:22px 30px;font-size:32px">{touche("Ctrl")} + {touche("Z")} <b>annule</b> la dernière action</div>
</div>
<p class="note" style="margin-top:20px">F2 et Ctrl + Z sous Windows ; les raccourcis varient sur Mac et sur le Web.</p>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · corriger puis annuler</div>
<h2 style="font-size:54px">Liège, Stylo : 45 devient 46… puis Ctrl + Z</h2>
<div style="margin-top:22px">{feuille([(1, [("Agence", ""), ("Produit", ""), ("Quantité", "")]), (2, [("Liège", ""), ("Stylo", ""), ("45 → 46", "ok")]), (3, [("Namur", ""), ("Cahier", ""), ("30", "")])], entete=("A", "B", "C"), larg=(220, 220, 220))}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:20px">
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">1</span> On saisit 46, puis Entrée : la cellule vaut <b>46</b>.</div>
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">2</span> Ctrl + Z défait cette saisie : retour à <b class="hl">45</b>.</div>
</div>
<p class="note" style="margin-top:14px">Le reste du tableau n'a pas bougé. Exemple fictif.</p>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · l'unité au bon endroit</div>
<h2 style="font-size:56px">Le « € » va dans l'en-tête.</h2>
<div style="margin-top:24px">{feuille([(1, [("Produit", ""), ("Prix (€)", "ok")]), (2, [("Stylo", ""), ("4,90", "")]), (3, [("Cahier", ""), ("1,20", "")]), (4, [("Gomme", ""), ("2,75", "")])], entete=("A", "B"), larg=(300, 240))}</div>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.5">Des nombres seuls, alignés à droite : la somme marche.<br>4,90 + 1,20 + 2,75 = <b class="hl">8,85</b>
<div class="note">Le symbole € s'affichera plus tard grâce au format monétaire (leçon 4).</div></div>
""")

S[6] = ("light", """
<div class="kicker">La méthode</div>
<h2>Saisir proprement une liste.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:32px">
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">1</span> Des <b>en-têtes uniques</b> sur la ligne 1, l'unité entre parenthèses.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">2</span> Une <b>observation par ligne</b>, validée avec Tab puis Entrée.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">3</span> Corriger avec F2 ou la barre de formule ; annuler avec Ctrl + Z.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">4</span> Contrôler : nombres et dates <b>alignés à droite</b>.</div>
</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Un fichier de fiches.</h2>
<div style="display:flex;gap:16px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:64px">🗂️</div><div style="font-weight:800;font-size:30px;margin-top:8px">Une fiche</div><div class="note">= une ligne</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:64px">🏷️</div><div style="font-weight:800;font-size:30px;margin-top:8px">Une rubrique</div><div class="note">= une colonne</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:64px">🚫</div><div style="font-weight:800;font-size:30px;margin-top:8px">Pas de trou</div><div class="note">aucune ligne vide</div></div>
</div>
<p class="lead" style="margin-top:36px">Une fiche manquante au milieu, et Excel croit que le fichier <b class="hl">s'arrête là</b>.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les dès le début.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("12 pièces", "12, et l'en-tête Quantité (pièces)", "Avec le mot, la cellule devient du texte.")}
{piege("Une ligne vide pour aérer", "Aucune ligne vide au milieu", "Excel croit que le tableau s'arrête là.")}
{piege("Des cellules fusionnées", "Aucune fusion dans les données", "Le tri et le filtre ne marchent plus bien.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions rapides.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Une quantité vaut 30. Tu saisis 32, Entrée, puis Ctrl + Z. Que vaut-elle&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Tu es en B2, tu saisis un nom et tu appuies sur Tab. Quelle est la cellule active&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Un tableau a une colonne sans en-tête, une ligne vide en ligne 5 et des « 12 pièces ». Cite les trois corrections.</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">30</div><div class="note" style="margin-top:2px">Ctrl + Z défait la saisie de 32.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">C2</div><div class="note" style="margin-top:2px">Tab valide et va d'une cellule à droite.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:30px;font-weight:700">Un en-tête unique · supprimer la ligne vide · saisir 12 et écrire Quantité (pièces)</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Une ligne = une observation, une colonne = une caractéristique,<br>l'unité dans l'en-tête.</div>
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
# Voix (Qwen3, DEC-043) : morceaux d'au moins quatre mots, majuscule au début, fin par . ! ? (DEC-044).
V = {
1: ["Trois prix, et une somme qui refuse de marcher ?",
    "Le symbole euro tapé à la main transforme chaque prix en texte.",
    "La structure d'un tableau se joue dès la saisie."],
2: ["Définitions. Une observation, ou enregistrement, est une ligne. Par exemple une vente, un contrat ou un client.",
    "Une caractéristique, ou champ, est une colonne. Par exemple la date, l'agence, le produit ou la quantité.",
    "Les en-têtes sont sur la première ligne. Ils sont descriptifs et uniques.",
    "Plus simplement, on range une fiche par ligne et une rubrique par colonne."],
3: ["Premier exemple résolu. Voici quatre touches à connaître.",
    "La touche Entrée valide la saisie et descend d'une cellule.",
    "La touche Tabulation valide et va d'une cellule à droite.",
    "La touche F deux modifie la cellule sans tout retaper.",
    "Et Contrôle plus Z annule la dernière action. Sur Mac et sur le Web, ces raccourcis varient."],
4: ["Deuxième exemple résolu, corriger puis annuler.",
    "Pour l'agence de Liège, la quantité de stylos vaut quarante-cinq.",
    "On saisit quarante-six, puis on appuie sur Entrée. La cellule vaut quarante-six.",
    "Ensuite, Contrôle plus Z défait cette saisie. La quantité revient à quarante-cinq, et le reste du tableau n'a pas bougé."],
5: ["Troisième exemple résolu, l'unité au bon endroit.",
    "On écrit l'en-tête Prix, avec l'euro entre parenthèses, et on saisit les nombres seuls.",
    "Les prix s'alignent à droite. Ce sont des nombres, et la somme marche.",
    "Quatre virgule quatre-vingt-dix plus un virgule vingt plus deux virgule soixante-quinze donne huit virgule quatre-vingt-cinq.",
    "Le symbole euro s'affichera plus tard, grâce au format monétaire de la leçon quatre."],
6: ["Voici la méthode, en quatre étapes.",
    "Un, des en-têtes uniques sur la ligne un, avec l'unité entre parenthèses.",
    "Deux, une observation par ligne, validée avec Tabulation puis Entrée.",
    "Trois, corriger avec F deux ou la barre de formule, et annuler avec Contrôle plus Z.",
    "Quatre, contrôler que les nombres et les dates sont alignés à droite."],
7: ["Pour t'en souvenir, pense à un fichier de fiches.",
    "Une fiche correspond à une ligne, et une rubrique à une colonne.",
    "S'il manque une fiche au milieu, Excel croit que le fichier s'arrête là."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, taper douze pièces. Avec le mot, la cellule devient du texte. Saisis douze, et écris l'unité dans l'en-tête.",
    "Deuxième erreur, laisser une ligne vide pour aérer. Excel croit que le tableau s'arrête là.",
    "Troisième erreur, fusionner des cellules dans les données. Le tri et le filtre ne marchent plus bien."],
9: ["À toi ! Voici trois questions rapides.",
    "Un. Une quantité vaut trente. Tu saisis trente-deux, tu appuies sur Entrée, puis sur Contrôle plus Z. Que vaut-elle ?",
    "Deux. Tu es en B deux, tu saisis un nom et tu appuies sur Tabulation. Quelle est la cellule active ?",
    "Trois. Un tableau a une colonne sans en-tête, une ligne vide en ligne cinq et des quantités écrites douze pièces. Cite les trois corrections.",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Elle vaut trente, car Contrôle plus Z défait la saisie de trente-deux.",
     "Deux. La cellule active est C deux, car Tabulation va d'une cellule à droite.",
     "Trois. On donne un en-tête unique à la colonne, on supprime la ligne vide, et on saisit douze avec l'en-tête Quantité, pièces.",
     "À retenir. Une ligne est une observation, une colonne est une caractéristique, et l'unité va dans l'en-tête."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
