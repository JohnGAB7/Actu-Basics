# Carrousel Excel (FR) de rattrapage, Niveau 2, compétence 4 « SI, ET et OU » (09/01/2027, 19 h ; vidéo du Niveau 2
# sortie le 26/12). Notions : Niveau 1, compétences 1 à 3. Actu-Basics Assurance, entreprise fictive (DEC-037).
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

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Faire décider Excel</div>
<h1 style="font-size:70px;max-width:720px">Un client de 18 ans classé <span class="hl">« Mineur »</span>&nbsp;?</h1>
<div style="margin-top:34px">{barre("C2", '=SI(B2&gt;18;"Majeur";"Mineur")')}</div>
<p class="lead" style="margin-top:26px">« Au moins 18 » s'écrit <b class="hl mono">&gt;=18</b>. Une condition mal traduite donne une mauvaise décision.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 4</div>
<h2 style="font-size:58px">Un test, deux réponses</h2>
<div class="card" style="margin-top:24px;text-align:center;font-size:34px" ><span class="mono">=SI(test;si_vrai;si_faux)</span></div>
<div class="card" style="margin-top:16px;font-size:29px;line-height:1.5">Un <b>test logique</b> compare et renvoie VRAI ou FAUX :<br><span class="mono">=  &lt;&gt;  &lt;  &gt;  &lt;=  &gt;=</span></div>
<div class="card" style="margin-top:16px;font-size:29px;line-height:1.5"><b>ET</b> exige toutes les conditions, <b>OU</b> en demande au moins une. Un texte s'écrit <b>entre guillemets</b>.</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · la frontière</div>
<h2 style="font-size:56px">B2 = 18</h2>
<div style="margin-top:22px">{barre("C2", '=SI(B2&gt;=18;"Majeur";"Mineur")')}</div>
<div class="card" style="margin-top:16px;font-size:31px;line-height:1.6">18 ≥ 18 est VRAI → <b class="hl">Majeur</b>.<br>Avec <span class="mono">&gt;</span> : 18 &gt; 18 est FAUX → Mineur.</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · une remise</div>
<h2 style="font-size:52px">Aucun sinistre : 10 % de remise</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:14px">{feuille([(1, [("Contrat", ""), ("Sinistres", ""), ("Prime", ""), ("À payer", "")]), (2, [("C01", ""), ("0", ""), ("500", ""), ("450", "ok")]), (3, [("C02", ""), ("2", ""), ("500", ""), ("500", "ok")])], entete=("A", "B", "C", "D"), larg=(150, 160, 130, 150))}</div>
<div style="margin-top:14px">{barre("D2", "=SI(B2=0;C2*0,9;C2)")}</div>
<div class="card" style="margin-top:12px;font-size:29px;line-height:1.5">C01 : 0 = 0 VRAI → 500 × 0,9 = 450. C02 : FAUX → 500.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · ET</div>
<h2 style="font-size:52px">Bonus si 25 ans ou plus ET aucun sinistre</h2>
<div style="margin-top:20px">{barre("D2", '=SI(ET(B2&gt;=25;C2=0);"Bonus";"Standard")')}</div>
<div class="card" style="margin-top:16px;font-size:30px;line-height:1.6">30 ans, 0 sinistre : VRAI et VRAI → <b class="hl">Bonus</b>.<br>22 ans, 0 sinistre : FAUX et VRAI → <b>Standard</b>.</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · OU</div>
<h2 style="font-size:52px">À revoir si 3 sinistres ou plus OU prime &gt; 2 000</h2>
<div style="margin-top:20px">{barre("D2", '=SI(OU(B2&gt;=3;C2&gt;2000);"À revoir";"OK")')}</div>
<div class="card" style="margin-top:16px;font-size:30px;line-height:1.6">1 sinistre, prime 2 500 : FAUX ou VRAI → <b class="hl">À revoir</b>.<br>1 sinistre, prime 800 : FAUX ou FAUX → <b>OK</b>.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Des portes à franchir.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🚪🚪</div><div style="font-weight:800;font-size:30px">ET</div><div class="note">toutes les portes doivent être ouvertes</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🚪</div><div style="font-weight:800;font-size:30px">OU</div><div class="note">une seule porte ouverte suffit</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("« au moins 18 » : &gt;18", "« au moins 18 » : &gt;=18", "Au moins inclut la frontière.")}
{piege("=SI(B2&gt;10;Oui;Non)", '=SI(B2&gt;10;"Oui";"Non")', "Sans guillemets : erreur #NOM?.")}
{piege("=SI(B2&gt;10,1,0)", "=SI(B2&gt;10;1;0)", "Excel en français sépare par des points-virgules.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen. B2 = 40.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div>Que renvoie <span class="mono">=SI(B2&gt;50;"Haut";"Bas")</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div>Que renvoie <span class="mono">=SI(ET(B2&gt;=30;B2&lt;=40);1;0)</span>&nbsp;?</div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div>Que renvoie <span class="mono">=SI(OU(B2&lt;10;B2&gt;45);"X";"Y")</span>&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">Bas</div><div class="note" style="margin-top:2px">40 &gt; 50 est FAUX.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">1</div><div class="note" style="margin-top:2px">40 ≥ 30 VRAI et 40 ≤ 40 VRAI.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">Y</div><div class="note" style="margin-top:2px">40 &lt; 10 FAUX et 40 &gt; 45 FAUX.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">SI teste, puis choisit.<br>ET : toutes. OU : au moins une.</div>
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
1: ["Un client de dix-huit ans, classé mineur ?",
    "La formule teste si l'âge est strictement supérieur à dix-huit.",
    "Au moins dix-huit s'écrit supérieur ou égal à dix-huit. Une condition mal traduite donne une mauvaise décision."],
2: ["Définition. La fonction SI effectue un test logique, puis renvoie une valeur si le test est vrai, et une autre s'il est faux.",
    "Un test logique est une comparaison, qui renvoie VRAI ou FAUX. On compare avec égal, différent, inférieur, supérieur, inférieur ou égal, et supérieur ou égal.",
    "La fonction ET exige toutes les conditions, et la fonction OU en demande au moins une.",
    "Une réponse en texte s'écrit toujours entre guillemets."],
3: ["Premier exemple résolu, la frontière. B deux vaut dix-huit.",
    "Avec supérieur ou égal, dix-huit supérieur ou égal à dix-huit est vrai. La réponse est majeur.",
    "Avec strictement supérieur, le test est faux, et la réponse devient mineur."],
4: ["Deuxième exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "Sans aucun sinistre, le client a dix pour cent de remise.",
    "La formule est SI, B deux égal zéro, alors C deux fois zéro virgule neuf, sinon C deux.",
    "Pour le contrat un, le test est vrai. Cinq cents fois zéro virgule neuf donne quatre cent cinquante.",
    "Pour le contrat deux, avec deux sinistres, le test est faux. Il paie cinq cents."],
5: ["Troisième exemple résolu, la fonction ET.",
    "Le bonus exige un âge d'au moins vingt-cinq ans, et aucun sinistre.",
    "À trente ans sans sinistre, les deux tests sont vrais. La réponse est bonus.",
    "À vingt-deux ans sans sinistre, le premier test est faux. La réponse est standard."],
6: ["Quatrième exemple résolu, la fonction OU.",
    "Le dossier est à revoir avec au moins trois sinistres, ou une prime supérieure à deux mille.",
    "Un sinistre et une prime de deux mille cinq cents, un test est vrai. Le dossier est à revoir.",
    "Un sinistre et une prime de huit cents, les deux tests sont faux. Le dossier est OK."],
7: ["Pour t'en souvenir, imagine des portes à franchir.",
    "Avec ET, toutes les portes doivent être ouvertes.",
    "Avec OU, une seule porte ouverte suffit."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, traduire au moins dix-huit par strictement supérieur. Au moins inclut la frontière.",
    "Deuxième erreur, écrire une réponse en texte sans guillemets. Excel affiche l'erreur nom.",
    "Troisième erreur, séparer les arguments par des virgules. Excel en français utilise des points-virgules."],
9: ["À toi ! Voici trois questions de type examen. B deux vaut quarante.",
    "Un. Que renvoie SI, B deux supérieur à cinquante, haut, sinon bas ?",
    "Deux. Que renvoie SI, ET, B deux supérieur ou égal à trente, et B deux inférieur ou égal à quarante, alors un, sinon zéro ?",
    "Trois. Que renvoie SI, OU, B deux inférieur à dix, ou B deux supérieur à quarante-cinq, alors X, sinon Y ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Quarante supérieur à cinquante est faux. La réponse est bas.",
     "Deux. Les deux tests sont vrais. La réponse est un.",
     "Trois. Les deux tests sont faux. La réponse est Y.",
     "À retenir. SI teste, puis choisit. ET exige toutes les conditions, OU au moins une."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
