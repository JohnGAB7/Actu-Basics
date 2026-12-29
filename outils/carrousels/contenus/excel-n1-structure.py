# Carrousel Excel (FR) de rattrapage, tiré de la leçon publiée « Classeur, feuille, cellule et plage »
# (Niveau 1, leçon 2, Fondations). Notions utilisées : leçons 1 et 2 du Niveau 1.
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




def boite(titre, contenu, fond, bord):
    return f"<div style='border:3px solid {bord};background:{fond};color:#0B1526;border-radius:18px;padding:16px 18px'><div style='font-weight:800;font-size:26px;margin-bottom:10px'>{titre}</div>{contenu}</div>"


S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">Lire Excel comme un plan</div>
<h1 style="font-size:74px;max-width:720px"><span class="hl mono">C4</span> ou <span class="hl mono">A1:C4</span>&nbsp;: quelle différence&nbsp;?</h1>
<div style="margin-top:40px">{fenetre(nom="A1:C4", sel=["A1", "B1", "C1", "A2", "B2", "C2", "A3", "B3", "C3", "A4", "B4", "C4"])}</div>
<p class="lead" style="margin-top:30px">Une adresse désigne <b class="hl">une</b> cellule, une plage en désigne <b class="hl">plusieurs</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions</div>
<h2 style="font-size:58px">Les quatre niveaux d'Excel</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:30px">
  <div class="card" style="padding:20px 30px"><div class="lab">Classeur</div><div style="font-size:31px;margin-top:4px">le fichier Excel, souvent au format .xlsx</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Feuille</div><div style="font-size:31px;margin-top:4px">un onglet de travail dans le classeur</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Cellule</div><div style="font-size:31px;margin-top:4px">la case au croisement d'une colonne et d'une ligne</div></div>
  <div class="card" style="padding:20px 30px"><div class="lab">Plage</div><div style="font-size:31px;margin-top:4px">un ensemble d'une ou plusieurs cellules</div></div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">L'image à retenir</div>
<h2>Des boîtes, les unes dans les autres.</h2>
<div style="margin-top:36px">{boite("Classeur · le fichier", boite("Feuille · l'onglet", boite("Plage · A1:B2", "<div style='display:flex;gap:10px'>" + "".join(f"<div style='flex:1;background:#fff;color:#0B1526;border:2px solid #33C481;border-radius:8px;padding:10px;text-align:center;font-weight:700' class='mono'>{c}</div>" for c in ["A1", "B1", "A2", "B2"]) + "</div>", "#E8F5EE", "#33C481"), "#F5F3EE", "#3BA3F5"), "#FFF6E0", "#F2B134")}</div>
<p class="lead" style="margin-top:30px;color:#F5F3EE">Un onglet appartient à un classeur, et non l'inverse.</p>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 1 · lire une adresse</div>
<h2 style="font-size:60px">Où est C4&nbsp;?</h2>
<div style="margin-top:30px">{fenetre(nom="<b>C4</b>", sel=["C4"])}</div>
<div class="card" style="margin-top:24px;font-size:32px;line-height:1.5">La <b>lettre</b> donne la colonne, le <b>nombre</b> donne la ligne : colonne <b>C</b>, ligne <b>4</b>.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 2 · compter une plage</div>
<h2 style="font-size:58px">Combien de cellules dans A1:C4&nbsp;?</h2>
<div style="margin-top:28px">{fenetre(nom="A1:C4", sel=["A1", "B1", "C1", "A2", "B2", "C2", "A3", "B3", "C3", "A4", "B4", "C4"])}</div>
<div class="card" style="margin-top:22px;font-size:32px;line-height:1.55">Colonnes A, B, C : <b>3</b> · lignes 1 à 4 : <b>4</b><br>3 × 4 = <b class="hl">12 cellules</b></div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 3 · la démonstration</div>
<h2 style="font-size:56px">Un mini-tableau, puis une feuille.</h2>
<div style="margin-top:26px">{fenetre(nom="A1:B2", contenu="Produit", sel=["A1", "B1", "A2", "B2"], valeurs={"A1": "Produit", "B1": "Quantité", "A2": "Cahier", "B2": "12"})}</div>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.55">Je sélectionne A1:B2 : 2 colonnes × 2 lignes = <b>4 cellules</b>.<br>Puis le bouton <b>+</b> ajoute une feuille, que je renomme <b>Synthèse</b>.</div>
""")

S[7] = ("dark", """
<div class="kicker">La règle de calcul</div>
<h2 style="font-size:58px">Cellules = colonnes × lignes.</h2>
<div class="card" style="margin-top:34px;font-size:32px;line-height:1.6">Colonnes : on compte les lettres de la première à la dernière.<br><span class="mono">A B C D E F G</span> → <b>7</b></div>
<div class="card" style="margin-top:18px;font-size:32px;line-height:1.6">Lignes : dernière − première + 1.<br>de 2 à 5 → 5 − 2 + 1 = <b>4</b></div>
<p class="lead" style="margin-top:28px">Le « + 1 » compte la première ligne elle-même.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les dès le début.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("4 C, ligne puis colonne", "C4, colonne puis ligne", "La lettre de la colonne vient d'abord.")}
{piege("A1:C4 = 2 cellules", "A1:C4 = 12 cellules", "Le « : » veut dire « jusqu'à » : tout le rectangle.")}
{piege("Feuille = fichier", "Classeur = fichier", "La feuille n'est qu'un onglet du classeur.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:58px">Trois questions rapides.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Dans A1:G10 : combien de colonnes, de lignes et de cellules&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Quelles sont la première et la dernière cellule de B2:D5, et combien de cellules contient-elle&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Un classeur peut-il contenir plusieurs feuilles&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">7 colonnes · 10 lignes · 70 cellules</div><div class="note" style="margin-top:2px">A à G = 7 ; 1 à 10 = 10 ; 7 × 10 = 70.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">B2 et D5 · 12 cellules</div><div class="note" style="margin-top:2px">B, C, D = 3 colonnes ; 5 − 2 + 1 = 4 lignes ; 3 × 4 = 12.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">Oui</div><div class="note" style="margin-top:2px">Chaque feuille est un onglet du même classeur.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:34px;line-height:1.35;margin-top:10px;font-weight:700">Une adresse : une cellule.<br>Une plage : colonnes × lignes cellules.</div>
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
1: ["C quatre ou A un deux-points C quatre, quelle est la différence ?",
    "Une adresse désigne une seule cellule. Une plage en désigne plusieurs."],
2: ["Définitions. Excel organise l'information en quatre niveaux.",
    "Le classeur est le fichier Excel, souvent au format x l s x.",
    "La feuille est un onglet de travail dans le classeur.",
    "La cellule est la case au croisement d'une colonne et d'une ligne. La plage est un ensemble d'une ou plusieurs cellules."],
3: ["Pour t'en souvenir, imagine des boîtes rangées les unes dans les autres.",
    "Le classeur contient des feuilles, chaque feuille contient des cellules, et une plage regroupe plusieurs cellules.",
    "Un onglet appartient à un classeur, et non l'inverse."],
4: ["Premier exemple résolu. Où se trouve la cellule C quatre ?",
    "La lettre donne la colonne, et le nombre donne la ligne.",
    "C quatre est donc dans la colonne C, à la ligne quatre."],
5: ["Deuxième exemple résolu. Combien de cellules contient la plage A un à C quatre ?",
    "Les colonnes A, B et C font trois colonnes. Les lignes un à quatre font quatre lignes.",
    "Trois fois quatre donne douze cellules."],
6: ["Troisième exemple, la démonstration de la leçon.",
    "En A un, j'écris produit, en B un quantité, en A deux cahier, et en B deux, douze.",
    "Je sélectionne A un à B deux. Deux colonnes fois deux lignes donnent quatre cellules.",
    "Puis le bouton plus ajoute une feuille, que je renomme synthèse."],
7: ["Retiens la règle. Le nombre de cellules vaut le nombre de colonnes fois le nombre de lignes.",
    "Pour les colonnes, on compte les lettres. De A à G, il y a sept colonnes.",
    "Pour les lignes, on fait la dernière moins la première, plus un. De deux à cinq, cinq moins deux plus un donne quatre.",
    "Le plus un compte la première ligne elle-même."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, écrire quatre C. La lettre de la colonne vient d'abord, on écrit C quatre.",
    "Deuxième erreur, croire que A un à C quatre ne contient que deux cellules. Le deux-points veut dire jusqu'à, c'est tout le rectangle.",
    "Troisième erreur, confondre la feuille et le fichier. Le fichier, c'est le classeur."],
9: ["À toi ! Voici trois questions rapides.",
    "Un. Dans la plage A un à G dix, combien y a-t-il de colonnes, de lignes et de cellules ?",
    "Deux. Quelles sont la première et la dernière cellule de B deux à D cinq, et combien de cellules contient-elle ?",
    "Trois. Un classeur peut-il contenir plusieurs feuilles ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. De A à G, sept colonnes. De un à dix, dix lignes. Sept fois dix donne soixante-dix cellules.",
     "Deux. La première est B deux et la dernière D cinq. Trois colonnes fois quatre lignes donnent douze cellules.",
     "Trois. Oui. Chaque feuille est un onglet du même classeur.",
     "À retenir. Une adresse désigne une cellule, et une plage contient colonnes fois lignes cellules."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
