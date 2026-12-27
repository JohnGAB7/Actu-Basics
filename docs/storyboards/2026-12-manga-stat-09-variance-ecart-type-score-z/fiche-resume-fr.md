# Variance, écart-type et score z

Parcours statistique, vidéo 9 · Compétences S2.08 et S2.10 · Prérequis : vidéos 1 à 8

## 1. Variance et écart-type

**Définition.** La variance est la moyenne des carrés des écarts à la moyenne. L'écart-type est sa racine carrée ; il s'exprime dans l'unité des données. C'est une distance typique entre une valeur et la moyenne.

| Situation | Variance | Écart-type |
|---|---|---|
| Toutes les données (n valeurs) | σ² = (1/n) × Σ(xᵢ − x̄)² | σ = √σ² |
| Un échantillon d'une population plus grande | s² = (1/(n − 1)) × Σ(xᵢ − x̄)² | s = √s² |

**Pourquoi le carré ?** La somme des écarts vaut toujours 0. Leurs carrés ne s'annulent pas.

**Exemple.** Pots de 203, 199, 200, 197 et 201 g : moyenne 200, somme des carrés 9 + 1 + 0 + 9 + 1 = 20, σ² = 20 ÷ 5 = 4, σ = 2 g. Si ces pots sont un échantillon : s² = 20 ÷ 4 = 5, s ≈ 2,24 g.

## 2. Calculer vite et changer d'unité

- **Formule de calcul** : σ² = (moyenne des carrés) − (carré de la moyenne) = (1/n) × Σxᵢ² − x̄².
- **Tableau d'effectifs** : σ² = (1/n) × Σ(nⱼ × xⱼ²) − x̄².
- **Si y = a × x + b** : ȳ = a × x̄ + b, σ(y) = |a| × σ(x), variance multipliée par a². Le nombre b n'a aucun effet.

## 3. Score z

**Définition.** z = (x − x̄) ÷ σ : nombre d'écarts-types entre x et la moyenne. Il n'a pas d'unité. Dans l'autre sens : x = x̄ + z × σ. Les scores z d'une série ont pour moyenne 0 et pour écart-type 1.

| z compris entre | Toute série (Bienaymé-Tchebychev) | Série en forme de cloche |
|---|---|---|
| −2 et 2 | au moins 75 % des valeurs | environ 95 % |
| −3 et 3 | au moins 88,9 % | environ 99,7 % |

**Exemple.** Saut : (420 − 380) ÷ 25 = 1,6. Course : (9 − 10) ÷ 0,5 = −2, donc 2 écarts-types plus rapide que la moyenne : la course est plus remarquable.

## Erreurs fréquentes

- Interpréter la variance (g²) au lieu de l'écart-type (g).
- Confondre la moyenne des carrés et le carré de la moyenne.
- Diviser par n alors que l'énoncé parle d'un échantillon.
- Croire qu'un score z négatif est toujours mauvais.

## Exercices et réponses

1. Pages lues : 8, 14, 16, 22. Moyenne, variance, écart-type ? **15 ; 25 ; 5.**
2. Sinistres 7, 10, 11, 13 et un montant inconnu, moyenne 12 ? **19 ; écart-type 4.**
3. Dix valeurs, somme 50, somme des carrés 290 : écart-type ? **2.**
4. Moyenne 400, écart-type 50, hausse de 20 % puis −30 ? **450 ; 60 ; variance 3 600.**
5. Moyenne 60, écart-type 8 : valeur de score z −0,5 ? **56.**
6. 48 en logique (40 ; 5) ou 75 en mémoire (60 ; 12) ? **1,6 contre 1,25 : logique.**
7. Type examen. Sinistres 40, 70, 50, 100, 40, 70, 40, 70 ? **Moyenne 60, écart-type 20, score z de 100 : 2. Après une hausse de 10 % : 66, 22, et toujours 2.**
