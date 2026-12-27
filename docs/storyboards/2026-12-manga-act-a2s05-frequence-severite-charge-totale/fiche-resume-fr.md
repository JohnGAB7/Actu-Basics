# Fiche-résumé · Parcours actuariel, vidéo 12

**Fréquence, sévérité et charge totale : somme aléatoire, Poisson composé, approximation normale** (séance A2 s05 d'Actuarial Lab)

Prérequis : probabilités totales et indépendance (vidéo 8), espérance, variance, E[Y²] = Var(Y) + (E[Y])², lois binomiale et de Poisson (vidéo 9), loi exponentielle (vidéo 10), loi normale (vidéo 11). Produits fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. La charge totale et sa moyenne

- **Définition.** Fréquence N : nombre de sinistres. Sévérité Xᵢ : montant du sinistre i, indépendants, de même loi que X, indépendants de N. Charge totale **S = X₁ + … + X_N** (S = 0 si N = 0).
- **Démonstration** (probabilités totales, vidéo 8 ; définition de l'espérance, vidéo 9 ; espérance d'une somme, vidéo 11). E[S] = Σₛ s × P(S = s) = Σₙ P(N = n) × E[S | N = n], et E[S | N = n] = n × E[X] (montants indépendants de N) ; donc E[S] = E[X] × Σ n × P(N = n) = **E[N] × E[X]**.
- **Exemple 1.1.** 100 contrats à 10 %, 5 000 € par sinistre : E[N] = 10 ; E[S] = 10 × 5 000 = **50 000 €**.

## 2. La variance de la charge totale

- **Propriété.** **Var(S) = E[N] × Var(X) + Var(N) × (E[X])²** : terme de sévérité, puis terme de fréquence.
- **Démonstration** (E[Y²] = Var(Y) + (E[Y])², vidéo 9 ; variance d'une somme indépendante, vidéo 11). E[S² | N = n] = n × Var(X) + n² × (E[X])² ; E[S²] = E[N] × Var(X) + E[N²] × (E[X])² ; Var(S) = E[S²] − (E[N] × E[X])² = E[N] × Var(X) + (E[N²] − E[N]²) × (E[X])².
- **Exemple 2.1.** Même portefeuille : Var(N) = 9, Var(X) = 0 ; Var(S) = 9 × 5 000² = 225 000 000 ; σ_S = **15 000 €**.

## 3. Le modèle de Poisson composé

- **Propriété.** N de Poisson de paramètre λ : E[N] = Var(N) = λ, d'où **E[S] = λ × E[X]** et **Var(S) = λ × E[X²]** (second moment). Montants exponentiels de moyenne θ (variance θ², vidéo 10) : E[X²] = θ² + θ² = 2θ². Si X > 0 : P(S = 0) = P(N = 0) = e^(−λ).
- **Exemple 3.1.** λ = 50, θ = 2 000 € : E[S] = 100 000 € ; E[X²] = 8 000 000 ; Var(S) = 400 000 000 ; σ_S = **20 000 €**.

## 4. Les années très chères

- **Approximation normale** (théorème central limite) : P(S > s) ≈ 1 − Φ((s − E[S]) / σ_S).
- **Exemple 4.1 (animation, 4 000 années simulées).** P(S > 130 000) ≈ 1 − Φ(1,5) = **6,68 %** (simulation : 7,1 %).
- **Exemple 4.2.** Même moyenne, Var(N) = 100 au lieu de 50 : Var(S) = 50 × 2 000² + 100 × 2 000² = 600 000 000 ; σ_S = **24 494,90 €** (22 % de risque en plus).

## Erreurs fréquentes

- Écrire E[S] = N × E[X] : c'est E[S | N], encore aléatoire.
- Oublier le terme de fréquence Var(N) × (E[X])² : avec un montant fixe, on trouverait une variance nulle.
- Calculer λ × Var(X) au lieu de λ × E[X²] : 14 142 € au lieu de 20 000 €.

## Exercices (réponses)

1. N de Poisson de moyenne 20, 3 000 € par sinistre : E[S] = **60 000 €**.
2. N binomiale (50 ; 10 %), montants exponentiels de moyenne 1 000 € : E[S] = **5 000 €** ; Var(S) = 5 × 1 000 000 + 4,5 × 1 000² = **9 500 000**.
3. N de Poisson de moyenne 10, montants 1 ou 2 (en milliers d'euros) à 50 % : E[X] = 1,5 ; E[X²] = 2,5 ; E[S] = **15** ; Var(S) = **25** ; P(S = 0) = e^(−10) = **0,0000454**.
4. *Type examen.* N de Poisson de moyenne 40, sinistre de 1 000 € (80 %) ou 6 000 € (20 %) : E[X] = 2 000 ; E[X²] = 8 000 000 ; E[S] = 80 000 € ; σ_S = 17 888,54 € ; z = 1,68 ; P(S > 110 000) ≈ 1 − 0,9535 = **0,0465**.

**À retenir.** La charge moyenne est la fréquence moyenne fois la sévérité moyenne ; sa variance ajoute le risque des deux.
