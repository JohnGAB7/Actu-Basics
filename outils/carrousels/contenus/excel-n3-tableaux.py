# Carrousel Excel (FR) de rattrapage, Niveau 3, compétence 2 « Les tableaux structurés » (12/01/2027, 19 h ; vidéo du
# Niveau 3 déjà sortie). Notions : Niveaux 1 et 2, compétence 1 du Niveau 3. Actu-Basics Assurance, entreprise fictive.
TAG = "EXCEL · NIVEAU 3"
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
<div class="kicker" style="max-width:640px">Les tableaux structurés</div>
<h1 style="font-size:72px;max-width:720px">Tu ajoutes une ligne… et ta SOMME <span class="hl">l'oublie</span>&nbsp;?</h1>
<div style="margin-top:30px">{barre("C7", "=SOMME(C2:C5)")}</div>
<div class="card" style="margin-top:16px;font-size:30px">La nouvelle prime, en ligne 6, est hors de la plage C2:C5.</div>
<p class="lead" style="margin-top:22px">Un <b class="hl">tableau structuré</b> grandit tout seul, et ses formules aussi.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 2</div>
<h2 style="font-size:56px">Une plage qui se gère seule</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="card" style="padding:20px 28px"><div class="lab">Tableau structuré</div><div style="font-size:29px">une plage <b>nommée</b>, gérée comme un tout : <b>Ctrl + T</b>, ou Insertion › Tableau.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Il grandit seul</div><div style="font-size:29px">une ligne saisie juste dessous entre dans le tableau.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Référence structurée</div><div style="font-size:29px">une colonne désignée par son nom : <span class="mono">Ventes[Primes]</span>.</div></div>
</div>
""")

S[3] = ("dark", """
<div class="kicker">Exemple résolu 1 · créer le tableau</div>
<h2 style="font-size:56px">Trois gestes</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px"><span class="num">1</span> Clic dans la plage, <b>sans ligne vide</b>.</div>
  <div class="card" style="padding:20px 28px;font-size:30px"><span class="num">2</span> <b>Ctrl + T</b>, case « Mon tableau comporte des en-têtes » cochée.</div>
  <div class="card" style="padding:20px 28px;font-size:30px"><span class="num">3</span> Onglet <b>Création de tableau</b> › Nom : <span class="mono hl">Ventes</span>.</div>
</div>
<p class="lead" style="margin-top:24px">Un nom qui dit ce que le tableau contient.</p>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · la somme qui suit</div>
<h2 style="font-size:56px">Ventes[Primes]</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:12px">{barre("E2", "=SOMME(Ventes[Primes])")}</div>
<div class="card" style="margin-top:14px;font-size:30px;line-height:1.6">400 + 900 + 250 + 300 = <b>1 850</b>.<br>On saisit 600 sur la ligne suivante : <b class="hl">2 450</b>, sans toucher à la formule.</div>
<div class="card" style="margin-top:14px;font-size:28px">Avec <span class="mono">=SOMME(C2:C5)</span>, on serait resté à 1 850.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · la colonne calculée</div>
<h2 style="font-size:56px">Une formule, toute la colonne</h2>
<div style="margin-top:22px">{barre("D2", "=[@Primes]*1,1")}</div>
<div class="card" style="margin-top:16px;font-size:30px;line-height:1.6"><span class="mono">[@Primes]</span> : la prime <b>de la même ligne</b>.<br>Excel remplit toute la colonne : 400 × 1,1 = <b class="hl">440</b>, 900 × 1,1 = 990…</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · la ligne vide</div>
<h2 style="font-size:56px">Un tableau coupé en deux</h2>
<div style="margin-top:18px">{feuille([(1, [("Contrat", ""), ("Primes", "")]), (2, [("C01", "ok"), ("400", "ok")]), (3, [("C02", "ok"), ("900", "ok")]), (4, [("", "err"), ("", "err")]), (5, [("C03", ""), ("250", "")])], entete=("A", "B"), larg=(200, 200))}</div>
<div class="card" style="margin-top:14px;font-size:29px;line-height:1.5">Ctrl + T ne prend que les lignes 1 à 3 : la ligne vide arrête la plage. <b>Supprime-la d'abord.</b></div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Un tiroir extensible.</h2>
<div class="card" style="margin-top:36px;font-size:31px;line-height:1.7">Une plage, c'est une boîte de taille fixe.<br>Un tableau structuré, c'est un <b class="hl">tiroir qui s'allonge</b> à chaque ajout, avec une étiquette : son nom.</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Une ligne vide dans la plage", "Aucune ligne vide", "Le tableau s'arrête à la ligne vide.")}
{piege("Garder le nom Tableau1", "Nommer : Ventes", "Le nom doit dire ce qu'il contient.")}
{piege("=SOMME(C2:C5)", "=SOMME(Ventes[Primes])", "La plage figée oublie les nouvelles lignes.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Ventes[Primes] contient 100, 200 et 300. On ajoute 400 juste dessous. Que vaut <span class="mono">=SOMME(Ventes[Primes])</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Sur la ligne où Primes vaut 300, que donne <span class="mono">=[@Primes]*2</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Quel raccourci crée un tableau structuré&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">1 000</div><div class="note" style="margin-top:2px">100 + 200 + 300 + 400 : la ligne ajoutée entre dans le tableau.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">600</div><div class="note" style="margin-top:2px">La prime de la même ligne : 300 × 2.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">Ctrl + T</div><div class="note" style="margin-top:2px">Ou Insertion › Tableau.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Ctrl + T, un nom clair, aucune ligne vide.<br>Ventes[Primes] suit le tableau qui grandit.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:24px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 3 complet, avec ses exercices :<br>« Excel, analyse de données » ·</b><br>lien en bio</div>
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
1: ["Tu ajoutes une ligne, et ta somme l'oublie ?",
    "La nouvelle prime, en ligne six, est hors de la plage C deux à C cinq.",
    "Un tableau structuré grandit tout seul, et ses formules aussi."],
2: ["Définition. Un tableau structuré est une plage de données nommée, qu'Excel gère comme un tout.",
    "On le crée avec Contrôle plus T, ou avec le bouton Tableau de l'onglet Insertion.",
    "Il s'agrandit tout seul dès qu'on ajoute une ligne juste en dessous.",
    "Et ses formules utilisent des références structurées, qui désignent une colonne par son nom."],
3: ["Premier exemple résolu, créer le tableau en trois gestes.",
    "Un, clique dans la plage, qui ne doit avoir aucune ligne vide.",
    "Deux, appuie sur Contrôle plus T, et garde la case des en-têtes cochée.",
    "Trois, dans l'onglet Création de tableau, donne-lui un nom, par exemple Ventes."],
4: ["Deuxième exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "La formule SOMME de Ventes, colonne Primes, donne quatre cents plus neuf cents plus deux cent cinquante plus trois cents, soit mille huit cent cinquante.",
    "On saisit six cents sur la ligne suivante. La somme passe à deux mille quatre cent cinquante, sans toucher à la formule.",
    "Avec la plage fixe C deux à C cinq, on serait resté à mille huit cent cinquante."],
5: ["Troisième exemple résolu, la colonne calculée.",
    "La notation arobase Primes désigne la prime de la même ligne.",
    "On écrit la prime de la ligne fois un virgule un. Excel remplit toute la colonne.",
    "Quatre cents fois un virgule un donne quatre cent quarante, et neuf cents donne neuf cent quatre-vingt-dix."],
6: ["Quatrième exemple résolu, la ligne vide.",
    "Une ligne vide coupe la plage en deux.",
    "Contrôle plus T ne prend alors que les lignes un à trois. Le contrat trois reste dehors.",
    "Supprime la ligne vide avant de créer le tableau."],
7: ["Pour t'en souvenir, imagine un tiroir extensible.",
    "Une plage est une boîte de taille fixe.",
    "Un tableau structuré est un tiroir qui s'allonge à chaque ajout, avec une étiquette, son nom."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, laisser une ligne vide dans la plage. Le tableau s'arrête à cette ligne.",
    "Deuxième erreur, garder le nom Tableau un. Le nom doit dire ce que le tableau contient.",
    "Troisième erreur, garder une plage figée dans les formules. Elle oublie les nouvelles lignes."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. La colonne Primes du tableau Ventes contient cent, deux cents et trois cents. On ajoute quatre cents juste dessous. Que vaut la somme ?",
    "Deux. Sur la ligne où la prime vaut trois cents, que donne la prime de la ligne fois deux ?",
    "Trois. Quel raccourci crée un tableau structuré ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Cent plus deux cents plus trois cents plus quatre cents donne mille. La ligne ajoutée entre dans le tableau.",
     "Deux. La prime de la même ligne, trois cents, fois deux, donne six cents.",
     "Trois. Contrôle plus T, ou le bouton Tableau de l'onglet Insertion.",
     "À retenir. Un tableau sans ligne vide, avec un nom clair, et des formules qui suivent quand il grandit."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
