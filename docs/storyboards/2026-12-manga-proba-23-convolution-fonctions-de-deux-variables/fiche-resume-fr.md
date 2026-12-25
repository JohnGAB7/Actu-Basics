# Fiche-résumé · Parcours probabilités, vidéo 23

**Somme de deux variables continues : la convolution**

Prérequis : vidéos 9 (densité, primitives), 14 (fonction de répartition, F' = f, dérivée d'une fonction composée), 16 (densité jointe, intégrale double, indépendance) et 22 (loi gamma). Actu-Basics Assurance est une entreprise fictive.

## 1. La convolution

**Théorème.** Si X et Y sont indépendantes, de densités f_X et f_Y, alors S = X + Y a pour densité :

f_S(s) = ∫ f_X(x) × f_Y(s − x) dx.

Intuition : pour que la somme vaille s, X vaut x et Y vaut exactement s − x ; on multiplie (indépendance) et on additionne sur tous les partages.

**Démonstration.** Densité jointe = f_X(x) × f_Y(y) (vidéo 16). F_S(s) = P(X + Y ≤ s) = ∫ f_X(x) × F_Y(s − x) dx. On dérive en s : la dérivée de F_Y(s − x) est f_Y(s − x) × 1 (vidéo 14, fonction composée). Donc f_S = F_S' = ∫ f_X(x) × f_Y(s − x) dx.

**Bornes.** Le produit est non nul seulement si x est dans le support de X ET s − x dans celui de Y.

**Exemples.**

| X et Y | Bornes | Densité de S |
|---|---|---|
| Uniformes sur [0, 1] | max(0 ; s − 1) ≤ x ≤ min(1 ; s) | s sur [0, 1], 2 − s sur [1, 2] (triangle) |
| Exponentielles de moyenne 1 | 0 ≤ x ≤ s | s × e^(−s) (loi gamma de forme 2) |
| Exponentielles de moyennes 1 et 2 | 0 ≤ x ≤ s | e^(−s/2) − e^(−s) |

P(X + Y ≤ 1,5) pour deux uniformes : 1 − 0,5²/2 = 0,875. Pour les moyennes 1 et 2 : P(S > 2) = 2e^(−1) − e^(−2) ≈ 0,6004.

## 2. Au-delà des sommes : la méthode de la fonction de répartition

Pour Z = g(X, Y) de densité jointe f :

1. pour chaque z, dessiner la région {g(x, y) ≤ z} ;
2. F_Z(z) = intégrale double de f sur cette région ;
3. f_Z = F_Z'.

**Exemple.** X, Y indépendantes uniformes sur [0, 1], W = Y/X :
- 0 < w ≤ 1 : F_W(w) = P(Y ≤ w × X) = w/2 (triangle) ;
- w > 1 : F_W(w) = 1 − 1/(2w) (complément) ;
- f_W(w) = 1/2 sur ]0, 1], 1/(2w²) au-delà ; P(W ≤ 2) = 0,75.

## Erreurs fréquentes

- Additionner les densités : l'aire totale vaudrait 2.
- Intégrer de 0 à l'infini sans tenir compte du support de Y : les bornes viennent des deux supports.
- Garder une seule formule pour toutes les valeurs de z : la région peut changer de forme (ici en w = 1).

## Exercices (réponses)

| N° | Énoncé | Réponses |
|---:|---|---|
| 1.1 | X, Y exponentielles de moyenne 1 : P(S < 2), E(S) | 1 − 3e^(−2) ≈ 0,5940 ; 2 |
| 1.2 | Moyennes 1 et 2 : densité de S, P(S > 2) | e^(−s/2) − e^(−s) ; ≈ 0,6004 |
| 2.1 | Uniformes : P(X + Y < 0,5) | 0,125 |
| 2.2 | Exponentielles de moyenne 1, W = Y/X | F_W(w) = w/(1 + w) ; P(Y ≤ 2X) = 2/3 ; médiane 1 |
| Question au public | Uniformes : P(X + Y < 1,2) | 1 − 0,8²/2 = 0,68 |

*Actu-Basics · Éveiller par les chiffres.*
