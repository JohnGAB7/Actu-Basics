# Carrousel Excel (FR) de rattrapage, Niveau 2, compétence 2 « SOMME, MOYENNE, MIN et MAX » (31/12/2026, 19 h ;
# vidéo du Niveau 2 sortie le 26/12). Notions : Niveau 1 (plages A1:B5) et compétence 1 (opérateurs).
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

def primes(marque=None):
    vals = ["400", "300", "500", "800", "200"]
    lignes = [(1, [("Contrat", ""), ("Prime", "")])]
    for i, v in enumerate(vals, start=2):
        lignes.append((i, [(f"C0{i-1}", ""), (v, "ok" if marque and i in marque else "")]))
    return feuille(lignes, entete=("A", "B"), larg=(220, 200))


S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Quatre fonctions de base</div>
<h1 style="font-size:72px;max-width:720px">Moyenne de 12, 15, <span class="hl">vide</span> et 9&nbsp;: 12 ou 9&nbsp;?</h1>
<div style="margin-top:36px">{feuille([(1, [("Note", "")]), (2, [("12", "")]), (3, [("15", "")]), (4, [("", "err")]), (5, [("9", "")])], entete=("B",), larg=(240,))}</div>
<p class="lead" style="margin-top:28px">Une cellule <b class="hl">vide</b> et un <b class="hl">zéro</b> ne changent pas la moyenne de la même façon.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 2</div>
<h2 style="font-size:56px">Une fonction, c'est un calcul prêt à l'emploi</h2>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.5">On l'appelle par son <b>nom</b>, suivi de ses <b>arguments</b> entre parenthèses : <span class="mono">=SOMME(B2:B6)</span>.</div>
<div style="display:flex;flex-direction:column;gap:10px;margin-top:18px">
  <div class="card" style="padding:16px 28px;font-size:29px"><b class="mono">SOMME</b> additionne les nombres de la plage.</div>
  <div class="card" style="padding:16px 28px;font-size:29px"><b class="mono">MOYENNE</b> divise cette somme par le nombre de valeurs numériques.</div>
  <div class="card" style="padding:16px 28px;font-size:29px"><b class="mono">MIN</b> renvoie la plus petite valeur, <b class="mono">MAX</b> la plus grande.</div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · les primes</div>
<h2 style="font-size:52px">Cinq contrats d'Actu-Basics Assurance</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="display:flex;gap:18px;margin-top:12px;align-items:flex-start">
<div>{primes()}</div>
<div class="card" style="flex:1;font-size:27px;line-height:1.7"><span class="mono">=SOMME(B2:B6)</span> → <b class="hl">2 200</b><br><span class="mono">=MOYENNE(B2:B6)</span> → <b class="hl">440</b><br><span class="mono">=MIN(B2:B6)</span> → <b class="hl">200</b><br><span class="mono">=MAX(B2:B6)</span> → <b class="hl">800</b>
<div class="note">400 + 300 + 500 + 800 + 200 = 2 200 ; 2 200 ÷ 5 = 440.</div></div>
</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · vide ou zéro</div>
<h2 style="font-size:56px">MOYENNE ignore le vide, pas le zéro.</h2>
<div style="display:flex;gap:18px;margin-top:24px">
  <div class="card" style="flex:1;text-align:center;font-size:30px;line-height:1.6"><div class="lab">12, 15, vide, 9</div>36 ÷ 3 = <b>12</b><div class="note">3 valeurs numériques</div></div>
  <div class="card" style="flex:1;text-align:center;font-size:30px;line-height:1.6"><div class="lab">12, 15, 0, 9</div>36 ÷ 4 = <b>9</b><div class="note">4 valeurs numériques</div></div>
</div>
<p class="lead" style="margin-top:28px">Une note absente se laisse <b>vide</b>. Un vrai zéro s'écrit <b>0</b>.</p>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · la plage incomplète</div>
<h2 style="font-size:56px">2 000 au lieu de 2 200&nbsp;?</h2>
<div style="display:flex;gap:18px;margin-top:18px;align-items:flex-start">
<div>{primes([2, 3, 4, 5])}</div>
<div class="card" style="flex:1;font-size:29px;line-height:1.6"><span class="mono">=SOMME(B2:B5)</span> s'arrête à la ligne 5 : la prime de 200 est oubliée.<br>400 + 300 + 500 + 800 = <b class="hl">2 000</b>.
<div class="note">Vérifie toujours que la plage couvre toutes les lignes : <span class="mono">B2:B6</span>.</div></div>
</div>
""")

S[6] = ("light", """
<div class="kicker">La méthode</div>
<h2>Écrire une fonction sans erreur.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:32px">
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">1</span> Commencer par <b>=</b>, puis le <b>nom</b> de la fonction.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">2</span> Ouvrir la parenthèse, sélectionner la <b>plage</b> : <span class="mono">B2:B6</span>.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">3</span> Deux plages ? Les séparer par <span class="mono">;</span> : <span class="mono">=SOMME(B2:B6;D2:D6)</span>.</div>
  <div class="card" style="padding:20px 30px;font-size:31px"><span class="num">4</span> Contrôler : MIN ≤ MOYENNE ≤ MAX.</div>
</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Quatre outils dans la même boîte.</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px">
  <div class="card" style="text-align:center;padding:24px"><div style="font-size:54px">Σ</div><div style="font-weight:800;font-size:30px">SOMME</div><div class="note">le total</div></div>
  <div class="card" style="text-align:center;padding:24px"><div style="font-size:54px">⚖️</div><div style="font-weight:800;font-size:30px">MOYENNE</div><div class="note">le partage égal</div></div>
  <div class="card" style="text-align:center;padding:24px"><div style="font-size:54px">⬇️</div><div style="font-weight:800;font-size:30px">MIN</div><div class="note">le plus petit</div></div>
  <div class="card" style="text-align:center;padding:24px"><div style="font-size:54px">⬆️</div><div style="font-weight:800;font-size:30px">MAX</div><div class="note">le plus grand</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("=SOMME(B2;B6)", "=SOMME(B2:B6)", "Le ; additionne 2 cellules, le : toute la plage.")}
{piege("0 pour une note absente", "Laisser la cellule vide", "Le zéro fait baisser la moyenne.")}
{piege("=SOMME(B2:B5) sur 5 lignes", "=SOMME(B2:B6)", "Une plage trop courte oublie des valeurs.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="margin-top:14px">{feuille([(2, [("50", "")]), (3, [("70", "")]), (4, [("", "")]), (5, [("90", "")]), (6, [("40", "")])], entete=("A",), larg=(220,))}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:16px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Que renvoie <span class="mono">=SOMME(A2:A6)</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Que renvoie <span class="mono">=MOYENNE(A2:A6)</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Que renvoie <span class="mono">=MAX(A2:A6)-MIN(A2:A6)</span>&nbsp;?</div></div>
</div>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">250</div><div class="note" style="margin-top:2px">50 + 70 + 90 + 40 = 250 ; la cellule vide ne compte pas.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">62,5</div><div class="note" style="margin-top:2px">4 valeurs numériques : 250 ÷ 4 = 62,5.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">50</div><div class="note" style="margin-top:2px">90 − 40 = 50.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">SOMME, MOYENNE, MIN, MAX : le nom, puis la plage.<br>MOYENNE ignore le vide, pas le zéro.</div>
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
1: ["La moyenne de douze, quinze, une cellule vide et neuf, est-ce douze ou neuf ?",
    "Une cellule vide et un zéro ne changent pas la moyenne de la même façon.",
    "Voici quatre fonctions de base, SOMME, MOYENNE, MIN et MAX."],
2: ["Définition. Une fonction est un calcul prêt à l'emploi.",
    "On l'appelle par son nom, suivi de ses arguments entre parenthèses.",
    "La fonction SOMME additionne les nombres d'une plage.",
    "La fonction MOYENNE divise cette somme par le nombre de valeurs numériques.",
    "La fonction MIN renvoie la plus petite valeur, et MAX la plus grande."],
3: ["Premier exemple, avec Actu-Basics Assurance, une entreprise fictive.",
    "Cinq contrats ont des primes de quatre cents, trois cents, cinq cents, huit cents et deux cents euros.",
    "La somme vaut deux mille deux cents. La moyenne vaut deux mille deux cents divisé par cinq, soit quatre cent quarante.",
    "Le minimum vaut deux cents, et le maximum huit cents."],
4: ["Deuxième exemple, une cellule vide ou un zéro.",
    "Avec douze, quinze, une cellule vide et neuf, il y a trois valeurs numériques. Trente-six divisé par trois donne douze.",
    "Avec douze, quinze, zéro et neuf, il y a quatre valeurs. Trente-six divisé par quatre donne neuf.",
    "Une note absente se laisse vide. Un vrai zéro s'écrit zéro."],
5: ["Troisième exemple, la plage incomplète.",
    "La formule SOMME de B deux à B cinq s'arrête à la ligne cinq. La prime de deux cents euros est oubliée.",
    "Quatre cents plus trois cents plus cinq cents plus huit cents donne deux mille, au lieu de deux mille deux cents.",
    "Vérifie toujours que la plage couvre toutes les lignes du tableau."],
6: ["Voici la méthode, en quatre étapes.",
    "Un, commencer par le signe égal, puis le nom de la fonction.",
    "Deux, ouvrir la parenthèse et sélectionner la plage, par exemple B deux à B six.",
    "Trois, s'il y a deux plages, les séparer par un point-virgule.",
    "Quatre, contrôler que le minimum est inférieur à la moyenne, elle-même inférieure au maximum."],
7: ["Pour t'en souvenir, imagine quatre outils dans la même boîte.",
    "SOMME donne le total, MOYENNE le partage égal, MIN le plus petit et MAX le plus grand."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, écrire un point-virgule au lieu des deux-points. On n'additionne alors que deux cellules.",
    "Deuxième erreur, mettre zéro pour une note absente. Le zéro fait baisser la moyenne.",
    "Troisième erreur, une plage trop courte. Elle oublie des valeurs sans prévenir."],
9: ["À toi ! Voici trois questions de type examen, sur la plage A deux à A six.",
    "Un. Que renvoie la somme de A deux à A six ?",
    "Deux. Que renvoie la moyenne de A deux à A six ?",
    "Trois. Que renvoie le maximum moins le minimum ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Cinquante plus soixante-dix plus quatre-vingt-dix plus quarante donne deux cent cinquante. La cellule vide ne compte pas.",
     "Deux. Il y a quatre valeurs numériques. Deux cent cinquante divisé par quatre donne soixante-deux virgule cinq.",
     "Trois. Quatre-vingt-dix moins quarante donne cinquante.",
     "À retenir. MOYENNE ignore les cellules vides, mais pas les zéros."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
