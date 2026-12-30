# Carrousel Excel (FR) de rattrapage, Niveau 1, leçon 7 « Enregistrer, partager et imprimer » (07/01/2027, 19 h ;
# vidéo du Niveau 1 déjà sortie). Notions utilisées : leçons 1 à 6 (feuilles, formules, formats).
# Source : labs/contenus/excel/xl-1-07/s01.yaml. Données fictives.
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
<div class="kicker" style="max-width:640px">Livrer un classeur</div>
<h1 style="font-size:72px;max-width:720px">3 feuilles enregistrées en CSV… <span class="hl">il n'en reste qu'une</span>&nbsp;?</h1>
<div style="display:flex;gap:18px;margin-top:36px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">Avant</div><div style="font-size:34px;font-weight:700">Ventes · Calculs · Lisez-moi</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">Après le CSV</div><div style="font-size:34px;font-weight:700" class="hl">Ventes</div></div>
</div>
<p class="lead" style="margin-top:30px">Le <b class="hl">format</b> du fichier décide de ce qui survit.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions · leçon 7</div>
<h2>Trois formats de fichier</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px"><div class="lab">.xlsx</div><div style="font-size:30px">le classeur standard : feuilles, formules, mise en forme.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">.xlsm</div><div style="font-size:30px">un classeur <b>avec macros</b>. En .xlsx, les macros sont perdues.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">.csv</div><div style="font-size:30px">du texte : <b>une seule feuille</b>, les <b>valeurs</b> sans les formules, sans mise en forme.</div></div>
</div>
""")

S[3] = ("dark", """
<div class="kicker">Exemple résolu 1 · choisir le format</div>
<h2 style="font-size:56px">Trois fichiers, trois formats</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px">Un suivi à 3 feuilles → <b class="hl mono">.xlsx</b></div>
  <div class="card" style="padding:20px 28px;font-size:30px">Un classeur avec une macro → <b class="hl mono">.xlsm</b></div>
  <div class="card" style="padding:20px 28px;font-size:30px">Un export pour un autre logiciel → <b class="hl mono">.csv</b></div>
</div>
<p class="lead" style="margin-top:24px">Et <b>Enregistrer sous</b> crée une copie de travail : le fichier source reste propre.</p>
""")

S[4] = ("light", """
<div class="kicker">Exemple résolu 2 · nommer clairement</div>
<h2 style="font-size:56px">Quel fichier est le bon&nbsp;?</h2>
<div class="card" style="margin-top:26px;font-size:32px;line-height:1.7"><span class="mono" style="text-decoration:line-through;color:#E5484D">final_final2.xlsx</span><br><span class="mono hl" style="font-weight:800">Suivi_Ventes_2026-01_v01.xlsx</span></div>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.55">Le <b>projet</b>, la <b>période</b>, puis la <b>version</b>. Chacun sait laquelle ouvrir.</div>
<p class="lead" style="margin-top:22px">L'enregistrement automatique aide, mais ne remplace pas <b>Ctrl + S</b>.</p>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · ce que garde le CSV</div>
<h2 style="font-size:56px">La formule devient un nombre</h2>
<div style="margin-top:24px">{barre("D2", "=B2*C2")}</div>
<div class="card" style="margin-top:16px;font-size:31px;line-height:1.6">Dans le .xlsx : la formule, qui donne 13,50.<br>Dans le .csv : seulement <b class="hl">13,5</b>, une valeur figée.</div>
<p class="lead" style="margin-top:22px">Garde toujours ton <b>.xlsx</b> à côté de l'export.</p>
""")

S[6] = ("light", """
<div class="kicker">Exemple résolu 4 · imprimer sans surprise</div>
<h2 style="font-size:56px">Une colonne sur la page 2&nbsp;?</h2>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:26px">
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">1</span> <b>Mise en page</b> : orientation et marges.</div>
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">2</span> <b>Zone d'impression</b> : seulement la plage utile.</div>
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">3</span> <b>Aperçu</b> : titres et colonnes entiers.</div>
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">4</span> Avant de partager : feuilles masquées, commentaires, <b>aucune donnée personnelle réelle</b>.</div>
</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Le CSV est une photocopie.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">📗</div><div style="font-weight:800;font-size:30px">.xlsx</div><div class="note">l'original : formules, feuilles, couleurs</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">📄</div><div style="font-weight:800;font-size:30px">.csv</div><div class="note">la photocopie d'une page : le texte seul</div></div>
</div>
<p class="lead" style="margin-top:32px">On envoie la photocopie, mais on garde <b class="hl">l'original</b>.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("3 feuilles en .csv", "3 feuilles en .xlsx", "Le CSV ne garde que la feuille active.")}
{piege("Macros en .xlsx", "Macros en .xlsm", "En .xlsx, les macros disparaissent.")}
{piege("Imprimer sans aperçu", "Aperçu, puis imprimer", "Sinon des colonnes partent sur une autre page.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">1</span><div>Ton classeur contient une macro. Quel format choisir&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">2</span><div>Un classeur de 4 feuilles est enregistré en CSV. Combien de feuilles le fichier garde-t-il&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">3</span><div>A1 contient <span class="mono">=2*3</span>. Après un export CSV, que contient A1&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700"><span class="mono">.xlsm</span></div><div class="note" style="margin-top:2px">Le seul des trois qui garde les macros.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">1</div><div class="note" style="margin-top:2px">Seulement la feuille active.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">6</div><div class="note" style="margin-top:2px">La valeur, pas la formule : 2 × 3 = 6.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Bon format, nom clair,<br>contrôle avant partage, aperçu avant impression.</div>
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
1: ["Ton classeur de trois feuilles, enregistré en fichier texte, n'en garde plus qu'une ?",
    "Le format du fichier décide de ce qui survit."],
2: ["Définitions. Le format x l s x est celui du classeur standard, avec ses feuilles, ses formules et sa mise en forme.",
    "Le format x l s m sert pour un classeur avec des macros. Enregistré en x l s x, il les perd.",
    "Le format texte, à valeurs séparées par des virgules, stocke un tableau en texte. Il garde une seule feuille, les valeurs sans les formules, et aucune mise en forme."],
3: ["Premier exemple résolu, choisir le format.",
    "Un suivi à trois feuilles s'enregistre en x l s x. Un classeur avec une macro, en x l s m.",
    "Et un export pour un autre logiciel, en fichier texte à valeurs séparées par des virgules.",
    "La commande Enregistrer sous crée une copie de travail. Le fichier source reste propre."],
4: ["Deuxième exemple résolu, nommer clairement.",
    "Un nom comme final, final deux, ne dit pas quelle version est la bonne.",
    "Un bon nom donne le projet, la période, puis la version. Par exemple suivi ventes, janvier deux mille vingt-six, version un.",
    "L'enregistrement automatique aide, mais ne remplace pas un enregistrement régulier avec Contrôle plus S."],
5: ["Troisième exemple résolu, ce que garde le fichier texte.",
    "Dans le classeur, D deux contient la formule B deux fois C deux, qui donne treize virgule cinquante.",
    "Dans le fichier texte, il ne reste que la valeur treize virgule cinq, figée.",
    "Garde toujours ton classeur d'origine à côté de l'export."],
6: ["Quatrième exemple résolu, imprimer sans surprise.",
    "Un, dans Mise en page, choisis l'orientation et les marges. Deux, définis la zone d'impression, seulement la plage utile.",
    "Trois, regarde l'aperçu, pour vérifier que les titres et les colonnes sont entiers.",
    "Quatre, avant de partager, vérifie les feuilles masquées, les commentaires, et qu'aucune donnée personnelle réelle ne s'y trouve."],
7: ["Pour t'en souvenir, pense à une photocopie.",
    "Le classeur est l'original, avec ses formules, ses feuilles et ses couleurs. Le fichier texte est la photocopie d'une page, le texte seul.",
    "On envoie la photocopie, mais on garde l'original."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, enregistrer un classeur de trois feuilles en fichier texte. Seule la feuille active est gardée.",
    "Deuxième erreur, enregistrer un classeur à macros en x l s x. Les macros disparaissent.",
    "Troisième erreur, imprimer sans aperçu. Des colonnes partent alors sur une autre page."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. Ton classeur contient une macro. Quel format choisir ?",
    "Deux. Un classeur de quatre feuilles est enregistré en fichier texte. Combien de feuilles le fichier garde-t-il ?",
    "Trois. La cellule A un contient égal deux fois trois. Après un export en fichier texte, que contient A un ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Le format x l s m, le seul des trois qui garde les macros.",
     "Deux. Une seule feuille, la feuille active.",
     "Trois. La valeur six, et non la formule. Deux fois trois donne six.",
     "À retenir. Bon format, nom clair, contrôle avant partage, et aperçu avant impression."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
