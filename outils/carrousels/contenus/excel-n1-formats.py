# Carrousel Excel (FR) de rattrapage, Niveau 1, leçon 4 « Types de données et formats » (04/01/2027, 19 h ;
# vidéo du Niveau 1 déjà sortie). Notions utilisées : leçons 1 à 3 (cellules, saisie, nombres alignés à droite).
# Source : labs/contenus/excel/xl-1-04/s01.yaml. Entreprise des exemples : Actu-Basics Assurance, entreprise fictive (DEC-037).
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





def touche(k):
    return ("<span class='mono' style='display:inline-block;border:2px solid #9AA3B5;border-bottom-width:5px;border-radius:10px;"
            f"padding:2px 14px;background:#fff;color:#0B1526;font-weight:800'>{k}</span>")



S = {}

S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">La valeur et son apparence</div>
<h1 style="font-size:72px;max-width:720px">Tu tapes 5 pour une remise… Excel affiche <span class="hl">500 %</span>&nbsp;?</h1>
<div style="margin-top:36px">{feuille([(1, [("Prix", ""), ("Remise", ""), ("À payer", "")]), (2, [("100", ""), ("500%", "err"), ("-400", "err")])], entete=("A", "B", "C"), larg=(200, 200, 220))}</div>
<p class="lead" style="margin-top:28px">Le <b class="hl">format</b> change l'affichage. Il ne change jamais la valeur.</p>
""")

S[2] = ("light", """
<div class="kicker">Définitions · leçon 4</div>
<h2>Valeur et format</h2>
<div class="card" style="margin-top:24px;font-size:30px;line-height:1.5">La <b>valeur</b> est ce que la cellule contient. Le <b>format de nombre</b> décide seulement comment elle s'affiche.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px">
  <div class="card" style="padding:16px 22px;font-size:27px"><b>Nombre</b> : décimales fixées</div>
  <div class="card" style="padding:16px 22px;font-size:27px"><b>Monétaire</b> : avec €</div>
  <div class="card" style="padding:16px 22px;font-size:27px"><b>Pourcentage</b> : × 100 à l'affichage</div>
  <div class="card" style="padding:16px 22px;font-size:27px"><b>Texte</b> : lu tel quel</div>
</div>
<p class="lead" style="margin-top:22px">0,15 et 15 % : <b>la même valeur</b>, deux habits.</p>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · le pourcentage</div>
<h2 style="font-size:58px">0,05 au format Pourcentage</h2>
<div style="display:flex;gap:18px;margin-top:28px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">Valeur</div><div class="mono" style="font-size:46px;font-weight:800">0,05</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">Affichage</div><div class="mono hl" style="font-size:46px;font-weight:800">5%</div></div>
</div>
<div class="card" style="margin-top:20px;font-size:32px;line-height:1.6">Une remise de 5 % vaut 5 ÷ 100 = 0,05.<br>Le format affiche 0,05 × 100 = <b class="hl">5 %</b>.</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · le piège du 5</div>
<h2 style="font-size:56px">5 au format Pourcentage</h2>
<div style="margin-top:18px">{feuille([(1, [("Prix", ""), ("Remise", ""), ("À payer", "")]), (2, [("100", ""), ("500%", "err"), ("-400", "err")])], entete=("A", "B", "C"), larg=(200, 200, 220))}</div>
<div style="margin-top:16px">{barre("C2", "=A2*(1-B2)")}</div>
<div class="card" style="margin-top:14px;font-size:30px;line-height:1.55">La valeur stockée est 5 : 100 × (1 − 5) = <b>−400 €</b>.<br>Saisis <b class="mono">5%</b> ou <b class="mono">0,05</b> : 100 × (1 − 0,05) = <b class="hl">95 €</b>.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · les décimales</div>
<h2 style="font-size:56px">Elle affiche 2,35… et contient 2,3456</h2>
<div style="margin-top:22px">{barre("B2", "2,3456")}</div>
<div class="card" style="margin-top:16px;font-size:31px;line-height:1.6">Format Nombre à 2 décimales : affichage <b>2,35</b>.<br>Mais <span class="mono">=B2*100</span> donne <b class="hl">234,56</b>, pas 235.</div>
<p class="lead" style="margin-top:22px">Arrondir l'affichage n'arrondit <b>pas</b> la valeur.</p>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · le code postal</div>
<h2 style="font-size:56px">01000 devient 1000&nbsp;?</h2>
<div style="display:flex;gap:18px;margin-top:26px">
  <div class="card" style="flex:1;text-align:center"><div class="lab">Format Standard</div><div class="mono" style="font-size:44px;font-weight:800;color:#C0392B">1000</div><div class="note">le 0 de tête disparaît</div></div>
  <div class="card" style="flex:1;text-align:center"><div class="lab">Format Texte</div><div class="mono" style="font-size:44px;font-weight:800">01000</div><div class="note">le code est gardé</div></div>
</div>
<div class="card" style="margin-top:20px;font-size:30px;line-height:1.55">Un code postal ne se calcule pas : c'est du <b>texte</b>. Mets la colonne au format Texte <b>avant</b> la saisie.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Le format est un costume.</h2>
<div style="display:flex;gap:18px;margin-top:40px">
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🧍</div><div style="font-weight:800;font-size:30px">La valeur</div><div class="note">la personne : 0,05</div></div>
  <div class="card" style="flex:1;text-align:center;padding:26px"><div style="font-size:54px">🧥</div><div style="font-weight:800;font-size:30px">Le format</div><div class="note">le costume : 5 %</div></div>
</div>
<p class="lead" style="margin-top:32px">Changer de costume ne change pas la personne. Les calculs voient toujours <b class="hl">la valeur</b>.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("Taux saisi : 5", "Taux saisi : 5% ou 0,05", "5 au format % s'affiche 500 %.")}
{piege("2,35 à l'écran = 2,35", "La valeur reste 2,3456", "Le format arrondit l'affichage, pas la valeur.")}
{piege("Code postal en Standard", "Code postal en Texte", "Sinon le 0 de tête disparaît.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Trois questions, type examen.</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">1</span><div>Quel affichage donne le format Pourcentage pour <b class="mono">0,15</b>&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">2</span><div>Une cellule contient <b class="mono">7,456</b>, au format Nombre à 1 décimale. Que lis-tu&nbsp;?</div></div>
  <div class="card" style="padding:20px 28px;font-size:30px;display:flex"><span class="num">3</span><div>Que donne cette cellule multipliée par 10&nbsp;?</div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">15 %</div><div class="note" style="margin-top:2px">0,15 × 100 = 15, suivi de %.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">7,5</div><div class="note" style="margin-top:2px">L'affichage est arrondi à une décimale.</div></div></div>
  <div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">74,56</div><div class="note" style="margin-top:2px">Le calcul utilise la valeur 7,456, pas 7,5.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Le format change l'affichage, jamais la valeur.<br>Un taux s'écrit 5 % ou 0,05.</div>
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
1: ["Tu tapes cinq pour une remise, et Excel affiche cinq cents pour cent ?",
    "Le prix à payer devient alors moins quatre cents euros.",
    "Le format change l'affichage. Il ne change jamais la valeur."],
2: ["Définitions. La valeur est ce que la cellule contient.",
    "Le format de nombre décide seulement comment cette valeur s'affiche.",
    "Le format Nombre fixe les décimales, le format Monétaire ajoute le symbole euro, le format Pourcentage multiplie par cent à l'affichage, et le format Texte lit le contenu tel quel.",
    "Zéro virgule quinze et quinze pour cent, c'est la même valeur, avec deux habits différents."],
3: ["Premier exemple résolu, le pourcentage.",
    "Une remise de cinq pour cent vaut cinq divisé par cent, soit zéro virgule zéro cinq.",
    "Au format Pourcentage, Excel affiche zéro virgule zéro cinq fois cent, soit cinq pour cent."],
4: ["Deuxième exemple résolu, le piège du cinq.",
    "Si tu saisis cinq, puis le format Pourcentage, Excel affiche cinq cents pour cent. La valeur stockée est cinq, cent fois trop grande.",
    "Le calcul cent fois, entre parenthèses, un moins cinq, donne moins quatre cents euros.",
    "Saisis plutôt cinq pour cent, ou zéro virgule zéro cinq. Cent fois un moins zéro virgule zéro cinq donne quatre-vingt-quinze euros."],
5: ["Troisième exemple résolu, les décimales.",
    "La cellule contient deux virgule trois quatre cinq six, au format Nombre à deux décimales. Elle affiche deux virgule trente-cinq.",
    "Mais cette cellule multipliée par cent donne deux cent trente-quatre virgule cinquante-six, et non deux cent trente-cinq.",
    "Arrondir l'affichage n'arrondit pas la valeur."],
6: ["Quatrième exemple résolu, le code postal.",
    "Au format Standard, le code zéro un zéro zéro zéro devient mille. Le zéro de tête disparaît.",
    "Un code postal ne se calcule pas, c'est du texte.",
    "Mets la colonne au format Texte avant la saisie, et le code est gardé."],
7: ["Pour t'en souvenir, pense à un costume.",
    "La valeur est la personne, et le format est son costume.",
    "Changer de costume ne change pas la personne. Les calculs voient toujours la valeur."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, saisir cinq pour un taux de cinq pour cent. Au format Pourcentage, il s'affiche cinq cents pour cent.",
    "Deuxième erreur, croire que l'affichage arrondi est la valeur. La valeur garde toutes ses décimales.",
    "Troisième erreur, laisser un code postal au format Standard. Le zéro de tête disparaît."],
9: ["À toi ! Voici trois questions de type examen.",
    "Un. Quel affichage donne le format Pourcentage pour zéro virgule quinze ?",
    "Deux. Une cellule contient sept virgule quatre cinq six, au format Nombre à une décimale. Que lis-tu ?",
    "Trois. Que donne cette cellule multipliée par dix ?",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. Zéro virgule quinze fois cent donne quinze, suivi du signe pour cent.",
     "Deux. L'affichage est arrondi à une décimale. Tu lis sept virgule cinq.",
     "Trois. Le calcul utilise la valeur, sept virgule quatre cinq six. Fois dix, cela donne soixante-quatorze virgule cinquante-six.",
     "À retenir. Le format change l'affichage, jamais la valeur."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
