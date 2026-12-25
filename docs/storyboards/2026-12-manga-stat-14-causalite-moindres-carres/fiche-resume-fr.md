# Corrélation ou causalité, et droite des moindres carrés

Parcours statistique, vidéo 14 · Compétences S3.06 et S3.07 · Prérequis : vidéos 1 à 13

## 1. Corrélation ou causalité

**Définitions.** X est une **cause** de Y si modifier X, toutes choses égales par ailleurs, change Y. Z est un **facteur de confusion** (cause commune) si Z agit à la fois sur X et sur Y : X et Y peuvent alors être corrélés sans que X agisse sur Y.

**Quatre explications à tester** devant une corrélation : X agit sur Y ; Y agit sur X (causalité inverse) ; Z agit sur les deux ; le hasard. Meilleure preuve : l'expérience avec tirage au sort. Sinon : comparer à facteur égal, vérifier que la cause précède l'effet, chercher un mécanisme.

**Exemple.** Jus glacés et coupures de courant : r = 40 ÷ √(450 × 4,5) ≈ 0,89 sur huit semaines, mais r = 0 dans les semaines fraîches et r = 0 dans les semaines très chaudes. La cause commune est la chaleur.

## 2. Droite des moindres carrés

C'est la droite y = ax + b qui rend minimale la somme des carrés des résidus S(a, b) = Σ (yᵢ − (axᵢ + b))².

| | Formule | Exemple (température, jus) |
|---|---|---|
| Pente | a = cov(x, y) ÷ σₓ² = r × σᵧ ÷ σₓ | 40 ÷ 8 = 5 |
| Ordonnée à l'origine | b = ȳ − a x̄ | 50 − 5 × 30 = −100 |

**Démonstration.** (1) Pour a fixé, zᵢ = yᵢ − axᵢ : S = Σ(zᵢ − z̄)² + n(z̄ − b)², minimale pour b = z̄ = ȳ − a x̄ : la droite passe par le point moyen. (2) Alors S ÷ n = σₓ² (a − cov ÷ σₓ²)² + σᵧ² − cov² ÷ σₓ², minimale pour a = cov(x, y) ÷ σₓ².

## 3. Interpréter et prédire

- **Pente** : écart moyen de y, selon la droite, quand x augmente d'une unité. C'est une association, pas un effet.
- **Prédiction** : ŷ = ax + b. **Résidu** : e = y − ŷ (positif si le point est au-dessus). La somme des résidus est nulle.
- **Extrapoler**, c'est prédire hors de l'intervalle des données : à éviter. À 15 degrés, la droite annonce −25 jus !

## Erreurs fréquentes

- Conclure d'un r élevé à une cause : r(x, y) = r(y, x), il n'indique aucun sens.
- Prendre r pour la pente : r est sans unité, a est en unités de y par unité de x.
- Inverser la droite pour prédire x : il faut refaire le calcul, avec la pente cov(x, y) ÷ σᵧ².

## Exercices et réponses

1. Plus de moustiquaires distribuées, plus de paludisme : pourquoi ? **Causalité inverse : on en envoie plus là où le paludisme est fort.**
2. Accidents avec stage : débutants 20/100, expérimentés 20/400 ; sans : 80/400 et 5/100. Effet du stage ? **8 % contre 17 % au total, mais 20 % et 20 %, 5 % et 5 % à expérience égale : aucun effet visible.**
3. Distances 2, 4, 6, 8 km ; durées 11, 15, 21, 29 min ? **ŷ = 3x + 4.**
4. x̄ = 40, σₓ = 10, ȳ = 200, σᵧ = 50, r = 0,6 : prédiction à 50 ? **a = 3, b = 80, ŷ = 230.**
5. Une course de 5 km a duré 22 min : résidu ? Prédire 40 km ? **+3 min ; non, extrapolation.**
6. Pente 3 dans ŷ = 3x + 80 (x : âge) ? **Un an de plus va avec 3 milliers de francs de plus en moyenne.**
7. Type examen. Pluie 2, 4, 6, 8, 10 cm ; sinistres 15, 20, 30, 40, 45 ? **ŷ = 4x + 6 ; 34 sinistres à 7 cm ; les parapluies ne sont pas la cause, la pluie est la cause commune.**

Données fictives, inventées pour le cours.
