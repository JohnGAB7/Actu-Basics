# Carrousel Excel (FR) de rattrapage, Niveau 3, compétence 3 « La mise en forme conditionnelle » (13/01/2027, 19 h ; vidéo
# du Niveau 3 déjà sortie). Notions : Niveaux 1 et 2 (comparaisons, références mixtes). Actu-Basics Assurance, entreprise fictive.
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

def col(vals, regle):
    return feuille([(1, [("Prime", "")])] + [(i, [(v, "err" if regle(int(v)) else "")]) for i, v in enumerate(vals, start=2)], entete=("C",), larg=(220,))


SUP = (lambda x: x > 500)
SUPEG = (lambda x: x >= 500)

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">La mise en forme conditionnelle</div>
<h1 style="font-size:70px;max-width:720px">« À partir de 500 » en rouge… mais <span class="hl">500 reste blanc</span>&nbsp;?</h1>
<div style="margin-top:28px">{col(["400", "500", "900", "650"], SUP)}</div>
<p class="lead" style="margin-top:22px">La règle « supérieure à » <b class="hl">exclut</b> la frontière.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 3</div>
<h2 style="font-size:56px">Une couleur qui obéit à une règle</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="card" style="padding:20px 28px;font-size:29px">La <b>mise en forme conditionnelle</b> colore une cellule quand une <b>règle est vraie</b>. Onglet <b>Accueil</b>.</div>
  <div class="card" style="padding:20px 28px;font-size:29px">La règle est testée sur <b>chaque cellule</b> de la plage, et <b>recalculée</b> à chaque saisie.</div>
  <div class="card" style="padding:20px 28px;font-size:29px">Une règle écrite en <b>formule</b> peut colorer toute une ligne.</div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · « supérieure à 500 »</div>
<h2 style="font-size:56px">Deux cellules colorées</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="display:flex;gap:18px;margin-top:12px;align-items:flex-start">
<div>{col(["400", "500", "900", "650"], SUP)}</div>
<div class="card" style="flex:1;font-size:29px;line-height:1.6">Accueil › Mise en forme conditionnelle › Règles de mise en surbrillance › <b>Supérieur à</b> 500.<br>900 et 650 : oui. 500 &gt; 500 : <b>non</b>.</div>
</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · recalculée</div>
<h2 style="font-size:56px">On remplace 400 par 700</h2>
<div style="display:flex;gap:18px;margin-top:20px;align-items:flex-start">
<div>{col(["700", "500", "900", "650"], SUP)}</div>
<div class="card" style="flex:1;font-size:30px;line-height:1.6">C2 se colore <b>aussitôt</b> : la règle est testée à chaque saisie. Rien à refaire.</div>
</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · inclure la frontière</div>
<h2 style="font-size:56px">« 500 ou plus »</h2>
<div style="display:flex;gap:18px;margin-top:20px;align-items:flex-start">
<div>{col(["400", "500", "900", "650"], SUPEG)}</div>
<div class="card" style="flex:1;font-size:29px;line-height:1.6">Nouvelle règle › Utiliser une formule :<br><span class="mono hl">=C2&gt;=500</span><br>500 ≥ 500 : VRAI, 500 se colore.</div>
</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · toute la ligne</div>
<h2 style="font-size:56px">Colorer le contrat entier</h2>
<div style="margin-top:18px">{feuille([(1, [("Contrat", ""), ("Agence", ""), ("Prime", "")]), (2, [("C01", ""), ("<span style='float:left'>Liège</span>", ""), ("400", "")]), (3, [("C02", "err"), ("<span style='float:left'>Namur</span>", "err"), ("900", "err")]), (4, [("C03", "err"), ("<span style='float:left'>Mons</span>", "err"), ("650", "err")])], entete=("A", "B", "C"), larg=(170, 200, 160))}</div>
<div class="card" style="margin-top:14px;font-size:29px;line-height:1.5">On sélectionne <b>A2:C4</b>, formule <span class="mono hl">=$C2&gt;=500</span>. Le <b>$</b> fixe la colonne C : chaque cellule de la ligne regarde la prime.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Un surligneur automatique.</h2>
<div class="card" style="margin-top:36px;font-size:31px;line-height:1.7">Tu donnes la règle une fois. Excel repasse le surligneur <b class="hl">à chaque saisie</b>, sur chaque cellule.</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("« au moins 500 » : &gt;500", "« au moins 500 » : &gt;=500", "Supérieur à exclut la frontière.")}
{piege("Ligne entière : =C2&gt;=500", "Ligne entière : =$C2&gt;=500", "Sans $, chaque colonne regarde une autre cellule.")}
{piege("Six couleurs différentes", "Une ou deux couleurs", "Trop de couleurs, plus rien ne ressort.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:54px">Primes : 300, 450, 450, 800.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Règle « supérieure à 450 » : combien de cellules colorées&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Règle <span class="mono">=C2&gt;=450</span> : combien de cellules colorées&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Quelle formule colore toute la ligne quand la colonne D dépasse 100&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">1</div><div class="note" style="margin-top:2px">Seul 800 : 450 &gt; 450 est FAUX.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">3</div><div class="note" style="margin-top:2px">450, 450 et 800.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700"><span class="mono">=$D2&gt;100</span></div><div class="note" style="margin-top:2px">Le $ fixe la colonne D, la ligne reste libre.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Supérieur à exclut la frontière.<br>Pour une ligne entière : $ devant la colonne.</div>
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
1: ["Les primes à partir de cinq cents en rouge, mais cinq cents reste blanc ?",
    "La règle supérieure à exclut la frontière."],
2: ["Définition. La mise en forme conditionnelle applique une couleur à une cellule quand une règle est vraie.",
    "On la trouve dans l'onglet Accueil.",
    "La règle est testée sur chaque cellule de la plage, et recalculée dès qu'une valeur change.",
    "Une règle écrite sous forme de formule peut colorer toute une ligne."],
3: ["Premier exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "On choisit la règle supérieure à cinq cents.",
    "Neuf cents et six cent cinquante se colorent. Cinq cents supérieur à cinq cents est faux, donc cinq cents reste blanc."],
4: ["Deuxième exemple résolu, la règle est recalculée.",
    "On remplace quatre cents par sept cents. La cellule se colore aussitôt.",
    "La règle est testée à chaque saisie. Il n'y a rien à refaire."],
5: ["Troisième exemple résolu, inclure la frontière.",
    "On crée une règle avec une formule, C deux supérieur ou égal à cinq cents.",
    "Cinq cents supérieur ou égal à cinq cents est vrai. Cette fois, cinq cents se colore."],
6: ["Quatrième exemple résolu, colorer toute la ligne.",
    "On sélectionne la plage de A deux à C quatre, et on écrit la formule dollar C deux supérieur ou égal à cinq cents.",
    "Le dollar fixe la colonne C. Chaque cellule de la ligne regarde donc la prime.",
    "Les contrats deux et trois se colorent en entier."],
7: ["Pour t'en souvenir, imagine un surligneur automatique.",
    "Tu donnes la règle une fois. Excel repasse le surligneur à chaque saisie, sur chaque cellule."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, traduire au moins cinq cents par strictement supérieur. Supérieur à exclut la frontière.",
    "Deuxième erreur, oublier le dollar pour une ligne entière. Chaque colonne regarde alors une autre cellule.",
    "Troisième erreur, utiliser trop de couleurs. Plus rien ne ressort."],
9: ["À toi ! Les primes valent trois cents, quatre cent cinquante, quatre cent cinquante et huit cents.",
    "Un. Avec la règle supérieure à quatre cent cinquante, combien de cellules sont colorées ?",
    "Deux. Avec la formule C deux supérieur ou égal à quatre cent cinquante, combien de cellules sont colorées ?",
    "Trois. Quelle formule colore toute la ligne quand la colonne D dépasse cent ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Une seule, huit cents. Quatre cent cinquante supérieur à quatre cent cinquante est faux.",
     "Deux. Trois cellules, les deux quatre cent cinquante et huit cents.",
     "Trois. Dollar D deux supérieur à cent. Le dollar fixe la colonne D, et la ligne reste libre.",
     "À retenir. Supérieur à exclut la frontière, et pour une ligne entière, on met le dollar devant la colonne."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
