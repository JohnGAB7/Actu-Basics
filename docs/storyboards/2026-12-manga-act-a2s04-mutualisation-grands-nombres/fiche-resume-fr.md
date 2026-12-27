# Fiche-résumé · Parcours actuariel, vidéo 11

**Mutualisation et loi des grands nombres : somme de risques, théorème central limite, corrélation** (séance A2 s04 d'Actuarial Lab)

Prérequis : indépendance (vidéo 8), espérance, variance et loi binomiale (vidéo 9), densité et fonction de répartition (vidéo 10). Produits fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. Somme et moyenne de risques indépendants

- **Propriétés.** X₁, …, Xₙ indépendantes, d'espérance μ et de variance σ². Somme Sₙ : E[Sₙ] = nμ ; Var(Sₙ) = nσ². Moyenne X̄ₙ = Sₙ / n : E[X̄ₙ] = μ ; Var(X̄ₙ) = σ² / n ; **σ(X̄ₙ) = σ / √n**.
- **Un contrat.** Sinistre de 10 000 € avec la probabilité 1 % : μ = 100 € ; σ² = 10 000² × 0,01 × 0,99 = 990 000 ; σ = 994,99 €.
- **Exemple 1.1.** 10 000 contrats : E[N] = 100 ; Var(N) = 99 ; E[S] = 1 000 000 € ; σ(S) = 100 × 994,99 = 99 498,74 € ; σ(X̄) = 994,99 / 100 = **9,95 €**.

## 2. Loi des grands nombres

- **Théorème.** Pour des variables indépendantes de même loi, d'espérance μ et de variance finie : pour tout ε > 0, P(|X̄ₙ − μ| > ε) → 0 quand n → ∞.
- **Coefficient de variation.** CV(Sₙ) = σ(Sₙ) / E[Sₙ] = σ / (μ √n) : le risque relatif baisse en √n.
- **Exemple 2.1 (animation).** Écart-type du coût moyen : 99,50 € (n = 100), 31,46 € (n = 1 000), 9,95 € (n = 10 000). Cent fois plus de contrats, dix fois moins d'incertitude.

## 3. Loi normale et théorème central limite

- **Loi normale N(μ, σ²).** Densité en cloche f(x) = e^(−(x−μ)²/(2σ²)) / (σ√(2π)). Z = (X − μ)/σ suit N(0, 1), de répartition Φ. P(X > x) = 1 − Φ((x − μ)/σ). Φ(1,645) = 0,95 ; Φ(1,96) = 0,975.
- **Théorème central limite.** Pour n grand, (Sₙ − nμ)/(σ√n) ≈ N(0, 1), quelle que soit la loi des Xᵢ. Pour un nombre entier : correction de continuité (au moins 120 → plus de 119,5).
- **Exemple 3.1.** N de moyenne 100, d'écart-type √99 = 9,9499 : z = 19,5 / 9,9499 = 1,96 ; P(N ≥ 120) ≈ 1 − 0,975 = **2,50 %**.

## 4. Corrélation : la limite de la mutualisation

- **Définition.** Coefficient de corrélation ρ ∈ [−1, 1]. Pour n risques de variance σ² et de corrélation commune ρ (formule admise) : Var(X̄ₙ) = σ²/n + ((n − 1)/n) ρσ² → ρσ².
- **Exemple 4.1.** 1 000 risques, σ = 10 000 € : sans corrélation 316,23 € ; avec ρ = 5 % : √5 095 000 = **2 257,21 €** (environ 7 fois plus) ; plancher 10 000 √0,05 = 2 236,07 €.

## Erreurs fréquentes

- Diviser l'écart-type par n au lieu de √n : 0,0995 € au lieu de 9,95 €.
- Croire que le risque total baisse : σ(S) = √n σ augmente ; c'est le coefficient de variation qui baisse (99,5 % pour 100 contrats, 9,95 % pour 10 000).
- Oublier la correction de continuité : 2,22 % au lieu de 2,50 %.
- Croire que la mutualisation efface tout risque : avec ρ > 0, σ(X̄ₙ) → σ√ρ ; le risque systématique se réassure.

## Exercices (réponses)

1. 100 contrats, 2 %, 5 000 € : E[N] = 2 ; Var(N) = 1,96 ; σ(N) = 1,4 ; coût total moyen **10 000 €**, écart-type **7 000 €**.
2. μ = 100 €, σ² = 990 000 : CV ≤ 5 % ⇔ n ≥ 990 000 / (0,05² × 100²) = **39 600 contrats**.
3. N de moyenne 100, d'écart-type 9,9499 : z = 14,5 / 9,9499 = 1,46 ; P(N ≥ 115) ≈ 1 − 0,9279 = **0,0721**.
4. 100 risques, σ = 5 000 €, ρ = 10 % : **500 €** sans corrélation, √2 725 000 = **1 650,76 €** avec.
5. *Type examen.* 10 000 contrats à 1 %, 10 000 €, prime 110 € : sinistres > 1 100 000 € ⇔ N ≥ 111 ; z = 10,5 / 9,9499 = 1,06 ; P ≈ 1 − 0,8554 = **0,1446**.

**À retenir.** Mutualiser rend le coût moyen prévisible, en √n, tant que les risques sont indépendants.
