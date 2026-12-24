# Lois du khi-deux, de Student et de Fisher

Parcours statistique, vidéo 34 · Prérequis : loi normale, variance d'un échantillon (vidéo 9), erreur standard (vidéo 33)

## 1. Les trois lois

**Définitions.** Z, Z₁, …, Zₖ sont des variables indépendantes de loi normale centrée réduite. U et V suivent des lois du khi-deux, et les variables d'un même rapport sont indépendantes.

| Loi | Construction | Espérance | Variance |
|---|---|---|---|
| Khi-deux à k degrés, χ²(k) | Z₁² + … + Zₖ² | k | 2k |
| Student à k degrés, t(k) | Z ÷ √(U/k), avec U de loi χ²(k) | 0 (si k > 1) | k ÷ (k − 2) (si k > 2) |
| Fisher à k₁ et k₂ degrés, F(k₁ ; k₂) | (U/k₁) ÷ (V/k₂), avec U de loi χ²(k₁) et V de loi χ²(k₂) | k₂ ÷ (k₂ − 2) (si k₂ > 2) | 2k₂² × (k₁ + k₂ − 2) ÷ [k₁ × (k₂ − 2)² × (k₂ − 4)] (si k₂ > 4) |

**Intuition.** Le khi-deux mesure une dispersion. Student est une loi normale aux queues plus épaisses, car on a ajouté le hasard de s. Fisher compare deux dispersions : un rapport proche de 1 veut dire qu'elles se ressemblent.

## 2. Quelle loi choisir ?

Les données sont supposées de loi normale : à vérifier avec un graphique.

| Situation | Valeur calculée | Loi |
|---|---|---|
| Une variance, σ annoncé | (n − 1) × s² ÷ σ² | χ²(n − 1) |
| Une moyenne, σ inconnu | (x̄ − μ) ÷ (s/√n) | t(n − 1) |
| Deux variances, même σ supposé | s₁² ÷ s₂² | F(n₁ − 1 ; n₂ − 1) |

**Degrés de liberté.** La somme des n écarts à x̄ est nulle : le dernier est imposé par les autres. Il reste n − 1 écarts libres. Chaque paramètre estimé avec les données coûte un degré.

## 3. Démonstrations

**Espérance et variance du khi-deux.** V(Z) = E(Z²) − E(Z)² (vidéo 9), donc E(Z²) = 1 + 0 = 1 et E(X) = k. La densité vérifie φ′(z) = −z × φ(z) : par intégration par parties, E(Z⁴) = 3 × E(Z²) = 3, donc V(Z²) = 3 − 1 = 2. Les carrés sont indépendants, leurs variances s'additionnent : V(X) = 2k.

**Loi de la variance.** Xᵢ − μ = (Xᵢ − X̄) + (X̄ − μ). On met au carré et on additionne ; le double produit est nul :

Σ(Xᵢ − μ)² = (n − 1) × S² + n × (X̄ − μ)²

On divise par σ² : à gauche χ²(n), à droite un carré normal χ²(1). Il reste χ²(n − 1) pour (n − 1) × S²/σ². L'indépendance de X̄ et de S² est admise (théorème de Cochran).

**Student.** T = [(X̄ − μ) ÷ (σ/√n)] × (σ/S) = (X̄ − μ) ÷ (S/√n) : σ disparaît.

**Fisher.** (S₁²/σ²) ÷ (S₂²/σ²) = S₁²/S₂² : σ disparaît aussi.

**Deux propriétés.** F₀,₀₅(k₂ ; k₁) = 1 ÷ F₀,₉₅(k₁ ; k₂), car F > q équivaut à 1/F < 1/q. Si T suit t(k), alors T² suit F(1 ; k).

## 4. L'exemple des cinq pots

Pesées : 502, 498, 505, 501, 504 g. x̄ = 2 510 ÷ 5 = 502 ; écarts 0, −4, 3, −1, 2 ; somme des carrés 30 ; s² = 30 ÷ 4 = 7,5.

- **La machine est-elle régulière (σ = 2,5) ?** 4 × 7,5 ÷ 6,25 = 4,8, sous la limite 9,488 de χ²(4) à l'ordre 0,95 : compatible.
- **La vraie moyenne peut-elle être 500 g ?** s/√n = √(7,5 ÷ 5) ≈ 1,225 ; t ≈ 2 ÷ 1,225 ≈ 1,633, sous la limite 2,776 de t(4) à l'ordre 0,975 : l'écart peut venir du hasard.

## Erreurs fréquentes

- Lire la ligne n au lieu de la ligne n − 1.
- Garder 1,96 quand σ est inconnu et n petit : avec 4 degrés, on dépasse 1,96 dans 12,2 % des cas, et non 5 %.
- Échanger les degrés de Fisher : F₀,₉₅(5 ; 10) = 3,326, mais F₀,₉₅(10 ; 5) = 4,735. Le numérateur vient en premier.

## Exercices et réponses

1. X suit χ²(8) : espérance, variance, écart-type ? **8 ; 16 ; 4.**
2. Type examen. X et Y normales indépendantes, moyenne 0, écart-type 3. Probabilité d'être à plus de 6 du centre ? **(X/3)² + (Y/3)² suit χ²(2) et doit dépasser 36/9 = 4 : e⁻² ≈ 0,135.**
3. n = 9, x̄ = 54, s = 6, valeur annoncée 50 ? **t = 4 ÷ 2 = 2 < t₀,₉₇₅(8) = 2,306 : pas surprenant.**
4. Type examen. Z normale centrée réduite, U de loi χ²(4), indépendantes. Trouver c tel que P(Z > c × √U) = 0,05. **2Z/√U suit t(4), donc 2c = 2,132 et c = 1,066.**
5. Quantile d'ordre 0,05 de F(10 ; 5) ? **1 ÷ F₀,₉₅(5 ; 10) = 1 ÷ 3,326 ≈ 0,301.**
6. Type examen. Loi de W = 2 × (Z₁² + Z₂²) ÷ (Z₃² + Z₄² + Z₅² + Z₆²) ? **F(2 ; 4).**
7. Synthèse. Site 1 : n = 16, x̄ = 53, s = 8 ; site 2 : n = 10, s = 5. a) Moyenne 50 ? b) σ = 6 ? c) Même σ ? **a) t = 3 ÷ 2 = 1,5 < 2,131 : plausible. b) 15 × 64 ÷ 36 ≈ 26,67 > 24,996 : surprenant. c) 64 ÷ 25 = 2,56 < 3,006 : plausible.**

Données fictives, inventées pour le cours.
