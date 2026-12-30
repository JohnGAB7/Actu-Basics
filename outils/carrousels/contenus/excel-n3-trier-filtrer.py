# Carrousel Excel (FR) de rattrapage, Niveau 3, compétence 1 « Trier et filtrer » (11/01/2027, 19 h ; vidéo du Niveau 3
# déjà sortie). Notions : Niveaux 1 et 2 (plages, SOMME). Actu-Basics Assurance, entreprise fictive (DEC-037).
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

L = "<span style='float:left'>{}</span>".format
DON = [("C01", "Liège", "400"), ("C02", "Namur", "900"), ("C03", "Liège", "250"), ("C04", "Mons", "600"), ("C05", "Namur", "300"), ("C06", "Liège", "700")]


def tab(lignes, marque=(), cache=False):
    rows = [(1, [("Contrat", ""), (L("Agence"), ""), ("Prime", "")])]
    for i, (c, a, p) in lignes:
        k = "ok" if i in marque else ""
        rows.append((i, [(c, k), (L(a), k), (p, k)]))
    return feuille(rows, entete=("A", "B", "C"), larg=(170, 200, 160))


ORIG = list(enumerate(DON, start=2))

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Trier et filtrer</div>
<h1 style="font-size:68px;max-width:720px">Tu tries la colonne Prime seule… et chaque prime <span class="hl">change de contrat</span>&nbsp;?</h1>
<div style="margin-top:30px">{tab(ORIG)}</div>
<p class="lead" style="margin-top:22px">Une ligne doit toujours bouger <b class="hl">en entier</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 1</div>
<h2 style="font-size:58px">Ranger ou masquer</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px"><div class="lab">Trier</div><div style="font-size:30px">réordonner les lignes selon une colonne, croissant ou décroissant. Chaque ligne bouge <b>en entier</b>.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Filtrer</div><div style="font-size:30px"><b>masquer</b> temporairement les lignes qui ne respectent pas un critère. Rien n'est supprimé.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Où ?</div><div style="font-size:30px">onglet <b>Données</b> : Trier, et Filtrer.</div></div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · trier</div>
<h2 style="font-size:54px">Primes, de la plus grande à la plus petite</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:14px">{tab(list(enumerate(sorted(DON, key=lambda x: -int(x[2])), start=2)), marque=(2,))}</div>
<div class="card" style="margin-top:14px;font-size:29px;line-height:1.5">Clic sur <b>une seule cellule</b> de C, puis Trier du plus grand au plus petit. C02 reste avec Namur et 900.</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · filtrer</div>
<h2 style="font-size:56px">Seulement l'agence de Liège</h2>
<div style="margin-top:18px">{tab([(2, DON[0]), (4, DON[2]), (7, DON[5])], marque=(2, 4, 7))}</div>
<div class="card" style="margin-top:14px;font-size:29px;line-height:1.5">Les lignes 3, 5 et 6 sont <b>masquées</b>, pas supprimées : leurs numéros sautent. Effacer le filtre les rend visibles.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · le total sous filtre</div>
<h2 style="font-size:56px">SOMME voit tout</h2>
<div style="margin-top:20px">{barre("C8", "=SOMME(C2:C7)")}</div>
<div class="card" style="margin-top:12px;font-size:30px">400 + 900 + 250 + 600 + 300 + 700 = <b>3 150</b>, lignes masquées comprises.</div>
<div style="margin-top:16px">{barre("C8", "=SOUS.TOTAL(109;C2:C7)")}</div>
<div class="card" style="margin-top:12px;font-size:30px">Le code <b>109</b> ignore les lignes masquées : 400 + 250 + 700 = <b class="hl">1 350</b>.</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · trier sur deux colonnes</div>
<h2 style="font-size:54px">Agence de A à Z, puis prime décroissante</h2>
<div style="margin-top:18px">{tab([(2, DON[5]), (3, DON[0]), (4, DON[2]), (5, DON[3]), (6, DON[1]), (7, DON[4])])}</div>
<div class="card" style="margin-top:14px;font-size:29px;line-height:1.5">Bouton <b>Trier</b> › Ajouter un niveau. Dans chaque agence, la plus grosse prime d'abord.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Une étagère et un rideau.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">📚</div><div style="font-weight:800;font-size:30px">Trier</div><div class="note">ranger les livres, sans en perdre un seul</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🪟</div><div style="font-weight:800;font-size:30px">Filtrer</div><div class="note">tirer un rideau : derrière, tout est encore là</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Sélectionner la colonne C seule", "Cliquer une seule cellule", "Sinon la colonne bouge sans ses lignes.")}
{piege("=SOMME sous un filtre", "=SOUS.TOTAL(109;…)", "SOMME compte aussi les lignes masquées.")}
{piege("Filtrer = supprimer", "Filtrer = masquer", "Effacer le filtre rend toutes les lignes.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:54px">Trois questions, sur le même tableau.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Filtre Agence = Namur. Que renvoie <span class="mono">=SOUS.TOTAL(109;C2:C7)</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Tri croissant par Prime : quel contrat arrive en premier&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Filtre Agence = Liège : combien de lignes de données sont masquées&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">1 200</div><div class="note" style="margin-top:2px">Namur : 900 + 300 = 1 200.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">C03</div><div class="note" style="margin-top:2px">La plus petite prime : 250.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">3</div><div class="note" style="margin-top:2px">6 contrats − 3 de Liège = 3 masqués.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Trier range, filtrer masque.<br>Sous un filtre : SOUS.TOTAL(109;…).</div>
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
1: ["Tu tries la colonne Prime toute seule, et chaque prime change de contrat ?",
    "Les primes ont bougé, mais pas leurs contrats. Une ligne doit toujours bouger en entier."],
2: ["Définitions. Trier, c'est réordonner les lignes d'une plage selon une colonne, en ordre croissant ou décroissant.",
    "Chaque ligne bouge en entier, et ses cellules restent ensemble.",
    "Filtrer, c'est masquer temporairement les lignes qui ne respectent pas un critère. Rien n'est supprimé.",
    "Les deux commandes se trouvent dans l'onglet Données."],
3: ["Premier exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "On trie les primes, de la plus grande à la plus petite.",
    "On clique sur une seule cellule de la colonne C, puis on choisit Trier du plus grand au plus petit.",
    "Le contrat deux passe en tête, et il reste avec Namur et neuf cents euros."],
4: ["Deuxième exemple résolu, filtrer l'agence de Liège.",
    "Il reste les contrats un, trois et six.",
    "Les lignes trois, cinq et six sont masquées, pas supprimées. Leurs numéros sautent.",
    "Effacer le filtre les rend de nouveau visibles."],
5: ["Troisième exemple résolu, le total sous un filtre.",
    "La fonction SOMME voit tout, même les lignes masquées. Elle donne trois mille cent cinquante.",
    "La fonction SOUS.TOTAL, avec le code cent neuf, ignore les lignes masquées.",
    "Elle donne quatre cents plus deux cent cinquante plus sept cents, soit mille trois cent cinquante."],
6: ["Quatrième exemple résolu, trier sur deux colonnes.",
    "On trie l'agence de A à Z, puis la prime de la plus grande à la plus petite.",
    "Dans le bouton Trier, on clique sur Ajouter un niveau.",
    "Dans chaque agence, la plus grosse prime arrive d'abord."],
7: ["Pour t'en souvenir, pense à une étagère et à un rideau.",
    "Trier, c'est ranger les livres de l'étagère, sans en perdre un seul.",
    "Filtrer, c'est tirer un rideau. Derrière, tout est encore là."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, sélectionner la colonne seule avant de trier. Elle bouge alors sans ses lignes.",
    "Deuxième erreur, utiliser SOMME sous un filtre. Elle compte aussi les lignes masquées.",
    "Troisième erreur, croire que filtrer supprime. Effacer le filtre rend toutes les lignes."],
9: ["À toi ! Voici trois questions, sur le même tableau.",
    "Un. Avec le filtre Agence égale Namur, que renvoie SOUS.TOTAL, code cent neuf, de C deux à C sept ?",
    "Deux. Après un tri croissant par prime, quel contrat arrive en premier ?",
    "Trois. Avec le filtre Agence égale Liège, combien de lignes de données sont masquées ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Pour Namur, neuf cents plus trois cents donne mille deux cents.",
     "Deux. Le contrat trois, avec la plus petite prime, deux cent cinquante.",
     "Trois. Six contrats moins trois de Liège, cela fait trois lignes masquées.",
     "À retenir. Trier range, filtrer masque. Et sous un filtre, on utilise SOUS.TOTAL avec le code cent neuf."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
