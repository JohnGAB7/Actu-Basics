# Fiche-résumé · Parcours statistique, vidéo 7

**Moyenne et médiane : calculer et choisir le bon indicateur de centre**

Prérequis : vidéos 1 à 6 (variable quantitative, notation Σ, règle de trois, effectifs, fréquences et fréquences cumulées, histogramme, forme d'une distribution). Actu-Basics Assurance est une entreprise fictive.

## 1. La moyenne

| Notion | Définition et formule |
|---|---|
| Moyenne arithmétique | x̄ = (1/n) Σ xᵢ = (x₁ + … + xₙ)/n : le total partagé en parts égales |
| Moyenne pondérée (tableau) | x̄ = (1/n) Σ nⱼ xⱼ = Σ fⱼ xⱼ, avec n = n₁ + … + n_k |
| Données groupées en classes | on remplace chaque classe [a ; b[ par son centre cⱼ = (a + b)/2 : x̄ ≈ (1/n) Σ nⱼ cⱼ (estimation) |
| Point d'équilibre | Σ (xᵢ − x̄) = 0 |

- **Exemple (ventes de Marvette, milliers de F CFA).** 12, 15, 9, 20, 14 : total 70, x̄ = 70/5 = 14. Écarts : −2, +1, −5, +6, 0 ; au-dessus 1 + 6 = 7, au-dessous 2 + 5 = 7.
- **Démonstration.** Σ (xᵢ − x̄) = Σ xᵢ − n x̄ = n x̄ − n x̄ = 0, pour toute série.
- **Exemple pondéré.** 100 contrats : 0 sinistre (50), 1 (30), 2 (15), 3 (5). Σ nⱼ xⱼ = 0 + 30 + 30 + 15 = 75, x̄ = 0,75 sinistre par contrat.
- **Exemple groupé.** Temps de trajet de 40 élèves, classes de 10 min, effectifs 6, 14, 10, 6, 3, 1 ; centres 5 à 55 : Σ nⱼ cⱼ = 30 + 210 + 250 + 210 + 135 + 55 = 890, x̄ ≈ 890/40 = 22,25 min.

## 2. La médiane

| Notion | Définition et formule |
|---|---|
| Série rangée | x₍₁₎ ≤ x₍₂₎ ≤ … ≤ x₍ₙ₎ : x₍ᵢ₎ est la i-ième plus petite valeur |
| Médiane Me | partage la série rangée en deux moitiés de même effectif |
| n impair | Me = la valeur de rang (n + 1)/2 |
| n pair | Me = (x₍ₙ/₂₎ + x₍ₙ/₂₊₁₎)/2 |
| Classes | classe médiane [a ; b[ : la première où la fréquence cumulée atteint 0,5 ; Me ≈ a + (0,5 − Fⱼ₋₁)/fⱼ × (b − a) |

- **n impair.** 8, 10, 12, 12, 15, 18, 30 : rang (7 + 1)/2 = 4, Me = 12 ; x̄ = 105/7 = 15.
- **n pair.** 3, 7, 4, 9, 5, 12, 6, 8 → rangées 3, 4, 5, 6, 7, 8, 9, 12 : Me = (6 + 7)/2 = 6,5.
- **Classes.** Temps de trajet : F = 0,15 à 10 min, 0,50 à 20 min ; classe médiane [10 ; 20[, f = 0,35 : Me ≈ 10 + (0,50 − 0,15)/0,35 × 10 = 20 min.

## 3. Choisir entre moyenne et médiane

- **Robustesse.** Si une valeur passe de x à x', la moyenne bouge de (x' − x)/n ; la médiane ne dépend que du rang du milieu. **La médiane est robuste, la moyenne non.**
- **Exemple.** 7 étals : 30, 40, 45, 45, 50, 55, 64 : x̄ = 329/7 = 47, Me = 45. Le plus grand passe à 155 : x̄ = 47 + (155 − 64)/7 = 47 + 13 = 60, Me = 45.
- **Forme.** Symétrique : x̄ ≈ Me. Étalée à droite : x̄ > Me. Étalée à gauche : x̄ < Me.
- **Question d'examen.** Temps de trajet : x̄ ≈ 22,25 min > Me ≈ 20 min : distribution étalée à droite (quelques trajets de 40 à 60 min). Élève typique : la médiane.
- **Règle.** Données étalées ou valeurs extrêmes : la médiane pour la valeur typique ; la moyenne pour un total (coût total des sinistres).

## Erreurs fréquentes

- Faire la moyenne de deux moyennes sans pondérer : classe A (20 élèves, 12) et B (30 élèves, 14) donnent (20 × 12 + 30 × 14)/50 = 660/50 = 13,2, pas 13.
- Chercher la médiane sans ranger la série (8, 12, 25, 10, 15 : Me = 12, pas 25).
- Croire que la moyenne est la valeur « typique » d'une distribution étalée.

## Exercices (réponses)

1. **1.1** Notes 11, 14, 9, 16, 15 : 65/5 = 13.
2. **1.2 (type examen)** 6 sinistres, moyenne 150 ; connus 120, 90, 200, 130, 160 (total 700) : sixième = 6 × 150 − 700 = 200.
3. **2.1** Buts 2, 0, 3, 1, 4, 1 → 0, 1, 1, 2, 3, 4 : Me = (1 + 2)/2 = 1,5.
4. **2.2 (type examen)** 100 contrats : x₍₅₀₎ = 0, x₍₅₁₎ = 1, Me = 0,5 < x̄ = 0,75.
5. **3.1** Prix des maisons avec quelques villas : la médiane.
6. **3.2 (type examen)** Séjours de 50 assurés, [0 ; 2[ : 30, [2 ; 4[ : 12, [4 ; 8[ : 6, [8 ; 16[ : 2. (a) x̄ ≈ (30 + 36 + 36 + 24)/50 = 126/50 = 2,52 jours ; (b) f₁ = 0,6 ≥ 0,5, Me ≈ 0,5/0,6 × 2 ≈ 1,67 jour ; (c) x̄ > Me : étalée à droite.

**À retenir.** La moyenne est le point d'équilibre, la médiane le milieu. Avant de donner une moyenne, regarde la médiane : si elles s'écartent, la distribution est étalée.
