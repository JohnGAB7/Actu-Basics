# Carrousel Excel (FR) de rattrapage, Niveau 2, compétence 3 « NB et NBVAL » (08/01/2027, 19 h ; vidéo du Niveau 2
# sortie le 26/12). Notions : Niveau 1, compétences 1 et 2 (plages, SOMME). Actu-Basics Assurance, entreprise fictive (DEC-037).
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

G = "<span style='float:left'>{}</span>".format


def tab(MA="", MB=""):
    return feuille([(1, [("Contrat", ""), ("Prime", "")]), (2, [("C01", ""), ("400", MA)]), (3, [("C02", ""), ("250", MA)]), (4, [("C03", ""), ("", "")]), (5, [("C04", ""), (G("300"), MB)]), (6, [("C05", ""), ("12/01/2027", MA)]), (7, [("C06", ""), (G("en attente"), MB)])], entete=("A", "B"), larg=(200, 260))


S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Compter des cellules</div>
<h1 style="font-size:72px;max-width:720px">6 contrats… NB dit <span class="hl">3</span>, NBVAL dit <span class="hl">5</span>&nbsp;?</h1>
<div style="margin-top:30px">{tab()}</div>
<p class="lead" style="margin-top:24px">Les deux comptent, mais pas <b class="hl">la même chose</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 3</div>
<h2 style="font-size:58px">Deux fonctions pour compter</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px"><div class="lab">NB(plage)</div><div style="font-size:30px">compte les cellules qui contiennent un <b>nombre</b>. Les <b>dates</b> aussi : Excel les range comme des nombres.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">NBVAL(plage)</div><div style="font-size:30px">compte les cellules <b>non vides</b> : nombre, date ou texte.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">Cases vides</div><div style="font-size:30px">nombre de lignes − NBVAL.</div></div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · NB</div>
<h2 style="font-size:56px">Combien de nombres&nbsp;?</h2>
<div style="display:flex;gap:18px;margin-top:20px;align-items:flex-start">
<div>{tab(MA="ok")}</div>
<div class="card" style="flex:1;font-size:29px;line-height:1.6"><span class="mono">=NB(B2:B7)</span> → <b class="hl">3</b><br>400, 250 et la <b>date</b>.<div class="note">Le vide, le texte « en attente » et « 300 » aligné à gauche ne comptent pas.</div></div>
</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · NBVAL</div>
<h2 style="font-size:56px">Combien de cases remplies&nbsp;?</h2>
<div style="display:flex;gap:18px;margin-top:20px;align-items:flex-start">
<div>{tab(MA="ok", MB="ok")}</div>
<div class="card" style="flex:1;font-size:29px;line-height:1.6"><span class="mono">=NBVAL(B2:B7)</span> → <b class="hl">5</b><br>Seule B4 est vide.<br>Cases vides : 6 − 5 = <b>1</b>.</div>
</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · le faux nombre</div>
<h2 style="font-size:56px">« 300 » collé à gauche</h2>
<div class="card" style="margin-top:26px;font-size:31px;line-height:1.6">Un nombre aligné à <b>gauche</b> est souvent un <b>texte</b> : importé, ou tapé avec une espace.<br>NB l'ignore, et SOMME aussi.</div>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.55">Retape 300 dans la cellule : il passe à droite, et NB(B2:B7) donne <b class="hl">4</b>.</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · primes manquantes</div>
<h2 style="font-size:52px">Combien de contrats sans prime chiffrée&nbsp;?</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:16px">{barre("D2", "=NBVAL(A2:A7)-NB(B2:B7)")}</div>
<div class="card" style="margin-top:16px;font-size:31px;line-height:1.6">6 contrats − 3 primes chiffrées = <b class="hl">3</b> à compléter : C03, C04 et C06.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Deux détecteurs.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🔢</div><div style="font-weight:800;font-size:30px">NB</div><div class="note">ne sonne que pour les nombres et les dates</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">📦</div><div style="font-weight:800;font-size:30px">NBVAL</div><div class="note">sonne dès qu'une case n'est pas vide</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("=NB(A2:A7) sur des noms", "=NBVAL(A2:A7)", "NB ne compte pas le texte : il renvoie 0.")}
{piege("Les dates ne comptent pas", "NB compte les dates", "Une date est un nombre pour Excel.")}
{piege("300 aligné à gauche", "300 aligné à droite", "Un nombre en texte échappe à NB et à SOMME.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="margin-top:14px">{feuille([(2, [("12", "")]), (3, [(G("Paul"), "")]), (4, [("", "")]), (5, [("01/02/2027", "")]), (6, [(G("15"), "")])], entete=("A",), larg=(240,))}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:16px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Que renvoie <span class="mono">=NB(A2:A6)</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Que renvoie <span class="mono">=NBVAL(A2:A6)</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Combien de cases vides dans A2:A6&nbsp;?</div></div>
</div>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">2</div><div class="note" style="margin-top:2px">12 et la date. « 15 » à gauche est un texte.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">4</div><div class="note" style="margin-top:2px">Toutes les cases sauf A4.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">1</div><div class="note" style="margin-top:2px">5 cases − 4 remplies = 1.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">NB : les nombres et les dates.<br>NBVAL : tout ce qui n'est pas vide.</div>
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
1: ["Six contrats. La fonction NB dit trois, et la fonction NBVAL dit cinq ?",
    "Les deux fonctions comptent, mais pas la même chose."],
2: ["Définition. La fonction NB compte les cellules d'une plage qui contiennent un nombre.",
    "Les dates comptent aussi, car Excel les enregistre comme des nombres.",
    "La fonction NBVAL compte les cellules non vides, quel que soit leur contenu.",
    "Le nombre de cases vides s'obtient par différence, le nombre de lignes moins NBVAL."],
3: ["Premier exemple résolu, la fonction NB sur les primes.",
    "NB de B deux à B sept renvoie trois. Elle compte quatre cents, deux cent cinquante, et la date.",
    "La cellule vide, le texte en attente, et le trois cents aligné à gauche ne comptent pas."],
4: ["Deuxième exemple résolu, la fonction NBVAL.",
    "NBVAL de B deux à B sept renvoie cinq. Seule la cellule B quatre est vide.",
    "Le nombre de cases vides vaut six moins cinq, soit une."],
5: ["Troisième exemple résolu, le faux nombre.",
    "Un nombre aligné à gauche est souvent un texte. Il a été importé, ou tapé avec une espace.",
    "La fonction NB l'ignore, et la fonction SOMME aussi.",
    "Retape trois cents dans la cellule. Il passe à droite, et NB donne maintenant quatre."],
6: ["Quatrième exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "Combien de contrats n'ont pas de prime chiffrée ?",
    "On calcule NBVAL de A deux à A sept, moins NB de B deux à B sept.",
    "Six contrats moins trois primes chiffrées donne trois contrats à compléter."],
7: ["Pour t'en souvenir, imagine deux détecteurs.",
    "NB ne sonne que pour les nombres et les dates.",
    "NBVAL sonne dès qu'une case n'est pas vide."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, utiliser NB pour compter des noms. NB ne compte pas le texte, et renvoie zéro.",
    "Deuxième erreur, croire que les dates ne comptent pas. Pour Excel, une date est un nombre.",
    "Troisième erreur, un nombre enregistré comme texte. Il échappe à NB et à SOMME."],
9: ["À toi ! Voici trois questions de type examen, sur la plage A deux à A six.",
    "Un. Que renvoie NB de A deux à A six ?",
    "Deux. Que renvoie NBVAL de A deux à A six ?",
    "Trois. Combien de cases vides y a-t-il dans cette plage ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. NB renvoie deux, douze et la date. Le quinze aligné à gauche est un texte.",
     "Deux. NBVAL renvoie quatre, toutes les cases sauf A quatre.",
     "Trois. Cinq cases moins quatre remplies, cela fait une case vide.",
     "À retenir. NB compte les nombres et les dates, NBVAL tout ce qui n'est pas vide."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
