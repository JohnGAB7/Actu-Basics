# Carrousel Excel (FR) du 02/01/2027, qui couvre le Short du jour « Nettoyer et contrôler les données »
# (Niveau 3, compétence 6). Notions utilisées : Niveaux 1 à 3 (SOMME, NB, tri, validation).
# Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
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
<div class="kicker">Le tableau qui ment sans le dire</div>
<h1 style="font-size:74px;max-width:720px">6 lignes, 4 clients… et <span class="hl">NB</span> qui ne compte que 3&nbsp;?</h1>
<div style="margin-top:40px">{feuille([(1, [("Contrat", ""), ("Prime", "")]), (2, [("C01", ""), ("400", "")]), (3, [("C02", ""), ("300", "")]), (4, [("C02", "err"), ("300", "err")]), (5, [("&nbsp;C03", "err"), ("<span style='float:left'>500</span>", "err")])], entete=("A", "B"), larg=(300, 220))}</div>
<p class="lead" style="margin-top:30px">Doublons, espaces cachés, nombres stockés en texte : on <b class="hl">nettoie</b>, puis on <b class="hl">contrôle</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 6</div>
<h2>Des données propres</h2>
<div class="card" style="margin-top:30px"><div style="font-size:32px;line-height:1.5;font-weight:600">Une ligne par enregistrement, une seule information par colonne, le même format dans toute la colonne.</div></div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:22px">
  <div class="card" style="padding:18px 28px"><div class="lab">Espaces en trop</div><div style="font-size:31px" class="mono">=SUPPRESPACE(A2)</div></div>
  <div class="card" style="padding:18px 28px"><div class="lab">Lignes répétées</div><div style="font-size:31px">Données → <b>Supprimer les doublons</b></div></div>
  <div class="card" style="padding:18px 28px"><div class="lab">Nombre stocké en texte</div><div style="font-size:31px">le <b>convertir en nombre</b></div></div>
</div>
<p class="lead" style="margin-top:22px">Puis toujours un <b>contrôle</b> : compter et additionner, avant et après.</p>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · les espaces cachés</div>
<h2 style="font-size:56px">« Auto » et « Auto&nbsp;» : deux catégories&nbsp;?</h2>
<div style="margin-top:28px">{barre("B2", "=SUPPRESPACE(A2)")}
{feuille([(1, [("Brut", ""), ("Propre", "")]), (2, [("&nbsp;&nbsp;Auto&nbsp;", "err"), ("Auto", "ok")]), (3, [("Habitation&nbsp;&nbsp;", "err"), ("Habitation", "ok")]), (4, [("Santé&nbsp;&nbsp;&nbsp;vie", "err"), ("Santé vie", "ok")])], entete=("A", "B"), larg=(300, 300))}</div>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.5">SUPPRESPACE retire les espaces du <b>début</b>, de la <b>fin</b>, et ceux qui sont <b>doublés</b> au milieu.
<div class="note">Le résultat est dans une autre colonne : on le recopie ensuite en valeurs.</div></div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · les doublons</div>
<h2 style="font-size:52px">Les contrats d'Actu-Basics Assurance</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="display:flex;gap:18px;margin-top:16px;align-items:flex-start">
<div>{feuille([(1, [("Contrat", ""), ("Prime", "")]), (2, [("C01", ""), ("400", "")]), (3, [("C02", ""), ("300", "")]), (4, [("C02", "err"), ("300", "err")]), (5, [("C03", ""), ("500", "")]), (6, [("C04", ""), ("800", "")]), (7, [("C04", "err"), ("800", "err")])], entete=("A", "B"), larg=(130, 120))}</div>
<div class="card" style="flex:1;font-size:29px;line-height:1.55"><b>Avant</b> : 6 lignes, total 3 100.<br>Données → Supprimer les doublons.<br><b>Après</b> : 4 lignes, total 2 000.<div class="note">Contrôle : 3 100 − 300 − 800 = 2 000. Les deux lignes retirées expliquent tout l'écart.</div></div>
</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · le nombre stocké en texte</div>
<h2 style="font-size:56px">Pourquoi NB renvoie 3&nbsp;?</h2>
<div style="margin-top:26px">{feuille([(1, [("Prime", "")]), (2, [("400", "")]), (3, [("<span style='float:left'>300</span>", "err")]), (4, [("500", "")]), (5, [("800", "")])], entete=("B",), larg=(260,))}</div>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.55"><span class="mono">=NB(B2:B5)</span> = <b>3</b> au lieu de 4 · <span class="mono">=SOMME(B2:B5)</span> = <b>1 700</b> au lieu de 2 000.
<div class="note">300 est aligné à gauche : c'est du texte. Une fois converti en nombre : NB = 4 et SOMME = 400 + 300 + 500 + 800 = 2 000.</div></div>
""")

S[6] = ("light", """
<div class="kicker">La méthode</div>
<h2>Nettoyer d'abord, contrôler ensuite.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:32px">
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">1</span> Noter le <b>nombre de lignes</b> et le <b>total</b> avant.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">2</span> SUPPRESPACE, puis supprimer les doublons.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">3</span> Convertir les nombres stockés en texte.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">4</span> Recompter, réadditionner, <b>expliquer chaque écart</b>.</div>
</div>
<p class="lead" style="margin-top:24px">Si NB renvoie moins que le nombre de lignes, un nombre est stocké comme du texte.</p>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Trois taches, trois produits.</h2>
<div style="display:flex;gap:16px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:64px">␣</div><div style="font-weight:800;font-size:30px;margin-top:8px">Espaces</div><div class="note">SUPPRESPACE</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:64px">⧉</div><div style="font-weight:800;font-size:30px;margin-top:8px">Doublons</div><div class="note">Supprimer les doublons</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px 16px"><div style="font-size:64px" class="mono">"12"</div><div style="font-weight:800;font-size:30px;margin-top:8px">Texte</div><div class="note">Convertir en nombre</div></div>
</div>
<p class="lead" style="margin-top:36px">Et le contrôle, c'est le <b class="hl">rinçage</b> : on vérifie que rien d'utile n'est parti.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Supprimer les doublons, c'est fini", "Recompter et réadditionner", "Sinon, impossible de savoir ce qui a disparu.")}
{piege("=SUPPRESPACE(A2) dans A2", "Une autre colonne, puis valeurs", "La formule ne peut pas lire sa propre cellule.")}
{piege("Un 300 aligné à gauche, normal", "C'est du texte : à convertir", "NB et SOMME l'ignorent sans prévenir.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Que renvoie <span class="mono">=SUPPRESPACE("&nbsp;&nbsp;Santé&nbsp;&nbsp;&nbsp;vie&nbsp;")</span>&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Une liste de 8 lignes, total 4 000 €. On supprime 3 doublons de 250 €. Combien de lignes, et quel total&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>B2:B6 contient 5 primes, mais <span class="mono">=NB(B2:B6)</span> renvoie 4. Pourquoi&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">« Santé vie »</div><div class="note" style="margin-top:2px">Espaces du début et de la fin retirés, espaces doublés réduits à un seul.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">5 lignes · 3 250 €</div><div class="note" style="margin-top:2px">8 − 3 = 5 ; 4 000 − 3 × 250 = 4 000 − 750 = 3 250.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">Une prime est stockée en texte</div><div class="note" style="margin-top:2px">NB ne compte que les nombres : il faut la convertir.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:34px;line-height:1.35;margin-top:10px;font-weight:700">Nettoyer d'abord, contrôler ensuite :<br>compter et additionner, avant et après.</div>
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
1: ["Six lignes, quatre clients, et la fonction NB qui ne compte que trois primes ?",
    "Doublons, espaces cachés et nombres stockés en texte faussent un tableau sans rien dire.",
    "La solution tient en deux temps. On nettoie, puis on contrôle."],
2: ["Définition. Des données propres ont une ligne par enregistrement, une seule information par colonne, et le même format dans toute la colonne.",
    "La fonction SUPPRESPACE retire les espaces en trop.",
    "Le bouton Supprimer les doublons, dans l'onglet Données, efface les lignes répétées.",
    "Un nombre stocké comme du texte doit être converti en nombre.",
    "Enfin, on fait toujours un contrôle, en comptant et en additionnant avant et après."],
3: ["Premier exemple résolu, les espaces cachés.",
    "Avec un espace en trop, Auto et Auto deviennent deux catégories différentes.",
    "En B deux, on écrit SUPPRESPACE de A deux, puis on recopie vers le bas.",
    "Les espaces du début et de la fin disparaissent, et les espaces doublés au milieu sont réduits à un seul.",
    "Le résultat est dans une autre colonne. On le recopie ensuite en valeurs."],
4: ["Deuxième exemple, avec Actu-Basics Assurance, une entreprise fictive.",
    "Avant, la liste a six lignes et un total de trois mille cent euros.",
    "On clique sur Supprimer les doublons. Il reste quatre lignes, pour un total de deux mille euros.",
    "Contrôle. Trois mille cent moins trois cents moins huit cents donne bien deux mille. Les deux lignes retirées expliquent tout l'écart."],
5: ["Troisième exemple, le nombre stocké en texte.",
    "La fonction NB sur B deux à B cinq renvoie trois au lieu de quatre, et la somme donne mille sept cents au lieu de deux mille.",
    "Le trois cents est aligné à gauche. C'est du texte, que NB et SOMME ignorent.",
    "Une fois converti en nombre, NB donne quatre, et la somme donne quatre cents plus trois cents plus cinq cents plus huit cents, soit deux mille."],
6: ["Voici la méthode, en quatre étapes.",
    "Un, noter le nombre de lignes et le total avant de toucher à quoi que ce soit.",
    "Deux, appliquer SUPPRESPACE, puis supprimer les doublons. Trois, convertir les nombres stockés en texte.",
    "Quatre, recompter, réadditionner, et expliquer chaque écart.",
    "Si NB renvoie moins que le nombre de lignes, un nombre est stocké comme du texte."],
7: ["Pour t'en souvenir, pense à une lessive.",
    "Trois taches, trois produits. Les espaces, les doublons, et les nombres en texte.",
    "Et le contrôle, c'est le rinçage. On vérifie que rien d'utile n'est parti."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, supprimer les doublons sans recompter. On ne sait plus ce qui a disparu.",
    "Deuxième erreur, écrire SUPPRESPACE de A deux dans la cellule A deux elle-même. Utilise une autre colonne.",
    "Troisième erreur, trouver normal un nombre aligné à gauche. C'est du texte, à convertir."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. Que renvoie SUPPRESPACE appliquée à santé vie, entouré d'espaces et avec trois espaces au milieu ?",
    "Deux. Une liste a huit lignes et un total de quatre mille euros. On supprime trois doublons de deux cent cinquante euros. Combien reste-t-il de lignes, et quel est le total ?",
    "Trois. La plage B deux à B six contient cinq primes, mais NB renvoie quatre. Pourquoi ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. On obtient santé vie, avec un seul espace au milieu.",
     "Deux. Huit moins trois donne cinq lignes. Quatre mille moins trois fois deux cent cinquante, soit quatre mille moins sept cent cinquante, donne trois mille deux cent cinquante euros.",
     "Trois. Une prime est stockée en texte. NB ne compte que les nombres, il faut donc la convertir.",
     "À retenir. On nettoie d'abord, puis on contrôle, en comptant et en additionnant avant et après."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
