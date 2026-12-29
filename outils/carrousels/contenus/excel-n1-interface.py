# Carrousel Excel (FR) de rattrapage, tiré de la leçon publiée « Découvrir l'interface d'Excel »
# (Niveau 1, leçon 1, Fondations). Notions utilisées : seulement celles de cette leçon.
# Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
CHAINE = "excel-fr"
TAG = "EXCEL · NIVEAU 1"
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




def pastille(n):
    return (f"<span style='display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;"
            f"background:#F2B134;color:#0B1526;font-weight:800;font-size:22px;flex:none'>{n}</span>")


def fenetre(nom="B3", contenu="", sel=None, etat="Prêt", num=False, valeurs=None):
    """Fenêtre d'Excel simplifiée : titre, ruban, zone de nom + barre de formule, grille, onglets, barre d'état."""
    p = (lambda n: pastille(n)) if num else (lambda n: "")
    valeurs = valeurs or {}
    onglets = "".join(f"<span style='padding:6px 12px;{'border-bottom:3px solid #33C481;font-weight:800' if o == 'Accueil' else ''}'>{o}</span>"
                      for o in ["Fichier", "Accueil", "Insertion", "Formules", "Données", "Affichage"])
    grille = "<tr><th></th>" + "".join(f"<th>{c}</th>" for c in "ABCDE") + "</tr>"
    for l in range(1, 6):
        grille += f"<tr><td class='rh'>{l}</td>"
        for c in "ABCDE":
            k = f"{c}{l}"
            cl = "sel" if (sel and k in sel) else ""
            grille += f"<td class='{cl}' style='text-align:right'>{valeurs.get(k, '')}</td>"
        grille += "</tr>"
    return f"""<div style="border-radius:16px;overflow:hidden;border:2px solid #2A3346;background:#F5F3EE;color:#0B1526;font-size:22px">
<div style="background:#1D6F42;color:#fff;padding:8px 16px;display:flex;gap:10px;align-items:center">{p(1)}<b>Classeur1 - Excel</b></div>
<div style="background:#fff;padding:4px 10px;display:flex;gap:4px;align-items:center;border-bottom:1px solid #ccc">{p(2)}{onglets}</div>
<div style="background:#fff;padding:10px 12px;color:#555;border-bottom:1px solid #ccc;font-size:20px">Police · Alignement · Nombre · Styles</div>
<div style="display:flex;gap:8px;align-items:center;padding:8px 10px;background:#fff;border-bottom:1px solid #ccc">{p(3)}
<span class="mono" style="border:1px solid #aaa;padding:3px 10px;width:80px;background:#fff">{nom}</span>{p(4)}
<span style="color:#888;font-style:italic">fx</span><span class="mono" style="border:1px solid #aaa;padding:3px 10px;flex:1;background:#fff;min-height:30px">{contenu}</span></div>
<div style="display:flex;align-items:flex-start;gap:6px;padding:8px 6px 4px">{p(5)}<table class="xl" style="flex:1;font-size:22px">{grille}</table></div>
<div style="display:flex;gap:6px;align-items:center;padding:4px 10px;background:#fff;border-top:1px solid #ccc">{p(6)}<span style="padding:4px 14px;background:#E8F5EE;border-bottom:3px solid #33C481;font-weight:700">Feuil1</span><span style="padding:4px 14px">Feuil2</span><span style="color:#888">+</span></div>
<div style="display:flex;gap:10px;align-items:center;justify-content:space-between;padding:6px 12px;background:#E9E9E9;font-size:20px">{p(7)}<span style="flex:1">{etat}</span></div>
</div>"""


S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">Premier jour sur Excel</div>
<h1 style="font-size:74px;max-width:720px">Des cases partout… <span class="hl">par où commencer</span>&nbsp;?</h1>
<div style="margin-top:40px">{fenetre(nom="A1")}</div>
<p class="lead" style="margin-top:34px">Sept zones à reconnaître, et l'écran devient clair.</p>
""")


def zone(n, nom, defi):
    return f"""<div class="card" style="display:flex;gap:20px;align-items:center;padding:16px 26px">{pastille(n)}
<div><div style="font-weight:800;font-size:30px">{nom}</div><div style="font-size:25px;line-height:1.35;color:#4A5468">{defi}</div></div></div>"""


S[2] = ("light", f"""
<div class="kicker">Définitions</div>
<h2 style="font-size:58px">Les 7 zones de l'écran</h2>
<div style="display:flex;flex-direction:column;gap:10px;margin-top:26px">
{zone(1, "Barre de titre", "nom du classeur et commandes de la fenêtre")}
{zone(2, "Ruban", "onglets qui regroupent les commandes : Accueil, Insertion, Formules, Données…")}
{zone(3, "Zone de nom", "adresse de la cellule active, par exemple B3")}
{zone(4, "Barre de formule", "contenu de la cellule active, pour le lire ou le modifier")}
{zone(5, "Grille", "colonnes (lettres) et lignes (nombres) qui se croisent en cellules")}
{zone(6, "Onglets de feuilles", "pour passer d'une feuille à une autre")}
{zone(7, "Barre d'état", "somme ou moyenne d'une sélection, selon le contexte")}
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">L'image à retenir</div>
<h2>Les 7 zones, de haut en bas.</h2>
<div style="margin-top:34px">{fenetre(nom="B3", sel=["B3"], num=True)}</div>
<p class="lead" style="margin-top:30px">Titre, ruban, zone de nom, barre de formule, grille, feuilles, état : <b class="hl">du haut vers le bas</b>.</p>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 1 · l'adresse</div>
<h2 style="font-size:58px">Je clique sur B3. Que dit Excel&nbsp;?</h2>
<div style="margin-top:30px">{fenetre(nom="<b>B3</b>", sel=["B3"])}</div>
<div class="card" style="margin-top:24px;font-size:31px;line-height:1.5">Colonne <b>B</b>, ligne <b>3</b> : la cellule active s'appelle <b>B3</b>, et la <b>zone de nom</b> l'affiche.
<div class="note">On peut aussi taper D5 dans la zone de nom, puis Entrée, pour y aller.</div></div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 2 · le contenu</div>
<h2 style="font-size:58px">Cellule ou barre de formule&nbsp;?</h2>
<div style="margin-top:30px">{fenetre(nom="B3", contenu="Bonjour", sel=["B3"], valeurs={"B3": "Bonjour"})}</div>
<div class="card" style="margin-top:24px;font-size:31px;line-height:1.5">Je tape <b>Bonjour</b> en B3, puis <b>Entrée</b>. Je reclique sur B3 : la <b class="hl">barre de formule</b> montre son contenu.
<div class="note">La cellule est l'emplacement ; la barre de formule sert à lire ou modifier ce qu'il contient.</div></div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 3 · la barre d'état</div>
<h2 style="font-size:54px">Les primes d'Actu-Basics Assurance</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:20px">{fenetre(nom="B2", contenu="400", sel=["B2", "B3", "B4"], valeurs={"B2": "400", "B3": "300", "B4": "500"}, etat="Moyenne : 400 &nbsp; Nb : 3 &nbsp; <b>Somme : 1 200</b>")}</div>
<div class="card" style="margin-top:22px;font-size:31px;line-height:1.55">Je sélectionne B2 à B4. Sans écrire de formule, la barre d'état calcule :<br>400 + 300 + 500 = <b>1 200</b> · 1 200 ÷ 3 = <b>400</b>.</div>
""")

S[7] = ("dark", """
<div class="kicker">Le ruban, onglet par onglet</div>
<h2 style="font-size:60px">Chaque onglet, un usage.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
  <div class="card" style="padding:20px 30px"><div class="lab">Accueil</div><div style="font-size:31px;margin-top:4px">police, alignement, format des nombres</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Insertion</div><div style="font-size:31px;margin-top:4px">tableaux, graphiques, images</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Formules</div><div style="font-size:31px;margin-top:4px">bibliothèque de fonctions</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Données</div><div style="font-size:31px;margin-top:4px">trier, filtrer, contrôler</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Affichage</div><div style="font-size:31px;margin-top:4px">zoom, figer les volets</div></div>
</div>
<p class="note" style="margin-top:16px">Les onglets peuvent un peu varier entre Windows, Mac et Excel sur le Web.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les dès le début.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Cellule = barre de formule", "La cellule est un emplacement", "La barre de formule sert à lire ou modifier son contenu.")}
{piege("Chercher au hasard", "Penser « usage » → onglet", "Mettre en forme : Accueil. Un graphique : Insertion.")}
{piege("Tous les écrans sont pareils", "Windows, Mac, Web diffèrent", "Les zones sont les mêmes, la présentation change.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:58px">Trois questions rapides.</h2>
<div style="margin-top:26px">{feuille([(1, [("", ""), ("", ""), ("", ""), ("", "")]), (2, [("", ""), ("", ""), ("", ""), ("200", "sel")]), (3, [("", ""), ("", ""), ("", ""), ("300", "sel")]), (4, [("", ""), ("", ""), ("", ""), ("400", "sel")])], entete=("A", "B", "C", "D"), larg=(120, 120, 120, 160))}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:22px">
  <div class="card" style="padding:16px 28px;font-size:30px;display:flex;align-items:center"><span class="num">1</span>Je clique sur D5. Que montre la zone de nom&nbsp;?</div>
  <div class="card" style="padding:16px 28px;font-size:30px;display:flex;align-items:center"><span class="num">2</span>Où lire tout le contenu d'une cellule&nbsp;?</div>
  <div class="card" style="padding:16px 28px;font-size:30px;display:flex;align-items:center"><span class="num">3</span>D2 à D4 sélectionnées : somme et moyenne&nbsp;?</div>
</div>
<p class="lead" style="margin-top:20px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:16px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:36px;font-weight:700" class="mono">D5</div><div class="note" style="margin-top:2px">Colonne D, ligne 5 : la zone de nom donne l'adresse de la cellule active.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:36px;font-weight:700">Dans la barre de formule</div><div class="note" style="margin-top:2px">C'est là qu'on lit et qu'on modifie le contenu.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:36px;font-weight:700">Somme 900 · moyenne 300</div><div class="note" style="margin-top:2px">200 + 300 + 400 = 900 ; 900 ÷ 3 = 300.</div></div></div>
</div>
<div class="card" style="margin-top:30px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:30px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:35px;line-height:1.35;margin-top:12px;font-weight:700">Zone de nom : <span style="color:#33C481">où</span> je suis.<br>Barre de formule : <span style="color:#33C481">ce que</span> contient la cellule.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:28px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 1 complet, avec ses exercices :</b><br>« Excel, les fondations » · lien en bio</div>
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
1: ["Tu ouvres Excel pour la première fois, et tu vois des cases partout.",
    "Par où commencer ? Il suffit de reconnaître sept zones, et l'écran devient clair."],
2: ["Définitions. Voici les sept zones de l'écran.",
    "La barre de titre donne le nom du classeur. Le ruban regroupe les commandes dans des onglets.",
    "La zone de nom affiche l'adresse de la cellule active. La barre de formule affiche son contenu.",
    "La grille croise des colonnes, avec des lettres, et des lignes, avec des nombres.",
    "Les onglets de feuilles font passer d'une feuille à l'autre. La barre d'état affiche par exemple une somme ou une moyenne."],
3: ["Pour t'en souvenir, lis l'écran du haut vers le bas.",
    "Le titre, le ruban, la zone de nom et la barre de formule.",
    "Puis la grille, les onglets de feuilles, et tout en bas, la barre d'état."],
4: ["Premier exemple résolu. Je clique sur la cellule B trois.",
    "Elle est dans la colonne B et la ligne trois, donc elle s'appelle B trois.",
    "La zone de nom affiche B trois. On peut aussi y taper une adresse, puis Entrée, pour y aller."],
5: ["Deuxième exemple résolu. Je tape bonjour en B trois, puis j'appuie sur Entrée.",
    "Je reclique sur B trois, et la barre de formule montre son contenu.",
    "La cellule est l'emplacement. La barre de formule sert à lire ou modifier ce qu'il contient."],
6: ["Troisième exemple, avec Actu-Basics Assurance, une entreprise fictive.",
    "Je sélectionne les primes de B deux à B quatre, quatre cents, trois cents et cinq cents.",
    "Sans écrire de formule, la barre d'état affiche la somme, mille deux cents.",
    "Elle affiche aussi la moyenne, mille deux cents divisé par trois, soit quatre cents."],
7: ["Dans le ruban, chaque onglet correspond à un usage.",
    "Accueil pour la police, l'alignement et le format des nombres. Insertion pour les tableaux et les graphiques.",
    "Formules pour les fonctions, Données pour trier et filtrer, Affichage pour le zoom.",
    "Les onglets peuvent un peu varier entre Windows, Mac et Excel sur le Web."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, confondre la cellule et la barre de formule. La cellule est un emplacement.",
    "Deuxième erreur, chercher une commande au hasard. Pense à l'usage, puis à l'onglet.",
    "Troisième erreur, croire que tous les écrans sont pareils. Les zones restent les mêmes."],
9: ["À toi ! Voici trois questions rapides.",
    "Un. Je clique sur D cinq. Que montre la zone de nom ?",
    "Deux. Où peut-on lire tout le contenu d'une cellule ?",
    "Trois. Je sélectionne D deux à D quatre, deux cents, trois cents et quatre cents. Que valent la somme et la moyenne ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. La zone de nom montre D cinq, colonne D et ligne cinq.",
     "Deux. On lit tout le contenu dans la barre de formule.",
     "Trois. Deux cents plus trois cents plus quatre cents font neuf cents. Neuf cents divisé par trois donne trois cents.",
     "À retenir. La zone de nom dit où tu es, et la barre de formule dit ce que contient la cellule."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
