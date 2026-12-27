# Fiche-résumé · Parcours actuariel, vidéo 14

**Méthode des moments : estimer une loi de sinistres, biais, n − 1, loi gamma** (séance A2b s01 d'Actuarial Lab)

Prérequis : espérance, variance, Var(Y) = E[Y²] − (E[Y])², loi de Poisson (vidéo 9) ; exponentielle de moyenne θ et de variance θ² (vidéo 10) ; espérance et variance d'une somme indépendante, E[X̄] = μ, Var(X̄) = σ² ÷ n (vidéo 11) ; franchise et taux d'élimination (vidéo 13). Exemples d'Actu-Basics Assurance, entreprise fictive.

## 1. Échantillon et estimateur

- **Définition.** Un estimateur θ̂ est une formule appliquée à l'échantillon (n observations indépendantes) : il est aléatoire. **biais = E[θ̂] − θ** ; **EQM = E[(θ̂ − θ)²]** (erreur quadratique moyenne).
- **Démonstration.** θ̂ − θ = (θ̂ − E[θ̂]) + b ; on développe le carré ; E[θ̂ − E[θ̂]] = 0 (linéarité, vidéo 11) ; donc **EQM = Var(θ̂) + b²**.
- **Exemple 1.1.** Exponentielle de moyenne θ = 2 000 €, n = 10 : EQM(X̄) = θ² ÷ n = **400 000** ; EQM(X₁) = θ² = 4 000 000 (10 fois plus).

## 2. Moyenne, variance empirique, erreur type

- **Définition.** x̄ = (1/n) × Σ xᵢ ; **s² = Σ (xᵢ − x̄)² ÷ (n − 1)** ; erreur type **se = s ÷ √n** (précision de la moyenne).
- **Démonstration.** Σ (Xᵢ − X̄)² = Σ (Xᵢ − μ)² − n × (X̄ − μ)² ; espérances : n × σ² et n × σ² ÷ n = σ² ; donc E[Σ (Xᵢ − X̄)²] = (n − 1) × σ² et **E[s²] = σ²** (sans biais).
- **Exemple 2.1 (animation).** Population 1, 2, 6 (milliers d'euros), σ² = 4,67 ; échantillons de deux : moyenne des variances ÷ n = 2,33 (trop petit), ÷ (n − 1) = **4,67**.
- **Exemple 2.2.** Dix sinistres (900, 1 500, 2 300, 700, 4 800, 1 100, 3 200, 1 900, 600, 2 500 €) : x̄ = 1 950 € ; s² = 15 525 000 ÷ 9 = 1 725 000 ; s = 1 313,39 € ; se = **415,33 €** ; moyenne à environ ± 830 €.

## 3. La méthode des moments

- **Définition.** On égale les moments de la loi à ceux de l'échantillon, une équation par paramètre : **E[X] = x̄**, puis **Var(X) = σ̂² = Σ (xᵢ − x̄)² ÷ n**. Exponentielle : θ̂ = x̄. Poisson : λ̂ = x̄.
- **Fait réel (Bortkiewicz, 1898).** Décès par coup de sabot, 200 corps-années : x̄ = 0,61 ; σ̂² = 196 ÷ 200 − 0,61² = 0,608 ≈ x̄ : la Poisson tient, **λ̂ = 0,61**.
- **Définition.** Loi gamma (α, θ) : pour α entier, loi de Y₁ + … + Y_α (exponentielles indépendantes de moyenne θ) ; prolongée à tout α > 0 ; α = 1 : exponentielle.
- **Démonstration.** E[X] = α × θ, Var(X) = α × θ² (vidéos 10 et 11) ; α × θ = x̄ et α × θ² = σ̂² ⇒ **θ̂ = σ̂² ÷ x̄** et **α̂ = x̄² ÷ σ̂²**.
- **Exemple 3.1 (animation).** Les dix sinistres : σ̂² = 1 552 500 ; exponentielle θ̂ = 1 950 (écart-type 1 950 ≠ 1 246, ne colle pas) ; gamma **θ̂ = 796,15 €**, **α̂ = 2,4493**.

## 4. Limites

- **Fait réel** (Assuralia, responsabilité civile automobile 2025) : coût moyen 4 865 €, mais 842 sinistres au-delà de 125 000 € (plus de 25 fois la moyenne) : la variance dépend de quelques sinistres géants, les estimations par les moments deviennent instables.

## Erreurs fréquentes

- Annoncer la moyenne à ± 2 × s : s mesure la dispersion des sinistres ; la précision de la moyenne est ± 2 × s ÷ √n.
- Écrire θ̂ = x̄ ÷ σ̂² (0,00126) : contrôle des unités, θ est en euros, donc θ̂ = σ̂² ÷ x̄.

## Exercices (réponses)

1. Décès 11, 14, 9, 13, 16 (10 000 assurés) : x̄ = **12,6** (taux 0,126 %) ; s² = 29,2 ÷ 4 = **7,3** ; se = 2,70 ÷ 2,24 = **1,21**.
2. Sinistres 500, 1 300, 2 700, 900, 1 600, 3 000 € : x̄ = 1 666,67 ; σ̂² = 822 222,22 ; **θ̂ = 493,33 €** ; **α̂ = 3,3784**.
3. *Type examen.* Sinistres 200, 800, 1 500, 300, 1 200 €, exponentielle par les moments : θ̂ = 800 € ; franchise 400 € : E[(X − 400)+] = 800 × e^(−0,5) = 485,22 € ; LER = **39,35 %** ; fréquence 0,1 : π̂ = **48,52 €**.

**À retenir.** On règle la loi pour qu'elle ait la même moyenne et la même variance que les sinistres observés.
