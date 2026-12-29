# Carrousel Excel (FR), tiré de la leçon publiée « Excel, analyse de données (Niveau 3) »,
# compétences 4 « validation des données » et 5 « choisir le bon graphique » (Shorts du 01/01/2027).
# Notions utilisées : Niveaux 1 et 2 (cellules, saisie, formules, SOMME) et Niveau 3, compétences 1 à 5.
# Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
CHAINE = "excel-fr"
TAG = "EXCEL · NIVEAU 3"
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




def colonnes(vals, bas, haut, couleur="#33C481", w=300, h=220, noms=None):
    """Petit graphique en colonnes : axe de bas à haut."""
    n = len(vals); lb = w / (2 * n + 1); svg = ""
    for i, v in enumerate(vals):
        hh = (v - bas) / (haut - bas) * (h - 30)
        x = lb * (2 * i + 1)
        svg += f"<rect x='{x:.0f}' y='{h - 24 - hh:.0f}' width='{lb:.0f}' height='{hh:.0f}' rx='4' fill='{couleur}'/>"
        if noms:
            svg += f"<text x='{x + lb / 2:.0f}' y='{h - 4}' font-size='18' fill='#8A93A6' text-anchor='middle'>{noms[i]}</text>"
    svg += f"<line x1='0' y1='{h - 24}' x2='{w}' y2='{h - 24}' stroke='#8A93A6' stroke-width='2'/>"
    svg += f"<text x='4' y='{h - 30}' font-size='18' fill='#F2B134'>{bas}</text>"
    return f"<svg viewBox='0 0 {w} {h}' width='{w}' height='{h}'>{svg}</svg>"


COURBE = """<svg viewBox="0 0 220 140" width="220" height="140"><polyline points="10,110 50,92 90,98 130,64 170,50 210,26" fill="none" stroke="#33C481" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><line x1="6" y1="128" x2="214" y2="128" stroke="#8A93A6" stroke-width="2"/></svg>"""
SECTEURS = """<svg viewBox="0 0 140 140" width="140" height="140"><circle cx="70" cy="70" r="60" fill="#33C481"/><path d="M70 70 L70 10 A60 60 0 0 1 127 88 Z" fill="#F2B134"/><path d="M70 70 L127 88 A60 60 0 0 1 40 122 Z" fill="#3BA3F5"/></svg>"""

S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker">Deux pièges du même tableau</div>
<h1 style="font-size:76px">« Auto », « auto », « AUTO »… et un graphique qui <span class="hl">ment</span>.</h1>
<div style="display:flex;gap:22px;margin-top:44px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">Saisie libre</div>
    <div class="mono" style="font-size:34px;line-height:1.5;margin-top:10px">Auto<br>auto<br><span class="hl">Atuo</span></div>
    <div class="note">Trois orthographes : trois catégories.</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">Axe à 970</div>
    {colonnes([980, 1000], 970, 1002, noms=["2025", "2026"], w=260, h=200)}
    <div class="note">Hausse de 2 %, colonne trois fois plus haute.</div></div>
</div>
<p class="lead" style="margin-top:36px">Deux outils les règlent : la <b class="hl">validation des données</b> et le <b class="hl">bon graphique</b>.</p>
""")

S[2] = ("light", """
<div class="kicker">Définition · compétence 4</div>
<h2>La validation des données</h2>
<div class="card" style="margin-top:36px">
  <div style="font-size:33px;line-height:1.45;font-weight:600">Elle limite ce qu'on peut saisir dans une cellule. Une saisie qui ne respecte pas la règle est <b>refusée</b> par un message d'erreur.</div>
</div>
<div class="card" style="margin-top:22px">
  <div class="lab">Où la trouver</div>
  <div style="font-size:32px;line-height:1.5;margin-top:10px">Onglet <b>Données</b> → <b>Validation des données</b> → case <b>Autoriser</b> :</div>
  <div style="font-size:31px;line-height:1.55;margin-top:8px">nombre entier · décimal · <b>liste</b> · date</div>
</div>
<p class="lead" style="margin-top:30px">Une <b>liste</b> devient un <b>menu déroulant</b> : l'orthographe est imposée.</p>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · les contrats d'Actu-Basics Assurance</div>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:16px">{feuille([(1, [("Contrat", ""), ("Prime", ""), ("", "")]),
          (2, [("Auto ▾", "sel"), ("400 €", ""), ("", "")]),
          (3, [("Habitation ▾", "sel"), ("300 €", ""), ("", "")]),
          (4, [("Santé ▾", "sel"), ("-50 €", "err"), ("refusé", "err")])],
         entete=("A", "B", "C"), larg=(300, 170, 180))}</div>
<div class="card" style="margin-top:24px;padding:24px 32px">
  <div class="lab">Colonne A · Autoriser : Liste</div>
  <div class="mono" style="font-size:30px;margin-top:8px">Source : Auto;Habitation;Santé;Vie</div>
</div>
<div class="card" style="margin-top:16px;padding:24px 32px">
  <div class="lab">Colonne B · Autoriser : Décimal</div>
  <div style="font-size:30px;margin-top:8px">entre <b>0</b> et <b>5 000</b> : la saisie de −50 est bloquée.</div>
</div>
""")

S[4] = ("light", f"""
<div class="kicker">Le complément indispensable</div>
<h2 style="font-size:58px">Les données déjà là ne sont <span class="hl">pas</span> vérifiées.</h2>
<div style="margin-top:30px">{feuille([(1, [("Contrat", ""), ("Prime", "")]),
          (2, [("Auto", ""), ("400 €", "")]),
          (3, [("Habitation", ""), ("7 500 €", "err")]),
          (4, [("auto ", "err"), ("500 €", "")])],
         entete=("A", "B"), larg=(300, 200))}</div>
<div class="card" style="margin-top:26px">
  <div style="font-size:32px;line-height:1.5">Onglet <b>Données</b> → flèche de <b>Validation des données</b> → <b>Entourer les données non valides</b>.</div>
  <div class="note">Excel entoure en rouge 7 500 € (plus de 5 000) et « auto » (hors liste).</div>
</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Définition · compétence 5</div>
<h2>C'est la <span class="hl">question</span> qui choisit le graphique.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
  <div class="card" style="display:flex;align-items:center;gap:26px;padding:20px 30px">{colonnes([3, 5, 2, 4], 0, 5.2, w=150, h=120)}
    <div><div class="lab">Comparer des catégories</div><div style="font-size:36px;font-weight:700">Colonnes ou barres</div></div></div>
  <div class="card" style="display:flex;align-items:center;gap:26px;padding:20px 30px">{COURBE.replace('220', '150', 2).replace('140"', '120"', 1)}
    <div><div class="lab">Suivre une évolution</div><div style="font-size:36px;font-weight:700">Courbe</div></div></div>
  <div class="card" style="display:flex;align-items:center;gap:26px;padding:20px 30px"><div style="width:150px;text-align:center">{SECTEURS}</div>
    <div><div class="lab">Les parts d'un tout</div><div style="font-size:36px;font-weight:700">Secteurs, peu de parts</div></div></div>
</div>
<p class="note" style="margin-top:18px">Onglet Insertion → Graphiques recommandés.</p>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 2 · le graphique qui ment</div>
<h2 style="font-size:54px">Primes : 980 000 € puis 1 000 000 €</h2>
<div style="display:flex;gap:22px;margin-top:30px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">Axe à 970 000</div>
    {colonnes([980, 1000], 970, 1002, noms=["2025", "2026"], w=260, h=220)}
    <div class="note">10 contre 30 au-dessus de l'axe : × 3 à l'œil.</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">Axe à 0</div>
    {colonnes([980, 1000], 0, 1040, noms=["2025", "2026"], w=260, h=220)}
    <div class="note">Presque la même hauteur.</div></div>
</div>
<div class="card" style="margin-top:22px;font-size:30px;line-height:1.55">Vraie hausse : (1 000 000 − 980 000) ÷ 980 000 = 20 000 ÷ 980 000 ≈ <b>2,04 %</b>.<br>L'axe des colonnes commence <b>toujours à zéro</b>.</div>
""")

S[7] = ("dark", """
<div class="kicker">Exemple résolu 3 · quelle question&nbsp;?</div>
<h2 style="font-size:58px">Un tableau, trois graphiques.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
  <div class="card" style="padding:22px 32px"><div class="lab">« Quel contrat rapporte le plus ? »</div><div style="font-size:34px;font-weight:700;margin-top:6px">→ <span class="hl">Colonnes</span> : Auto, Habitation, Santé, Vie</div></div>
  <div class="card" style="padding:22px 32px"><div class="lab">« Les primes montent-elles de janvier à décembre ? »</div><div style="font-size:34px;font-weight:700;margin-top:6px">→ <span class="hl">Courbe</span> : 12 mois dans l'ordre</div></div>
  <div class="card" style="padding:22px 32px"><div class="lab">« Quelle part du total pour chaque contrat ? »</div><div style="font-size:34px;font-weight:700;margin-top:6px">→ <span class="hl">Secteurs</span> : 4 parts qui font 100 %</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Règle posée, c'est fini", "+ Entourer les données non valides", "La validation ne contrôle que les nouvelles saisies.")}
{piege("Secteurs pour 12 mois", "Courbe pour 12 mois", "Des mois ne sont pas les parts d'un tout : c'est une évolution.")}
{piege("Axe des colonnes à 970", "Axe des colonnes à 0", "Sinon, une petite hausse paraît énorme.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:34px">
  <div class="card" style="padding:22px 30px;font-size:31px;display:flex;align-items:flex-start"><span class="num">1</span><div>Une colonne « Âge de l'assuré », de 18 à 99 ans. Quel type choisir dans <b>Autoriser</b>, avec quelles bornes&nbsp;?</div></div>
  <div class="card" style="padding:22px 30px;font-size:31px;display:flex;align-items:flex-start"><span class="num">2</span><div>Les sinistres de chaque semaine sur un an. Quel graphique&nbsp;?</div></div>
  <div class="card" style="padding:22px 30px;font-size:31px;display:flex;align-items:flex-start"><span class="num">3</span><div>Colonnes de 480 et 500, axe qui part de 470. Combien de fois plus haute paraît la 2<sup>e</sup>&nbsp;? Quelle est la vraie hausse&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:28px;font-size:32px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">Nombre entier, entre 18 et 99</div><div class="note" style="margin-top:2px">Un âge n'a pas de virgule ; les bornes bloquent 9 ou 190.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">Une courbe</div><div class="note" style="margin-top:2px">52 semaines dans l'ordre : c'est une évolution.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">3 fois · vraie hausse ≈ 4,17 %</div><div class="note" style="margin-top:2px">(500 − 470) ÷ (480 − 470) = 30 ÷ 10 = 3 ; (500 − 480) ÷ 480 = 20 ÷ 480 ≈ 4,17 %.</div></div></div>
</div>
<div class="card" style="margin-top:26px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:34px;line-height:1.35;margin-top:10px;font-weight:700">Valider à la saisie, puis entourer l'existant.<br>La question choisit le graphique ; l'axe part de 0.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:24px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 3 complet, avec ses exercices :</b><br>« Excel, analyse de données » · lien en bio</div>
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
1: ["Auto, auto en minuscules, et même une faute de frappe.", "Dans un tableau, trois orthographes font trois catégories.",
    "Et ce graphique montre une colonne trois fois plus haute, pour une hausse de deux pour cent.",
    "Deux outils règlent ces pièges, la validation des données et le bon graphique."],
2: ["Définition. La validation des données limite ce qu'on peut saisir dans une cellule.",
    "Une saisie qui ne respecte pas la règle est refusée par un message d'erreur.",
    "On l'ouvre dans l'onglet Données, avec le bouton Validation des données.",
    "Dans la case Autoriser, on choisit un nombre entier, un nombre décimal, une liste ou une date.",
    "Une liste devient un menu déroulant, et l'orthographe est imposée."],
3: ["Exemple résolu, avec Actu-Basics Assurance, une entreprise fictive.",
    "Pour la colonne A, on autorise une liste, Auto, Habitation, Santé et Vie.",
    "Chaque cellule affiche alors un menu déroulant.",
    "Pour la colonne B, on autorise un nombre décimal entre zéro et cinq mille.",
    "Si quelqu'un tape moins cinquante euros, la saisie est bloquée."],
4: ["Attention, les données déjà présentes ne sont pas vérifiées.",
    "Ici, sept mille cinq cents euros et le mot auto, avec une espace, étaient là avant la règle.",
    "Dans l'onglet Données, ouvre la flèche du bouton Validation des données.",
    "Choisis Entourer les données non valides, et Excel les entoure en rouge."],
5: ["Définition. Un graphique est une image des données qui répond à une question précise.",
    "Pour comparer des catégories, on choisit des colonnes ou des barres.",
    "Pour suivre une évolution dans le temps, on choisit une courbe.",
    "Pour montrer la part de chaque élément dans un tout, on choisit des secteurs, avec peu de parts.",
    "Le bouton Graphiques recommandés, dans l'onglet Insertion, propose des choix."],
6: ["Deuxième exemple résolu, le graphique qui ment.",
    "Les primes passent de neuf cent quatre-vingt mille euros à un million d'euros.",
    "Avec un axe qui part de neuf cent soixante-dix mille, les colonnes dépassent l'axe de dix et de trente. L'œil voit trois fois plus.",
    "Avec un axe qui part de zéro, les deux colonnes ont presque la même hauteur.",
    "La vraie hausse vaut vingt mille divisé par neuf cent quatre-vingt mille, environ deux virgule zéro quatre pour cent.",
    "Retiens que l'axe des colonnes commence toujours à zéro."],
7: ["Troisième exemple, un tableau et trois questions.",
    "Quel contrat rapporte le plus ? On compare des catégories, donc des colonnes.",
    "Les primes montent-elles de janvier à décembre ? C'est une évolution, donc une courbe.",
    "Quelle part du total pour chaque contrat ? Quatre parts qui font cent pour cent, donc des secteurs."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, croire que la règle vérifie tout. Pense à entourer les données non valides.",
    "Deuxième erreur, des secteurs pour douze mois. Des mois forment une évolution, donc une courbe.",
    "Troisième erreur, un axe des colonnes qui ne part pas de zéro. Une petite hausse paraît énorme."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. Une colonne donne l'âge de l'assuré, de dix-huit à quatre-vingt-dix-neuf ans. Quel type choisir, avec quelles bornes ?",
    "Deux. On a les sinistres de chaque semaine sur un an. Quel graphique choisir ?",
    "Trois. Deux colonnes valent quatre cent quatre-vingts et cinq cents, avec un axe qui part de quatre cent soixante-dix.",
    "Combien de fois plus haute paraît la deuxième, et quelle est la vraie hausse ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Un nombre entier, entre dix-huit et quatre-vingt-dix-neuf, car un âge n'a pas de virgule.",
     "Deux. Une courbe, car cinquante-deux semaines dans l'ordre forment une évolution.",
     "Trois. Au-dessus de l'axe, trente divisé par dix donne trois fois plus haute.",
     "La vraie hausse vaut vingt divisé par quatre cent quatre-vingts, environ quatre virgule dix-sept pour cent.",
     "À retenir. On valide à la saisie, puis on entoure l'existant. La question choisit le graphique, et l'axe part de zéro."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
