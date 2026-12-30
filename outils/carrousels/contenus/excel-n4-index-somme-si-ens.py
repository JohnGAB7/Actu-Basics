# Carrousel Excel (FR) du 03/01/2027, qui couvre les Shorts du jour « INDEX et EQUIV » et « SOMME.SI.ENS et NB.SI.ENS »
# (Niveau 4, compétences 2 et 3 ; vidéo longue du Niveau 4 sortie le 02/01). Notions utilisées : Niveaux 1 à 4
# (plages, références, SOMME, NB, RECHERCHEX). Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
TAG = "EXCEL · NIVEAU 4"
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


def barre(nom, formule, taille=None):
    st = f" style='font-size:{taille}px'" if taille else ""
    return f"<div class='barre'><span class='nom'>{nom}</span><span class='fx'>fx</span><span class='fo'{st}>{formule}</span></div>"


def piege(faux, vrai, pourquoi):
    return f"""<div class="card" style="padding:24px 32px">
<div class="wrong" style="font-size:34px"><span class="mark">✕</span><span class="t mono">{faux}</span></div>
<div class="right" style="font-size:34px;margin-top:10px"><span class="mark">✓</span><span class="mono">{vrai}</span></div>
<div class="note" style="margin-left:76px">{pourquoi}</div></div>"""





T = [('C01', 'Auto', 'Nord', '400'), ('C02', 'Habitation', 'Sud', '300'), ('C03', 'Auto', 'Sud', '500'), ('C04', 'Santé', 'Nord', '800'), ('C05', 'Auto', 'Nord', '200')]
L4 = ("A", "B", "C", "D")
W4 = (130, 230, 150, 130)


def table(marque=None, cols=None):
    """Table des contrats ; marque = lignes à surligner (numéros de ligne Excel) ; cols = colonnes à surligner."""
    marque = marque or []
    cols = cols or []
    lignes = [(1, [("Contrat", ""), ("Type", ""), ("Région", ""), ("Prime", "")])]
    for i, t in enumerate(T, start=2):
        lignes.append((i, [(v, "ok" if (i in marque and (not cols or L4[j] in cols)) else "") for j, v in enumerate(t)]))
    return feuille(lignes, entete=L4, larg=W4)


S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Deux outils pour tout Excel</div>
<h1 style="font-size:72px;max-width:720px">Trouver une prime, puis <span class="hl">additionner sous conditions</span>.</h1>
<div style="margin-top:34px">{table()}</div>
<p class="lead" style="margin-top:26px"><b class="hl">INDEX et EQUIV</b> cherchent. <b class="hl">SOMME.SI.ENS</b> et <b class="hl">NB.SI.ENS</b> additionnent et comptent.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions · compétences 2 et 3</div>
<h2 style="font-size:58px">Position, valeur, conditions</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="card" style="padding:20px 28px"><div class="lab">EQUIV</div><div style="font-size:30px;line-height:1.45">renvoie la <b>position</b> d'une valeur dans une plage. Le troisième argument <b>0</b> veut dire « exacte ».</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">INDEX</div><div style="font-size:30px;line-height:1.45">renvoie la <b>valeur</b> placée à une position donnée dans une plage.</div></div>
  <div class="card" style="padding:20px 28px"><div class="lab">SOMME.SI.ENS · NB.SI.ENS</div><div style="font-size:30px;line-height:1.45">additionne (ou compte) les lignes où <b>toutes</b> les conditions sont vraies. Chaque critère entre guillemets.</div></div>
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · EQUIV puis INDEX</div>
<h2 style="font-size:54px">À quelle position est C03&nbsp;?</h2>
<div style="margin-top:22px">{barre("F2", '=EQUIV("C03";A2:A6;0)')}{table([4])}</div>
<div class="card" style="margin-top:20px;font-size:30px;line-height:1.5">C03 est la <b>3<sup>e</sup></b> valeur de A2:A6 : EQUIV renvoie <b class="hl">3</b>.<br>
<span class="mono">=INDEX(D2:D6;3)</span> lit la 3<sup>e</sup> prime : <b class="hl">500</b>.
<div class="note">Position 3 dans la plage, c'est la ligne 4 de la feuille : la plage commence en ligne 2.</div></div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · les deux ensemble</div>
<h2 style="font-size:54px">La prime du contrat C04</h2>
<p class="note" style="margin-top:0">Actu-Basics Assurance est une entreprise fictive.</p>
<div style="margin-top:12px">{barre("F2", '=INDEX(D2:D6;EQUIV("C04";A2:A6;0))')}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:18px">
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">1</span> EQUIV, à l'intérieur : C04 est en position <b>4</b>.</div>
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">2</span> INDEX, autour : la 4<sup>e</sup> prime de D2:D6.</div>
  <div class="card" style="padding:18px 28px;font-size:30px"><span class="num">3</span> Résultat : <b class="hl">800</b>, comme RECHERCHEX, dans toutes les versions.</div>
</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · SOMME.SI.ENS</div>
<h2 style="font-size:52px">Primes Auto de la région Nord</h2>
<div style="margin-top:20px">{barre("F2", '=SOMME.SI.ENS(D2:D6;B2:B6;"Auto";C2:C6;"Nord")', 21)}{table([2, 6])}</div>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.5">Lignes Auto <b>et</b> Nord : C01 et C05.<br>400 + 200 = <b class="hl">600</b>.
<div class="note">C03 est Auto mais au Sud : une seule condition fausse suffit à l'écarter.</div></div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · NB.SI.ENS</div>
<h2 style="font-size:54px">Combien de contrats Auto à plus de 300&nbsp;?</h2>
<div style="margin-top:20px">{barre("F3", '=NB.SI.ENS(B2:B6;"Auto";D2:D6;">300")')}{table([2, 4])}</div>
<div class="card" style="margin-top:18px;font-size:30px;line-height:1.5">Auto : C01, C03, C05. Primes supérieures à 300 : 400 et 500.<br>Résultat : <b class="hl">2</b>.
<div class="note">L'opérateur va dans les guillemets : ">300".</div></div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Un GPS et un filtre.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;padding:28px 22px"><div style="font-size:60px">📍</div><div style="font-weight:800;font-size:32px;margin-top:8px">EQUIV</div><div class="note">donne l'adresse : « 3<sup>e</sup> place ».</div><div style="font-weight:800;font-size:32px;margin-top:18px">INDEX</div><div class="note">va à l'adresse et lit la valeur.</div></div>
  <div class="card" style="flex:1;padding:28px 22px"><div style="font-size:60px">🧺</div><div style="font-weight:800;font-size:32px;margin-top:8px">.SI.ENS</div><div class="note">ne laisse passer que les lignes qui cochent <b>toutes</b> les cases, puis additionne ou compte.</div></div>
</div>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege('=EQUIV("C03";A2:A6)', '=EQUIV("C03";A2:A6;0)', "Sans le 0, la recherche n'est plus exacte.")}
{piege('SOMME.SI.ENS(B2:B6;"Auto";D2:D6)', 'SOMME.SI.ENS(D2:D6;B2:B6;"Auto")', "La plage à additionner vient en premier.")}
{piege('NB.SI.ENS(D2:D6;>300)', 'NB.SI.ENS(D2:D6;">300")', "L'opérateur va dans les guillemets.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="margin-top:14px">{table()}</div>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:16px">
  <div class="card" style="padding:16px 26px;font-size:28px;display:flex;align-items:flex-start"><span class="num">1</span><div>Que renvoie <span class="mono">=EQUIV("C05";A2:A6;0)</span>&nbsp;?</div></div>
  <div class="card" style="padding:16px 26px;font-size:28px;display:flex;align-items:flex-start"><span class="num">2</span><div>Que renvoie <span class="mono">=INDEX(C2:C6;EQUIV("C02";A2:A6;0))</span>&nbsp;?</div></div>
  <div class="card" style="padding:16px 26px;font-size:28px;display:flex;align-items:flex-start"><span class="num">3</span><div>Écris la formule du total des primes du Sud, et donne son résultat.</div></div>
</div>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">5</div><div class="note" style="margin-top:2px">C05 est la 5<sup>e</sup> valeur de A2:A6.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">Sud</div><div class="note" style="margin-top:2px">C02 est en position 2 ; la 2<sup>e</sup> région de C2:C6 est Sud.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:30px;font-weight:700" class="mono">=SOMME.SI.ENS(D2:D6;C2:C6;"Sud")</div><div class="note" style="margin-top:2px">C02 et C03 : 300 + 500 = 800.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">EQUIV à l'intérieur, INDEX autour.<br>SOMME.SI.ENS : la somme d'abord, puis les paires.</div>
</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:24px">
  <img class="logo" src="{LOGO}" style="width:116px;height:116px;border-radius:20px">
  <div style="font-size:26px;line-height:1.45;color:#2A3346"><b>Le Niveau 4 complet, avec ses exercices :<br>« Excel, fonctions avancées » ·</b><br>lien en bio</div>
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
1: ["Trouver la prime d'un contrat, puis additionner seulement certaines lignes.",
    "Deux outils le font dans toutes les versions d'Excel.",
    "INDEX et EQUIV cherchent. SOMME.SI.ENS et NB.SI.ENS additionnent et comptent."],
2: ["Commençons d'abord par les définitions.",
    "La fonction EQUIV renvoie la position d'une valeur dans une plage. Son troisième argument, zéro, demande une correspondance exacte.",
    "La fonction INDEX renvoie la valeur placée à une position donnée dans une plage.",
    "La fonction SOMME.SI.ENS additionne, et NB.SI.ENS compte, les lignes où toutes les conditions sont vraies.",
    "Chaque critère s'écrit entre guillemets."],
3: ["Premier exemple résolu. À quelle position se trouve le contrat C03 ?",
    "On écrit EQUIV, de C03, dans A deux à A six, avec zéro.",
    "C03 est la troisième valeur de la plage. EQUIV renvoie donc trois.",
    "Ensuite, INDEX de D deux à D six, position trois, lit la troisième prime. Le résultat est cinq cents.",
    "Attention, la position trois dans la plage correspond à la ligne quatre de la feuille, car la plage commence en ligne deux."],
4: ["Deuxième exemple, avec Actu-Basics Assurance, une entreprise fictive.",
    "On veut la prime du contrat C04, en une seule formule.",
    "Un. EQUIV, placé à l'intérieur, trouve que C04 est en position quatre.",
    "Deux. INDEX, placé autour, lit la quatrième prime de D deux à D six.",
    "Trois. Le résultat est huit cents, comme avec RECHERCHEX, mais dans toutes les versions."],
5: ["Troisième exemple. On veut le total des primes Auto de la région Nord.",
    "On écrit SOMME.SI.ENS, avec d'abord la plage à additionner, D deux à D six.",
    "Puis la paire B deux à B six, égal à Auto, et la paire C deux à C six, égal à Nord.",
    "Seuls C01 et C05 sont à la fois Auto et Nord. Quatre cents plus deux cents donne six cents.",
    "Le contrat C03 est Auto, mais au Sud. Une seule condition fausse suffit à l'écarter."],
6: ["Quatrième exemple. Combien de contrats Auto ont une prime supérieure à trois cents ?",
    "On écrit NB.SI.ENS, avec la paire B deux à B six, égal à Auto, puis la paire D deux à D six, supérieur à trois cents.",
    "Les contrats Auto sont C01, C03 et C05. Leurs primes supérieures à trois cents sont quatre cents et cinq cents.",
    "Le résultat est donc deux. Et l'opérateur supérieur à s'écrit dans les guillemets."],
7: ["Pour t'en souvenir, pense à un GPS et à un filtre.",
    "EQUIV donne l'adresse, par exemple la troisième place. INDEX va à cette adresse et lit la valeur.",
    "Les fonctions en SI.ENS ne laissent passer que les lignes qui cochent toutes les cases, puis elles additionnent ou elles comptent."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, oublier le zéro final d'EQUIV. Sans lui, la recherche n'est plus exacte.",
    "Deuxième erreur, mettre la plage à additionner à la fin. Avec SOMME.SI.ENS, elle vient en premier.",
    "Troisième erreur, écrire supérieur à trois cents sans guillemets. L'opérateur va dans les guillemets."],
9: ["À toi ! Voici trois questions de type examen, sur le même tableau.",
    "Un. Que renvoie EQUIV, de C05, dans A deux à A six, avec zéro ?",
    "Deux. Que renvoie INDEX de C deux à C six, avec EQUIV de C02 dans A deux à A six, avec zéro ?",
    "Trois. Écris la formule du total des primes de la région Sud, et donne son résultat.",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Le résultat est cinq, car C05 est la cinquième valeur de la plage.",
     "Deux. C02 est en position deux, et la deuxième région de C deux à C six est Sud.",
     "Trois. SOMME.SI.ENS de D deux à D six, avec C deux à C six égal à Sud. Les contrats C02 et C03 donnent trois cents plus cinq cents, soit huit cents.",
     "À retenir. EQUIV à l'intérieur, INDEX autour. Et pour SOMME.SI.ENS, la somme d'abord, puis les paires."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
