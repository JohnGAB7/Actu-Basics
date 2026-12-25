# Nuage de points et coefficient de corrélation

Parcours statistique, vidéo 13 · Compétences S3.04 et S3.05 · Prérequis : vidéos 1 à 12

## 1. Nuage de points

**Définition.** On mesure deux variables quantitatives x et y sur n individus. Le nuage est l'ensemble des n points (xᵢ ; yᵢ). Le **point moyen** est G(x̄ ; ȳ).

**Décrire un nuage, quatre questions :** le sens (croissant, décroissant, aucun), la forme (droite, courbe, groupes), la force (points serrés ou dispersés), les points isolés.

## 2. Covariance

cov(x, y) = (1/n) Σ (xᵢ − x̄) × (yᵢ − ȳ) = (1/n) Σ xᵢ × yᵢ − x̄ × ȳ

**D'où vient la formule rapide ?** (xᵢ − x̄) × (yᵢ − ȳ) = xᵢ × yᵢ − xᵢ × ȳ − x̄ × yᵢ + x̄ × ȳ. En moyenne, les trois derniers termes donnent − x̄ × ȳ − x̄ × ȳ + x̄ × ȳ = − x̄ × ȳ.

- Positive : x et y varient plutôt dans le même sens. Négative : en sens contraire.
- cov(x, x) est la variance de x. cov(a × x + b, y) = a × cov(x, y) : sa **taille dépend des unités**.

| Heures x | Note y | x − 6 | y − 12 | Produit |
|---|---|---|---|---|
| 2 | 7 | −4 | −5 | 20 |
| 4 | 13 | −2 | 1 | −2 |
| 6 | 11 | 0 | −1 | 0 |
| 8 | 14 | 2 | 2 | 4 |
| 10 | 15 | 4 | 3 | 12 |

Somme : 34. Covariance : 34 ÷ 5 = 6,8.

## 3. Coefficient de corrélation linéaire

r = cov(x, y) ÷ (σₓ × σᵧ), avec −1 ≤ r ≤ 1. Exemple : r = 6,8 ÷ (√8 × √8) = 0,85.

- Le **signe** donne le sens, la **distance à zéro** donne la force de la liaison linéaire. r = 1 ou −1 : points alignés.
- **Pourquoi −1 ≤ r ≤ 1 ?** Les scores z, u = (x − x̄) ÷ σₓ et v = (y − ȳ) ÷ σᵧ, ont pour moyenne 0 et pour variance 1 (vidéo 9). La moyenne des u² vaut 1, celle des v² vaut 1, et celle des u × v vaut r.
  - (u − v)² = u² − 2u × v + v² : sa moyenne, 1 − 2r + 1, est positive ou nulle, donc r ≤ 1.
  - (u + v)² = u² + 2u × v + v² : sa moyenne, 1 + 2r + 1, est positive ou nulle, donc r ≥ −1.
- r n'a pas d'unité : il ne change pas si y devient a × y + b avec a > 0, et change de signe si a < 0.

## Erreurs fréquentes

- Relier les points d'un nuage.
- Juger la force du lien à la taille de la covariance.
- Lire r = 0,85 comme « 85 % », ou croire qu'un r négatif est un lien faible.
- Croire que r = 0 veut dire « aucun lien » : une courbe peut donner r = 0.
- Calculer r sans regarder le nuage : un seul point isolé peut le faire passer de 0 à 0,86.
- Un lien fort ne prouve pas une cause (vidéo 14).

## Exercices et réponses

1. Surfaces 20, 30, 40, 50, 60 et loyers 50, 60, 90, 80, 120 : point moyen ? **G(40 ; 80), nuage croissant.**
2. Neuf élèves de point moyen (5 ; 11), un dixième en (15 ; 1) : nouveau point moyen ? **(6 ; 10).**
3. Covariance des surfaces et des loyers ? **1 600 ÷ 5 = 320.** Coefficient r ? **320 ÷ √(200 × 600) ≈ 0,92.**
4. n = 10, Σx = 50, Σy = 80, Σ x × y = 460 : covariance ? et si x est triplé ? **6 ; 18.**
5. De plus Σx² = 290 et Σy² = 890 : r ? **6 ÷ (2 × 5) = 0,6.**
6. Altitude et température, r = −0,85 : que conclure ? **Liaison linéaire forte et décroissante.**
7. Type examen. Milliers de km 5, 10, 15, 20, 25 ; coûts 40, 70, 50, 60, 80 : r ? et si les coûts montent de 10 % ? **70 ÷ √(50 × 200) = 0,7 ; r ne change pas.**
