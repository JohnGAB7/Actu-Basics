# Paramètre, statistique et distribution d'échantillonnage

Parcours statistique, vidéo 32 · Compétences S6.01 et S6.02 · Prérequis : moyenne, variance, échantillon, espérance

## 1. Paramètre et statistique

| | Population (paramètre) | Échantillon (statistique) |
|---|---|---|
| Taille | N | n |
| Moyenne | μ = Σxᵢ ÷ N | x̄ = Σxᵢ ÷ n |
| Proportion | p = K ÷ N | p̂ = k ÷ n |
| Nature | fixe, le plus souvent inconnu | connue, change d'un échantillon à l'autre |

**Erreur d'échantillonnage** : statistique − paramètre (x̄ − μ ou p̂ − p). C'est l'effet du hasard, pas une faute de calcul.

## 2. Distribution d'échantillonnage

**Définition.** Avant le tirage, X₁, …, Xₙ sont aléatoires ; une statistique T = f(X₁, …, Xₙ) est donc une variable aléatoire. Sa loi, sur tous les échantillons possibles de taille n, est sa **distribution d'échantillonnage**.

**Méthode.** Lister les échantillons, calculer la statistique de chacun, regrouper les valeurs égales, vérifier que la somme des probabilités vaut 1.

**Exemple.** Population 2, 4, 6, 8 (μ = 5), deux tirages sans remise : 6 échantillons.

| x̄ | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| Probabilité | 1/6 | 1/6 | 2/6 | 1/6 | 1/6 |

**Démonstration.** E(X̄) = (E(X₁) + … + E(Xₙ)) ÷ n = n × μ ÷ n = **μ**, avec ou sans remise : la moyenne de l'échantillon est sans biais. Le maximum, lui, est biaisé : E(M) = 40 ÷ 6 ≈ 6,67 < 8.

## 3. Lire la distribution, effet de n

- Trois distributions à ne pas confondre : la population (un point = un individu), l'échantillon (un point = un individu tiré), la loi de X̄ (un point = un échantillon entier).
- Le centre reste μ quelle que soit n ; la largeur diminue quand n augmente, et la forme s'approche d'une cloche.
- Exemple (μ = 2 visites par an, tirages indépendants) : probabilité d'être à 0,5 au plus de μ : 20 % (n = 1), 54 % (n = 4), 87 % (n = 25), 99,8 % (n = 100).
- Motos avec remise, n = 2 : V(X) = 5 et V(X̄) = 40 ÷ 16 = 2,5 = 5 ÷ 2. Cas général à la vidéo 33.

## Erreurs fréquentes

- Écrire p = 0,6 quand c'est p̂ = 0,6.
- Confondre l'histogramme des données avec la distribution d'échantillonnage.
- Croire que le centre se rapproche de μ quand n augmente : il y est déjà, c'est la largeur qui diminue.
- Oublier l'un des deux ordres, (1 ; 3) et (3 ; 1), pour des tirages indépendants.

## Exercices et réponses

1. Âge moyen d'un recensement complet ; note moyenne de 30 copies tirées au hasard ? **Paramètre ; statistique.**
2. 600 contrats sinistrés sur 4 000 ; un audit en trouve 9 sur 50 : erreur ? **0,18 − 0,15 = +0,03.**
3. Population 1, 3, 8, deux tirages sans remise : loi de X̄ ? **2 ; 4,5 ; 5,5, chacune 1/3 ; espérance 4 = μ.**
4. Sinistre de 1, 2, 3 avec 0,5 ; 0,3 ; 0,2 ; deux sinistres indépendants : P(X̄ = 2) ? **0,09 + 0,20 = 0,29.**
5. p = 0,2 et n = 3 : P(p̂ = 0) ? **0,8³ = 0,512.**
6. p = 0,5 et n = 4 : P(0,25 ≤ p̂ ≤ 0,75) ? **14/16 = 0,875.**
7. Type examen. Population 10, 20, 30, 40, 50, deux tirages sans remise : μ, loi de X̄, P(25 ≤ X̄ ≤ 35) ? **30 ; 1/10 pour 15, 20, 40, 45 et 2/10 pour 25, 30, 35 ; 0,6.**

Données fictives, inventées pour le cours.
