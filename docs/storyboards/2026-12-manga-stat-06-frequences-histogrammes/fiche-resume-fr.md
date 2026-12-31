<!-- math -->
# Tableaux de fréquences, histogrammes et forme d'une distribution

Parcours statistique, vidéo 6 · Prérequis : Séances S01 et S05 : variables discrètes et continues, parts et pourcentages. Divisions et sommes de nombres décimaux. Aucune connaissance en programmation : l'exercice de code commence par un mode d'emploi. Actu-Basics Assurance est une entreprise fictive.

## 1. Effectifs et fréquences

Définitions. Soit $n$ unités et une variable dont les valeurs (ou les classes) sont numérotées $i = 1, \dots, k$. L'effectif $n_i$ est le nombre d'unités qui prennent la valeur $i$ (ou tombent dans la classe $i$) ; $n_1 + \dots + n_k = n$. La fréquence est $f_i = \frac{n_i}{n}$ ; les fréquences sont entre 0 et 1 et leur somme vaut 1. En clair : l'effectif dit « combien », la fréquence dit « quelle part ». Pour comparer deux portefeuilles de tailles différentes, on compare les fréquences.

$$f_i = \frac{n_i}{n}, \qquad \sum_{i=1}^{k} f_i = 1$$

Sur 50 contrats, 30 sans sinistre, 12 avec un, 6 avec deux, 2 avec trois : fréquences $0{,}6$ ; $0{,}24$ ; $0{,}12$ ; $0{,}04$, de somme 1.

## 2. Fréquences cumulées

Définition. Les valeurs ou les classes étant rangées dans l'ordre croissant, la fréquence cumulée $F_i$ est la somme des fréquences de la valeur (ou classe) $i$ et de toutes les précédentes : $F_i = f_1 + \dots + f_i$. Elle répond à « quelle part des unités est au plus à cette valeur ? » (ou en dessous de la borne droite de la classe). La dernière vaut 1. La part au-dessus d'un seuil s'obtient par complément : $1 - F_i$. En clair : on additionne au fur et à mesure, comme un compteur.

$$F_i = \sum_{j=1}^{i} f_j, \qquad \text{part au-delà} = 1 - F_i$$

Durées de règlement de l'étape « À la main » : $F = 0{,}3$ ; $0{,}7$ ; $0{,}9$ ; $1$. Part réglée en 20 jours ou plus : $1 - 0{,}7 = 0{,}3$.

## 3. Diagramme en barres ou histogramme

Définitions. Pour une variable discrète qui prend peu de valeurs (un nombre de sinistres), on trace un diagramme en barres : une barre par valeur, séparée des autres, de hauteur égale à l'effectif ou à la fréquence. Pour une variable continue (une durée, un montant), on regroupe les valeurs en classes contiguës $[a ; b[$ : la classe contient $a$ mais pas $b$, de sorte que chaque valeur tombe dans une seule classe. On trace alors un histogramme : un rectangle par classe, collé à ses voisins, car il n'y a pas de trou entre les classes. En clair : barres séparées pour des valeurs isolées, rectangles collés pour un intervalle découpé.

## 4. Classes inégales : la densité

Définition. Dans un histogramme, c'est l'aire du rectangle qui représente la fréquence de la classe. Sa hauteur est donc la densité $d_i = \frac{f_i}{b_i - a_i}$, la fréquence par unité de largeur. Raison : aire $=$ hauteur $\times$ largeur $= \frac{f_i}{b_i - a_i} \times (b_i - a_i) = f_i$, et l'aire totale vaut 1. Si toutes les classes ont la même largeur, les hauteurs sont proportionnelles aux fréquences et l'on peut tracer les fréquences directement. Si les largeurs diffèrent, prendre l'effectif comme hauteur gonfle les classes larges. En clair : une classe deux fois plus large qui contient la même part doit être deux fois moins haute.

$$d_i = \frac{f_i}{b_i - a_i}, \qquad \text{aire} = d_i \times (b_i - a_i) = f_i$$

Classe $[20 ; 40[$ de fréquence $0{,}2$ : hauteur $0{,}2/20 = 0{,}01$. Classe $[40 ; 80[$ de fréquence $0{,}1$ : hauteur $0{,}1/40 = 0{,}0025$, quatre fois plus basse.

## 5. Forme d'une distribution et médiane par interpolation

Vocabulaire. Le mode est la classe la plus dense (le pic). Une distribution est symétrique si ses deux côtés se ressemblent autour du pic ; étalée à droite si elle a une longue queue vers les grandes valeurs (fréquent pour les montants et les durées de sinistres) ; étalée à gauche dans le cas inverse ; bimodale si elle a deux pics, signe possible de deux groupes mélangés. La médiane est la valeur qui laisse 50 % des unités en dessous. Avec des données groupées, on la situe dans la classe où la fréquence cumulée franchit 0,5, puis on l'estime en supposant les valeurs réparties régulièrement dans cette classe (interpolation linéaire). La même méthode donne n'importe quel quantile $q$ (par exemple 0,9). En clair : on avance dans la classe en proportion de ce qui manque pour atteindre $q$.

$$x_q = a_i + \frac{q - F_{i-1}}{f_i} \times (b_i - a_i)$$

Étape « À la main », $q = 0{,}5$ : la cumulée passe de $0{,}3$ à $0{,}7$ dans $[10 ; 20[$, donc $x_{0{,}5} = 10 + \frac{0{,}5 - 0{,}3}{0{,}4} \times 10 = 10 + 5 = 15$ jours.

## Exemple résolu : Exemple 1 · Le nombre de sinistres de 50 contrats

Actu-Basics Assurance, une entreprise fictive, compte les sinistres de 50 contrats : 30 en ont 0, 12 en ont 1, 6 en ont 2 et 2 en ont 3. Construis le tableau de fréquences et de fréquences cumulées, puis donne la part des contrats avec au moins un sinistre.

1. Variable discrète : une ligne par valeur, diagramme en barres séparées.
2. Fréquences : $30/50 = 0{,}6$ ; $12/50 = 0{,}24$ ; $6/50 = 0{,}12$ ; $2/50 = 0{,}04$.
3. Cumulées : $0{,}6$ ; $0{,}84$ ; $0{,}96$ ; $1$.
4. Au moins un sinistre : $1 - F_0 = 1 - 0{,}6 = 0{,}4$.

**Fréquences $0{,}6$ ; $0{,}24$ ; $0{,}12$ ; $0{,}04$ ; 40 % des contrats ont au moins un sinistre.** La distribution est étalée à droite : beaucoup de zéros, quelques contrats avec plusieurs sinistres.

## Erreurs fréquentes

- Compter deux fois une valeur égale à une borne.
- Prendre l'effectif comme hauteur avec des classes inégales.
- Laisser des espaces entre les rectangles.
- Interpoler dans la mauvaise classe.
- Oublier de multiplier par la largeur de la classe.

## Exercices et réponses

1. *Fondamental.* Sur 40 conducteurs, 22 n'ont eu aucun sinistre, 10 en ont eu 1, 6 en ont eu 2 et 2 en ont eu 3. Donne les fréquences, les fréquences cumulées et la part des conducteurs avec au moins un sinistre. **Réponse :** Fréquences : $22/40 = 0{,}55$ ; $10/40 = 0{,}25$ ; $6/40 = 0{,}15$ ; $2/40 = 0{,}05$. Cumulées : $0{,}55$ ; $0{,}8$ ; $0{,}95$ ; $1$. Au moins un sinistre : $1 - 0{,}55 = 0{,}45$.

2. *Fondamental.* Choisis entre diagramme en barres et histogramme : a) nombre d'enfants par assuré ; b) montant des sinistres en euros ; c) âge exact des assurés ; d) nombre de contrats par client. **Réponse :** a) Diagramme en barres : variable discrète à peu de valeurs. b) Histogramme : variable continue. c) Histogramme : variable continue, regroupée en classes d'âge. d) Diagramme en barres : variable discrète.

3. *Intermédiaire.* Douze montants de sinistres, en centaines d'euros : 1 ; 3 ; 4 ; 4,9 ; 5 ; 6 ; 7 ; 9,9 ; 10 ; 12 ; 15 ; 19. Range-les dans les classes $[0 ; 5[$, $[5 ; 10[$ et $[10 ; 20[$, puis calcule fréquences et hauteurs. **Réponse :** $[0 ; 5[$ : 1 ; 3 ; 4 ; 4,9, soit 4. $[5 ; 10[$ : 5 ; 6 ; 7 ; 9,9, soit 4. $[10 ; 20[$ : 10 ; 12 ; 15 ; 19, soit 4. Fréquences : $4/12 = 1/3$ chacune. Hauteurs : $\frac{1/3}{5} \approx 0{,}067$ ; $\approx 0{,}067$ ; $\frac{1/3}{10} \approx 0{,}033$.

4. *Intermédiaire.* 400 assurés : 70 dans $[18 ; 25[$, 200 dans $[25 ; 45[$, 130 dans $[45 ; 75[$. Calcule les fréquences et les hauteurs de l'histogramme. Quelle conclusion fausse tirerait-on avec l'effectif en hauteur ? **Réponse :** Fréquences : $70/400 = 0{,}175$ ; $0{,}5$ ; $0{,}325$. Largeurs : 7 ; 20 ; 30. Hauteurs : $0{,}175/7 = 0{,}025$ ; $0{,}5/20 = 0{,}025$ ; $0{,}325/30 \approx 0{,}0108$. Avec l'effectif, la classe $[25 ; 45[$ paraîtrait près de trois fois plus dense que $[18 ; 25[$ ($200$ contre $70$), alors que leurs densités sont égales.

5. *Avancé.* Les montants de sinistres d'un portefeuille ont pour fréquences cumulées : $0{,}45$ à 1 000 €, $0{,}75$ à 2 000 €, $0{,}95$ à 5 000 € et $1$ à 10 000 € (classes $[0 ; 1\,000[$, $[1\,000 ; 2\,000[$, $[2\,000 ; 5\,000[$, $[5\,000 ; 10\,000[$). a) Retrouve les fréquences. b) Estime la médiane. c) Estime le quantile à 90 %. d) Décris la forme. **Réponse :** a) Fréquences : $0{,}45$ ; $0{,}75 - 0{,}45 = 0{,}30$ ; $0{,}95 - 0{,}75 = 0{,}20$ ; $1 - 0{,}95 = 0{,}05$. b) La cumulée franchit 0,5 dans $[1\,000 ; 2\,000[$ : $x_{0{,}5} = 1\,000 + \frac{0{,}5 - 0{,}45}{0{,}30} \times 1\,000 \approx 1\,166{,}67$ €. c) La cumulée franchit 0,9 dans $[2\,000 ; 5\,000[$ : $x_{0{,}9} = 2\,000 + \frac{0{,}9 - 0{,}75}{0{,}20} \times 3\,000 = 2\,000 + 2\,250 = 4\,250$ €. d) Hauteurs : $0{,}00045$ ; $0{,}0003$ ; $\approx 0{,}0000667$ ; $0{,}00001$ par euro : décroissantes, longue queue jusqu'à 10 000 €, distribution étalée à droite.

## À retenir

- Fréquence $f_i = n_i/n$ ; somme 1. Cumulée $F_i = f_1 + \dots + f_i$ ; part au-delà $= 1 - F_i$.
- Variable discrète : barres séparées ; continue : histogramme à classes $[a ; b[$ collées.
- Hauteur d'un histogramme : densité $f_i/(b_i - a_i)$ ; l'aire est la fréquence.
- Forme : pic, symétrie, étalement du côté de la longue queue, deux pics.
- Quantile groupé : $x_q = a_i + \frac{q - F_{i-1}}{f_i} \times (b_i - a_i)$.
