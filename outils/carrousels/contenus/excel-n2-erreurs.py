# Carrousel Excel (FR) de rattrapage, Niveau 2, compétence 6 « Les erreurs courantes » (10/01/2027, 19 h ; vidéo du
# Niveau 2 sortie le 26/12). Notions : Niveau 1, compétences 1 à 5 (SI compris). Actu-Basics Assurance, entreprise fictive.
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

def code(c, t):
    return f'<div class="card" style="padding:18px 26px;display:flex;gap:18px;align-items:center"><span class="mono" style="font-size:32px;font-weight:800;color:#E5484D;min-width:190px">{c}</span><span style="font-size:28px">{t}</span></div>'


S[1] = ("dark", f"""
<img class="perso" src="{JOHN}" style="right:-20px;top:-50px;width:230px">
<div class="kicker" style="max-width:640px">Lire une erreur</div>
<h1 style="font-size:72px;max-width:720px">#DIV/0!, #NOM?, #VALEUR!, #REF!&nbsp;: <span class="hl">que veut dire Excel</span>&nbsp;?</h1>
<p class="lead" style="margin-top:34px">Chaque code d'erreur <b class="hl">dit sa cause</b>. Il suffit de savoir le lire.</p>
""")

S[2] = ("light", f"""
<div class="kicker">Définition · compétence 6</div>
<h2 style="font-size:54px">Quatre codes, quatre causes</h2>
<p class="lead" style="margin-top:6px;font-size:29px">Une <b>valeur d'erreur</b> s'affiche quand la formule ne peut pas être calculée.</p>
<div style="display:flex;flex-direction:column;gap:12px;margin-top:16px">
{code("#DIV/0!", "division par zéro, ou par une cellule vide")}
{code("#NOM?", "nom de fonction mal écrit, ou texte sans guillemets")}
{code("#VALEUR!", "un texte utilisé dans un calcul")}
{code("#REF!", "une référence vers une cellule supprimée")}
</div>
""")

S[3] = ("dark", f"""
<div class="kicker">Exemple résolu 1 · #DIV/0!</div>
<h2 style="font-size:54px">Une prime moyenne sans contrat</h2>
<div style="margin-top:22px">{barre("D2", "=B2/C2")}</div>
<div class="card" style="margin-top:14px;font-size:30px;line-height:1.55">C2, le nombre de contrats, est vide → <b style="color:#E5484D">#DIV/0!</b></div>
<div style="margin-top:16px">{barre("D2", '=SI(C2=0;"";B2/C2)')}</div>
<div class="card" style="margin-top:14px;font-size:30px;line-height:1.55">On teste d'abord le dénominateur avec SI : la cellule reste vide au lieu de l'erreur.</div>
""")

S[4] = ("light", f"""
<div class="kicker">Exemple résolu 2 · #NOM?</div>
<h2 style="font-size:56px">Excel ne connaît pas ce nom</h2>
<div style="margin-top:22px">{barre("B7", "=SOMM(B2:B6)")}</div>
<div class="card" style="margin-top:12px;font-size:30px">Une lettre manque : <span class="mono">=SOMME(B2:B6)</span>.</div>
<div style="margin-top:18px">{barre("C2", "=SI(B2&gt;10;Oui;Non)")}</div>
<div class="card" style="margin-top:12px;font-size:30px">Oui et Non sans guillemets : Excel les prend pour des noms. <span class="mono">"Oui"</span>.</div>
""")

S[5] = ("dark", f"""
<div class="kicker">Exemple résolu 3 · #VALEUR!</div>
<h2 style="font-size:56px">Un texte dans un calcul</h2>
<div style="margin-top:18px">{feuille([(1, [("Prime", ""), ("× 2", "")]), (2, [("<span style='float:left'>400 euros</span>", ""), ("#VALEUR!", "err")])], entete=("B", "C"), larg=(220, 220))}</div>
<div style="margin-top:14px">{barre("C2", "=B2*2")}</div>
<div class="card" style="margin-top:14px;font-size:30px;line-height:1.55">« 400 euros » écrit avec le mot est un <b>texte</b>. Saisis 400, et mets le format Monétaire : C2 = <b class="hl">800</b>.</div>
""")

S[6] = ("light", f"""
<div class="kicker">Exemple résolu 4 · #REF!</div>
<h2 style="font-size:56px">La cellule a disparu</h2>
<div style="margin-top:22px">{barre("D2", "=B2+C2")}</div>
<div class="card" style="margin-top:12px;font-size:30px">On supprime la <b>colonne C</b>…</div>
<div style="margin-top:14px">{barre("C2", "=B2+#REF!")}</div>
<div class="card" style="margin-top:12px;font-size:30px;line-height:1.55">La formule vise une cellule qui n'existe plus. Annule avec <b>Ctrl + Z</b>, ou réécris la formule.</div>
""")

S[7] = ("dark", """
<div class="kicker">L'image à retenir</div>
<h2>Les voyants du tableau de bord.</h2>
<div class="card" style="margin-top:36px;font-size:31px;line-height:1.7">Un voyant allumé ne casse pas la voiture : il dit <b class="hl">où regarder</b>.<br>÷0 · nom · texte · référence.</div>
<p class="lead" style="margin-top:28px">On répare la cause. On ne colle pas un sparadrap sur le voyant.</p>
""")

S[8] = ("light", f"""
<div class="kicker">Les 3 erreurs fréquentes</div>
<h2 style="font-size:58px">Repère-les avant qu'elles coûtent cher.</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">
{piege("SIERREUR partout", "SIERREUR pour une erreur prévue", "Sinon, il cache aussi les vraies fautes.")}
{piege("=B2/C2 sans contrôle", '=SI(C2=0;"";B2/C2)', "Une cellule vide vaut 0 au dénominateur.")}
{piege("Saisir 400 euros", "Saisir 400, format €", "Le mot tapé fait un texte : #VALEUR!.")}
</div>
""")

S[9] = ("dark", f"""
<div class="kicker">À toi</div>
<h2 style="font-size:56px">Quelle erreur affiche Excel&nbsp;?</h2>
<div style="display:flex;flex-direction:column;gap:14px;margin-top:28px">
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">1</span><div><span class="mono">=10/0</span></div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">2</span><div><span class="mono">=MOYENE(A1:A5)</span></div></div>
<div class="card" style="padding:20px 28px;font-size:30px;display:flex;align-items:flex-start"><span class="num">3</span><div><span class="mono">="abc"+1</span></div></div>
</div>
<p class="lead" style="margin-top:24px;font-size:31px">Écris tes réponses en commentaire avant de glisser&nbsp;!</p>
""")

S[10] = ("light", f"""
<div class="kicker">Corrigé</div>
<div style="display:flex;flex-direction:column;gap:14px">
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">1</span><div><div style="font-size:34px;font-weight:700">#DIV/0!</div><div class="note" style="margin-top:2px">Division par zéro.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">2</span><div><div style="font-size:34px;font-weight:700">#NOM?</div><div class="note" style="margin-top:2px">Il manque un N : MOYENNE.</div></div></div>
<div style="display:flex;gap:4px"><span class="num" style="margin-top:4px">3</span><div><div style="font-size:34px;font-weight:700">#VALEUR!</div><div class="note" style="margin-top:2px">Un texte dans une addition.</div></div></div>
</div>
<div class="card" style="margin-top:28px;background:#0B1526!important;color:#F5F3EE;text-align:center;padding:28px">
  <div style="font-weight:800;letter-spacing:.16em;font-size:21px;color:#33C481">À RETENIR</div>
  <div style="font-size:33px;line-height:1.35;margin-top:10px;font-weight:700">Chaque code dit sa cause.<br>On teste le dénominateur avec SI.</div>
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
1: ["Quatre messages d'erreur, pour une division par zéro, un nom, une valeur ou une référence. Que veut dire Excel ?",
    "Chaque code d'erreur dit sa cause. Il suffit de savoir le lire."],
2: ["Définition. Une valeur d'erreur est le message qu'Excel affiche quand une formule ne peut pas être calculée.",
    "L'erreur division par zéro signale une division par zéro, ou par une cellule vide.",
    "L'erreur nom signale un nom de fonction mal écrit, ou un texte sans guillemets.",
    "L'erreur valeur signale un texte utilisé dans un calcul. Et l'erreur référence signale une cellule supprimée."],
3: ["Premier exemple résolu, l'erreur division par zéro.",
    "On calcule une prime moyenne, B deux divisé par C deux. Mais C deux, le nombre de contrats, est vide.",
    "Excel affiche l'erreur division par zéro.",
    "On teste d'abord le dénominateur. SI C deux égal zéro, on laisse la cellule vide, sinon on divise."],
4: ["Deuxième exemple résolu, l'erreur nom.",
    "Dans SOMM, il manque une lettre. Excel ne connaît pas ce nom de fonction.",
    "Dans SI, B deux supérieur à dix, oui, sinon non, les mots oui et non n'ont pas de guillemets.",
    "Excel les prend pour des noms, et affiche la même erreur."],
5: ["Troisième exemple résolu, l'erreur valeur.",
    "La cellule B deux contient quatre cents, suivi du mot euros, écrit en lettres. C'est un texte.",
    "La formule B deux fois deux renvoie donc l'erreur valeur.",
    "Saisis quatre cents, puis le format Monétaire. C deux vaut alors huit cents."],
6: ["Quatrième exemple résolu, l'erreur référence.",
    "La formule B deux plus C deux fonctionne. Puis on supprime la colonne C.",
    "La formule vise maintenant une cellule qui n'existe plus. Excel affiche l'erreur référence.",
    "Annule avec Contrôle plus Z, ou réécris la formule."],
7: ["Pour t'en souvenir, pense aux voyants d'un tableau de bord.",
    "Un voyant allumé ne casse pas la voiture. Il dit où regarder.",
    "On répare la cause. On ne colle pas un sparadrap sur le voyant."],
8: ["Voici les trois erreurs fréquentes.",
    "Première erreur, mettre SIERREUR partout. Il cache aussi les vraies fautes. Réserve-le à une erreur prévue.",
    "Deuxième erreur, diviser sans contrôler le dénominateur. Une cellule vide vaut zéro.",
    "Troisième erreur, taper le mot euros avec le nombre. La cellule devient un texte, et le calcul échoue."],
9: ["À toi ! Quelle erreur affiche Excel ?",
    "Un. Pour égal dix divisé par zéro.",
    "Deux. Pour égal MOYENE, avec un seul N, de A un à A cinq.",
    "Trois. Pour égal, entre guillemets abc, plus un.",
    "Prends le temps de répondre, puis écris tes réponses en commentaire."],
10: ["Voici maintenant le corrigé.",
     "Un. L'erreur division par zéro.",
     "Deux. L'erreur nom, car il manque un N à MOYENNE.",
     "Trois. L'erreur valeur, car on additionne un texte.",
     "À retenir. Chaque code dit sa cause, et on teste le dénominateur avec SI."],
11: ["Abonne-toi pour progresser sur Excel, du débutant à l'expert.",
     "Clique sur j'aime, et écris tes réponses en commentaire.", "Actu-Basics Excel. Éveiller par les chiffres."],
}
