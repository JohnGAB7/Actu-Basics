# Fiche enrichie Actu-Basics FR, 29/12/2026 : Parcours actuariel 6 « Prêts, amortissement et taux de rendement ».
# Carrousel de 4 images 1080 × 1350 et PDF de révision A4. Chiffres recalculés (voir verif dans le fil).
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fiches import page, AB_CSS, typo, ICI

VIDEO = "https://youtu.be/ejNhcP2F2fE"
SEANCE = "https://johngab7.github.io/Actu-Basics/labs/actuariat/a1/s04/"

C_CSS = AB_CSS + """
h1{font-size:50px;width:auto}
.num{position:absolute;right:64px;top:56px;font-weight:800;font-size:24px;color:#9fb0c8;letter-spacing:.08em}
.carte{padding:18px 28px;margin-top:16px}
.carte h2{font-size:27px}
.f{font-size:34px;margin-top:10px}
.ex{font-size:27px;line-height:1.42}
.def{font-size:27px;line-height:1.42;color:#d9dfe8;margin-top:8px}
.def b{color:#fff}
table{border-collapse:collapse;width:100%;margin-top:12px;font-size:26px;font-variant-numeric:tabular-nums}
th{color:#F2B134;text-align:right;font-weight:700;padding:8px 10px;border-bottom:2px solid rgba(242,177,52,.6);font-size:22px}
td{text-align:right;padding:8px 10px;border-bottom:1px solid rgba(255,255,255,.10)}
th:first-child,td:first-child{text-align:center}
tr.tot td{font-weight:800;color:#F2B134;border-bottom:none}
.suite{position:absolute;right:64px;bottom:170px;font-size:24px;color:#9fb0c8}
"""

def slide(n, total, corps, pied=True):
    p = (f'<div class="pied"><img src="img/logo-dark.png"><div class="cta">🔔 Abonne-toi : une nouvelle leçon chaque jour'
         f'<span>Fiche résumé complète : lien en bio · Actu-Basics</span></div></div>') if pied else ""
    s = "" if n == total else '<div class="suite">Fais défiler →</div>'
    return page(C_CSS, typo(f'<div class="kick"><span>PARCOURS ACTUARIEL · 6</span><span class="date">FICHE RÉSUMÉ · 29/12</span></div>'
                            f'<div class="num">{n}/{total}</div>{corps}{s}{p}'))

S1 = r"""<h1>Prêts : <em>l'échéance constante</em></h1>
<div class="carte"><h2><span class="n">1</span>Notations</h2>
<div class="def"><b>L</b> : montant prêté à la date 0 · <b>n</b> : nombre d'échéances · <b>i</b> : taux effectif par période · <b>P</b> : échéance constante, payée en fin de période · <b>v = 1/(1 + i)</b> : facteur d'actualisation.</div></div>
<div class="carte"><h2><span class="n">2</span>D'où vient la formule</h2>
<div class="def">Équation de valeur à la date 0 : ce que la banque prête égale la valeur actuelle de ce qu'elle reçoit.</div>
<div class="f">\(L = P \times (v + v^2 + \dots + v^n) = P \times a_{\overline{n}|}\)</div>
<div class="def">Somme géométrique, avec \(\tfrac{1-v}{v} = i\) :</div><div class="f">\(v + \dots + v^n = v \times \dfrac{1-v^n}{1-v} = \dfrac{1-v^n}{i}\)</div>
<div class="f">\(a_{\overline{n}|}=\dfrac{1-(1+i)^{-n}}{i}\qquad P=\dfrac{L}{a_{\overline{n}|}}\)</div></div>
<div class="carte"><h2><span class="n">3</span>Exemple : 10 000 € à 6 %, 5 ans</h2>
<div class="ex">1,06<sup>5</sup> = 1,338226 ; 1,06<sup>−5</sup> = 0,747258<br>a = (1 − 0,747258) / 0,06 = 4,212364<br>P = 10 000 / 4,212364 = <span class="r">2 373,96 €</span>, et non 10 000 / 5 = 2 000 € : il y a les intérêts.</div></div>"""

S2 = r"""<h1>Le tableau <em>d'amortissement</em></h1>
<div class="carte"><h2><span class="n">1</span>Chaque échéance se partage</h2>
<div class="f">\(I_k = i \times B_{k-1}\qquad R_k = P - I_k\qquad B_k = B_{k-1} - R_k\)</div>
<div class="def">Intérêts sur le solde du début de période, le reste rembourse le capital.</div></div>
<div class="carte"><h2><span class="n">2</span>10 000 € à 6 %, P = 2 373,96 €</h2>
<table><tr><th>k</th><th>Intérêts</th><th>Capital</th><th>Solde</th></tr>
<tr><td>0</td><td></td><td></td><td>10 000,00</td></tr>
<tr><td>1</td><td>600,00</td><td>1 773,96</td><td>8 226,04</td></tr>
<tr><td>2</td><td>493,56</td><td>1 880,40</td><td>6 345,63</td></tr>
<tr><td>3</td><td>380,74</td><td>1 993,23</td><td>4 352,41</td></tr>
<tr><td>4</td><td>261,14</td><td>2 112,82</td><td>2 239,59</td></tr>
<tr><td>5</td><td>134,38</td><td>2 239,59</td><td>0,00</td></tr>
<tr class="tot"><td>Σ</td><td>1 869,82</td><td>10 000,00</td><td></td></tr></table>
<div class="ex" style="margin-top:12px">Ligne 1 : 0,06 × 10 000 = 600,00 ; 2 373,96 − 600,00 = 1 773,96. Les intérêts fondent, le capital remboursé grandit.</div></div>
<div class="piege"><b>Piège :</b> à l'échéance 3, les intérêts valent 0,06 × 6 345,63 = 380,74 €, pas 0,06 × 10 000 = 600 €.</div>"""

S3 = r"""<h1>Le solde restant dû, <em>deux méthodes</em></h1>
<div class="carte"><h2><span class="n">1</span>Prospective : regarder l'avenir</h2>
<div class="f">\(B_k = P \times a_{\overline{n-k}|}\)</div>
<div class="ex">Après 2 échéances, il en reste 3 : a<sub>3</sub> = 2,673012<br>B<sub>2</sub> = 2 373,964 × 2,673012 = <span class="r">6 345,63 €</span></div></div>
<div class="carte"><h2><span class="n">2</span>Rétrospective : regarder le passé</h2>
<div class="f">\(B_k = L \times (1+i)^k - P \times s_{\overline{k}|}\)</div>
<div class="def">\(s_{\overline{k}|} = 1 + (1+i) + \dots + (1+i)^{k-1}\) : valeur acquise des échéances payées.</div>
<div class="ex">10 000 × 1,1236 = 11 236 ; s<sub>2</sub> = 1 + 1,06 = 2,06<br>B<sub>2</sub> = 11 236 − 2 373,964 × 2,06 = <span class="r">6 345,63 €</span></div></div>
<div class="carte"><h2><span class="n">3</span>Autre plan : amortissement constant</h2>
<div class="f">\(A = \dfrac{L}{n}\qquad P_k = A + i \times B_{k-1}\)</div>
<div class="ex">A = 2 000 € : P<sub>1</sub> = 2 000 + 0,06 × 10 000 = 2 600 €, puis 2 480, 2 360, 2 240, P<sub>5</sub> = 2 120 €. Intérêts : <span class="r">1 800 €</span>, contre 1 869,82 € à échéances constantes.</div></div>"""

S4 = r"""<h1>Valeur actuelle nette et <em>taux de rendement interne</em></h1>
<div class="carte"><h2><span class="n">1</span>Définitions</h2>
<div class="f">\(\mathrm{VAN}(j)=\sum_{t=0}^{m} C_t \times (1+j)^{-t}\)</div>
<div class="def">Flux C<sub>t</sub> à la date t (négatifs pour les dépenses), actualisés au taux exigé j. Le <b>TRI</b> est un taux qui annule la VAN. VAN > 0 au taux exigé : le projet crée de la valeur.</div></div>
<div class="carte"><h2><span class="n">2</span>Exemple : −1 000 €, +600 €, +600 €</h2>
<div class="ex">VAN(10 %) = −1 000 + 600 / 1,1 + 600 / 1,21 = −1 000 + 545,45 + 495,87 = <span class="r">41,32 €</span></div>
<div class="def">TRI : on pose x = 1/(1 + j), alors 600x² + 600x − 1 000 = 0.</div>
<div class="ex">x = (−600 + √2 760 000) / 1 200 = (−600 + 1 661,3248) / 1 200 = 0,884437<br>j = 1 / 0,884437 − 1 = <span class="r">13,07 %</span> (13,0662 %)</div></div>
<div class="carte"><h2><span class="n">3</span>À toi : type examen</h2>
<div class="ex">25 000 € à 3,5 %, 12 échéances annuelles constantes. (a) Échéance ? (b) Solde après 10 ? (c) Intérêts de la 11<sup>e</sup> ?<br>Ta réponse en commentaire, corrigé dans le PDF.</div></div>"""

# ------------------------------------------------------------------ PDF A4
PDF_CSS = r"""
@page{size:A4;margin:16mm 15mm 16mm 15mm}
html,body{width:auto;height:auto;overflow:visible}
body{font-family:'Inter',sans-serif;color:#0B1526;font-size:10.6pt;line-height:1.5;background:#fff}
.tete{display:flex;align-items:center;gap:14px;border-bottom:3px solid #F2B134;padding-bottom:10px}
.tete img{width:62px;height:62px}
.tete .k{font-weight:700;font-size:8.5pt;letter-spacing:.12em;color:#8A5A00}
.tete h1{font-size:19pt;line-height:1.15;margin-top:2px}
.meta{font-size:9pt;color:#4A5A70;margin-top:8px}
.meta a{color:#3E7CB1}
h2{font-size:13pt;color:#0B1526;margin:16px 0 6px;border-left:5px solid #F2B134;padding-left:9px;break-after:avoid}
h3{font-size:10.8pt;margin:10px 0 4px;color:#8A5A00;break-after:avoid}
p{margin:4px 0}
.form{background:#FBF6E8;border:1px solid #EAD9A8;border-radius:6px;padding:8px 12px;margin:6px 0;text-align:center;font-size:11.5pt;break-inside:avoid}
.calc{background:#F3F5F8;border-radius:6px;padding:7px 12px;margin:6px 0;font-variant-numeric:tabular-nums;break-inside:avoid}
.calc b{color:#8A5A00}
.piege{background:#FDECEC;border-left:5px solid #C42B1C;padding:7px 12px;border-radius:0 6px 6px 0;margin:6px 0;break-inside:avoid}
table{border-collapse:collapse;margin:6px auto;font-variant-numeric:tabular-nums;font-size:10pt;break-inside:avoid}
th,td{border:1px solid #CBD3DE;padding:4px 10px;text-align:right}
th{background:#0B1526;color:#fff}
td:first-child,th:first-child{text-align:center}
tr.tot td{font-weight:700;background:#FBF6E8}
ol li,ul li{margin:3px 0 3px 18px}
.ex{break-inside:avoid;margin:8px 0}
.retenir{background:#0B1526;color:#F5F3EE;border-radius:8px;padding:10px 14px;margin-top:12px;break-inside:avoid}
.retenir b{color:#F2B134}
.pied{margin-top:14px;font-size:9pt;color:#4A5A70;border-top:1px solid #CBD3DE;padding-top:8px}
.katex{font-size:1.08em}
"""

PDF = r"""
<div class="tete"><img src="img/logo-light.png"><div><div class="k">PARCOURS ACTUARIEL · 6 · FICHE DE RÉVISION</div>
<h1>Prêts, amortissement et taux de rendement</h1></div></div>
<p class="meta">Vidéo : <a href="VIDEO">VIDEO</a> · Séance complète sur le site : <a href="SEANCE">Parcours actuariel, séance A1 s04</a><br>
Prérequis : intérêt composé, actualisation et annuités (vidéos 2 à 5 du parcours). Taux effectif par période ; échéances en fin de période. Exemples fictifs.</p>

<h2>1. Équation de valeur et échéance constante</h2>
<p><b>Définition.</b> Un prêt de montant L, reçu à la date 0, est remboursé par n échéances égales P, en fin de période, au taux effectif i. L'<b>équation de valeur</b> dit qu'à la date 0, la valeur actuelle des échéances égale le montant prêté.</p>
<p><b>D'où vient la formule.</b> Avec v = 1/(1 + i), l'échéance payée à la date k vaut aujourd'hui P × v<sup>k</sup>. On additionne :</p>
<div class="form">\(L = P \times v + P \times v^2 + \dots + P \times v^n = P \times a_{\overline{n}|}\)</div>
<p>C'est une somme géométrique de raison v (vidéo 3 du parcours) : \(v + \dots + v^n = v \times \dfrac{1-v^n}{1-v}\). Or \(\dfrac{1-v}{v} = (1+i) - 1 = i\), donc :</p>
<div class="form">\(a_{\overline{n}|}=\dfrac{1-(1+i)^{-n}}{i}\qquad\qquad P=\dfrac{L}{a_{\overline{n}|}}=\dfrac{L \times i}{1-(1+i)^{-n}}\)</div>
<p><b>Dit simplement :</b> au taux convenu, la banque ne fait ni cadeau ni bénéfice caché. À taux nul seulement, P = L / n.</p>
<div class="ex"><h3>Exemple 1.1 : le prêt de Marvette, 10 000 € à 6 % en 5 échéances annuelles</h3>
<div class="calc">1,06<sup>5</sup> = 1,338226 ; 1,06<sup>−5</sup> = 1 / 1,338226 = 0,747258<br>
\(a_{\overline{5}|}\) = (1 − 0,747258) / 0,06 = 0,252742 / 0,06 = 4,212364<br>
P = 10 000 / 4,212364 = <b>2 373,96 €</b> par an (et non 10 000 / 5 = 2 000 €).</div></div>

<h2>2. Tableau d'amortissement</h2>
<p><b>Définition.</b> À l'échéance k, les <b>intérêts</b> portent sur le solde du début de période ; le reste de l'échéance rembourse le capital :</p>
<div class="form">\(I_k = i \times B_{k-1}\qquad R_k = P - I_k\qquad B_k = B_{k-1} - R_k\qquad B_0 = L\)</div>
<div class="ex"><h3>Exemple 2.1 : le tableau complet du prêt de Marvette (P = 2 373,964 €)</h3>
<table><tr><th>k</th><th>Solde début</th><th>Intérêts 6 %</th><th>Capital remboursé</th><th>Solde fin</th></tr>
<tr><td>1</td><td>10 000,00</td><td>600,00</td><td>1 773,96</td><td>8 226,04</td></tr>
<tr><td>2</td><td>8 226,04</td><td>493,56</td><td>1 880,40</td><td>6 345,63</td></tr>
<tr><td>3</td><td>6 345,63</td><td>380,74</td><td>1 993,23</td><td>4 352,41</td></tr>
<tr><td>4</td><td>4 352,41</td><td>261,14</td><td>2 112,82</td><td>2 239,59</td></tr>
<tr><td>5</td><td>2 239,59</td><td>134,38</td><td>2 239,59</td><td>0,00</td></tr>
<tr class="tot"><td>Total</td><td></td><td>1 869,82</td><td>10 000,00</td><td></td></tr></table>
<div class="calc">Ligne 1 : I<sub>1</sub> = 0,06 × 10 000 = 600,00 ; R<sub>1</sub> = 2 373,96 − 600,00 = 1 773,96 ; B<sub>1</sub> = 10 000 − 1 773,96 = 8 226,04.<br>
Ligne 2 : I<sub>2</sub> = 0,06 × 8 226,04 = 493,56 ; R<sub>2</sub> = 2 373,96 − 493,56 = 1 880,40 ; B<sub>2</sub> = 6 345,63.<br>
Contrôles : la somme du capital remboursé redonne 10 000 € ; total des intérêts = 5 × 2 373,964 − 10 000 = <b>1 869,82 €</b>.<br>
Le capital remboursé est multiplié par 1,06 d'une ligne à l'autre : 1 773,96 × 1,06 = 1 880,40.</div></div>

<h2>3. Solde restant dû, sans refaire le tableau</h2>
<p><b>Méthode prospective</b> (l'avenir) : le solde est la valeur actuelle des échéances qui restent. <b>Méthode rétrospective</b> (le passé) : le prêt capitalisé jusqu'à la date k, moins la valeur acquise des échéances déjà payées.</p>
<div class="form">\(B_k = P \times a_{\overline{n-k}|}\qquad\qquad B_k = L \times (1+i)^k - P \times s_{\overline{k}|},\quad s_{\overline{k}|}=\dfrac{(1+i)^k-1}{i}\)</div>
<p>Les deux méthodes donnent le même solde : c'est l'équation de valeur écrite à la date k au lieu de la date 0.</p>
<div class="ex"><h3>Exemple 3.1 : solde après 2 échéances</h3>
<div class="calc">Prospective : \(a_{\overline{3}|}\) = (1 − 1,06<sup>−3</sup>) / 0,06 = (1 − 0,839619) / 0,06 = 2,673012 ; B<sub>2</sub> = 2 373,964 × 2,673012 = <b>6 345,63 €</b>.<br>
Rétrospective : 10 000 × 1,06<sup>2</sup> = 11 236 ; \(s_{\overline{2}|}\) = 1 + 1,06 = 2,06 ; B<sub>2</sub> = 11 236 − 2 373,964 × 2,06 = 11 236 − 4 890,37 = <b>6 345,63 €</b>.</div></div>

<h2>4. Amortissement constant</h2>
<p><b>Définition.</b> Le capital remboursé est le même à chaque échéance : A = L / n. Le solde baisse en ligne droite et l'échéance diminue :</p>
<div class="form">\(A=\dfrac{L}{n}\qquad B_k = L - k \times A\qquad P_k = A + i \times B_{k-1}\)</div>
<div class="ex"><h3>Exemple 4.1 : le même prêt, A = 10 000 / 5 = 2 000 €</h3>
<table><tr><th>k</th><th>Solde début</th><th>Intérêts</th><th>Échéance</th></tr>
<tr><td>1</td><td>10 000</td><td>600</td><td>2 600</td></tr><tr><td>2</td><td>8 000</td><td>480</td><td>2 480</td></tr>
<tr><td>3</td><td>6 000</td><td>360</td><td>2 360</td></tr><tr><td>4</td><td>4 000</td><td>240</td><td>2 240</td></tr>
<tr><td>5</td><td>2 000</td><td>120</td><td>2 120</td></tr><tr class="tot"><td>Total</td><td></td><td>1 800</td><td>11 800</td></tr></table>
<p>1 800 € d'intérêts contre 1 869,82 € à échéances constantes : la dette baisse plus vite au début, mais les premières échéances sont plus lourdes.</p></div>

<h2>5. Valeur actuelle nette et taux de rendement interne</h2>
<p><b>Définition.</b> Un projet a des flux C<sub>t</sub> aux dates t = 0, …, m (négatifs pour les dépenses). Sa <b>valeur actuelle nette</b> (VAN) au taux j les actualise tous ; son <b>taux de rendement interne</b> (TRI) est un taux j qui annule la VAN.</p>
<div class="form">\(\mathrm{VAN}(j)=\sum_{t=0}^{m} C_t \times (1+j)^{-t}\qquad\qquad \mathrm{TRI} : \mathrm{VAN}(j)=0\)</div>
<p>VAN positive au taux exigé : le projet crée de la valeur. Si les flux changent de signe plusieurs fois, il peut y avoir plusieurs TRI, ou aucun.</p>
<div class="ex"><h3>Exemple 5.1 : Actu-Basics Assurance (entreprise fictive) investit 1 000 € et reçoit 600 € dans 1 an et dans 2 ans</h3>
<div class="calc">VAN(10 %) = −1 000 + 600 / 1,1 + 600 / 1,21 = −1 000 + 545,45 + 495,87 = <b>41,32 €</b> &gt; 0.<br>
TRI : on pose x = 1/(1 + j). VAN = 0 donne −1 000 + 600x + 600x<sup>2</sup> = 0, soit 600x<sup>2</sup> + 600x − 1 000 = 0.<br>
Discriminant : 600<sup>2</sup> + 4 × 600 × 1 000 = 2 760 000 ; √2 760 000 = 1 661,3248.<br>
x = (−600 + 1 661,3248) / 1 200 = 0,884437 (l'autre racine est négative) ; j = 1 / 0,884437 − 1 = <b>13,07 %</b> (13,0662 %).</div></div>

<h2>6. Hypothèses et pièges fréquents</h2>
<ul><li>Le taux doit être le taux effectif <b>de la même période</b> que les échéances : un taux nominal mensuel se convertit d'abord (vidéo 4 du parcours).</li>
<li>Arrondis : la dernière échéance est parfois ajustée de quelques centimes. Frais, assurance et taux variable ne sont pas inclus.</li></ul>
<div class="piege"><b>Piège 1.</b> Diviser le prêt par le nombre d'échéances : 10 000 / 5 = 2 000 € oublie les intérêts.</div>
<div class="piege"><b>Piège 2.</b> Calculer les intérêts sur le prêt de départ à chaque échéance : I<sub>3</sub> = 0,06 × 6 345,63 = 380,74 €, pas 600 €.</div>
<div class="piege"><b>Piège 3.</b> Confondre \(a_{\overline{n-k}|}\) (échéances qui restent) et \(a_{\overline{k}|}\) (échéances payées) dans la méthode prospective.</div>

<h2>7. Exercices gradués et corrigés</h2>
<div class="ex"><h3>Exercice 1 (application). Prêt de 6 000 € à 4 %, 3 échéances annuelles constantes. Échéance ?</h3>
<div class="calc">\(a_{\overline{3}|}\) = (1 − 1,04<sup>−3</sup>) / 0,04 = 2,775091 ; P = 6 000 / 2,775091 = <b>2 162,09 €</b>.</div></div>
<div class="ex"><h3>Exercice 2 (intermédiaire). Projet : −2 000 € aujourd'hui, +1 200 € dans 1 an et dans 2 ans. VAN à 8 % ? TRI ?</h3>
<div class="calc">VAN(8 %) = −2 000 + 1 200 / 1,08 + 1 200 / 1,1664 = −2 000 + 1 111,11 + 1 028,81 = <b>139,92 €</b>.<br>
Les flux sont ceux de l'exemple 5.1 multipliés par 2 : 2 × (−1 000 ; 600 ; 600). La VAN est multipliée par 2, elle s'annule au même taux : TRI = <b>13,07 %</b>.</div></div>
<div class="ex"><h3>Exercice 3 (type examen). 25 000 € à 3,5 %, 12 échéances annuelles constantes. (a) Échéance ? (b) Solde après 10 échéances ? (c) Intérêts de la 11<sup>e</sup> échéance ?</h3>
<div class="calc">(a) \(a_{\overline{12}|}\) = (1 − 1,035<sup>−12</sup>) / 0,035 = 9,663334 ; P = 25 000 / 9,663334 = <b>2 587,10 €</b>.<br>
(b) Prospective, il reste 2 échéances : \(a_{\overline{2}|}\) = (1 − 1,035<sup>−2</sup>) / 0,035 = 1,899694 ; B<sub>10</sub> = 2 587,10 × 1,899694 = <b>4 914,70 €</b>.<br>
(c) I<sub>11</sub> = 0,035 × B<sub>10</sub> = 0,035 × 4 914,70 = <b>172,01 €</b>.</div></div>

<div class="retenir"><b>À retenir.</b> L = P × a<sub>n</sub>, donc P = L / a<sub>n</sub>. Les intérêts se paient toujours sur ce qui reste dû : ils fondent au fil du prêt, pendant que le capital remboursé grandit. Solde : prospectif = rétrospectif. Projet : VAN au taux exigé ; TRI quand la VAN vaut zéro.</div>
<p class="pied">Actu-Basics · Éveiller par les chiffres. · Une nouvelle leçon chaque jour : abonne-toi sur YouTube, Facebook, Instagram et TikTok. · Prochaine séance : obligations et courbe des taux.</p>
""".replace("VIDEO", VIDEO).replace("SEANCE", SEANCE)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    jobs = []
    for k, s in enumerate([S1, S2, S3, S4], 1):
        h = slide(k, 4, s)
        p = os.path.join(ICI, f"ab-fr-{k}.html"); open(p, "w").write(h)
        jobs.append({"html": p, "jpg": os.path.join(out, f"actu-basics-fr-{k}.jpg")})
        p2 = os.path.join(ICI, f"ab-fr-{k}-tiktok.html"); open(p2, "w").write(h.replace("<body>", "<body class='sans-logo'>"))
        jobs.append({"html": p2, "jpg": os.path.join(out, f"actu-basics-fr-{k}-tiktok.jpg")})
    json.dump(jobs, open(os.path.join(ICI, "jobs-riche.json"), "w"))
    pdfh = page(PDF_CSS, typo(PDF))
    open(os.path.join(ICI, "ab-fr-pdf.html"), "w").write(pdfh)
