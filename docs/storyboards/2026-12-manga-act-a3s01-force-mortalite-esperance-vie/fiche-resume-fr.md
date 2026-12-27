# Fiche-résumé · Parcours actuariel, vidéo 18

**Force de mortalité et espérance de vie : table, Makeham, UDD** (séance A3 s01 d'Actuarial Lab)

Prérequis : probabilité conditionnelle (vidéo 8) ; espérance d'une variable discrète (vidéo 9) ; fonction de survie, exponentielle, intégrale et primitive (vidéo 10) ; dérivée du logarithme d'une fonction (vidéo 15). Exemples d'Actu-Basics Assurance, entreprise fictive ; table du parcours MK (loi de Makeham, l(0) = 1 000 000, âge limite 116 ans).

## 1. La table de mortalité

- **Définition.** l(x) = nombre de survivants à l'âge exact x d'une génération ; **ₜpₓ = l(x + t) ÷ l(x)** (survie de x à x + t), **ₜqₓ = 1 − ₜpₓ** ; pour t = 1 : pₓ et qₓ.
- **Démonstration.** P(vivant à x + t | vivant à x) = P(vivant à x + t) ÷ P(vivant à x) (vidéo 8) = (l(x + t) ÷ l(0)) ÷ (l(x) ÷ l(0)) = l(x + t) ÷ l(x). Décès différé : **ₜ|qₓ = (l(x + t) − l(x + t + 1)) ÷ l(x) = ₜpₓ × qₓ₊ₜ**.
- **Exemple 1.1 (animation).** l(65) = 716 046, l(75) = 445 496 : ₁₀p₆₅ = **0,6222** ; ₁₀q₆₅ = 0,3778 ; 270 550 décès entre 65 et 75 ans.
- **Exemple 1.2.** ₂p₆₅ = 672 905 ÷ 716 046 = **0,9398** ; ₃q₆₅ = 1 − 0,9067 = **0,0933** ; ₂|q₆₅ = 23 694 ÷ 716 046 = **0,0331** (33 sur 1 000).

## 2. La force de mortalité

- **Définition.** **μₓ = lim (ₕqₓ ÷ h) quand h → 0 = −(d/dx) ln l(x)** ; pour h petit, la probabilité de mourir vaut environ μₓ × h.
- **Démonstration.** ₕqₓ ÷ h = −(1 ÷ l(x)) × (l(x + h) − l(x)) ÷ h → −l′(x) ÷ l(x) = −(ln l)′(x) (vidéo 15) ; en intégrant (vidéo 10) : ∫₀ᵗ μₓ₊ₛ ds = −ln(ₜpₓ), d'où **ₜpₓ = exp(−∫₀ᵗ μₓ₊ₛ ds)**.
- **Exemple 2.1.** μ = 0,02 constante : ∫ = 0,2 ; ₁₀pₓ = e^(−0,2) = **0,8187** ; ₁₀qₓ = 0,1813. Force constante : ₜpₓ = e^(−μ × t), la loi exponentielle (vidéo 10).

## 3. Les lois de mortalité

- **Définition.** Gompertz : μₓ = B × cˣ (c > 1) ; **Makeham : μₓ = A + B × cˣ** (A : accidents, B × cˣ : vieillissement) ; De Moivre : l(x) = ω − x, **μₓ = 1 ÷ (ω − x)**.
- **Exemple 3.1 (animation).** Table du parcours : A = 0,00089, c = 1,1038 ; la partie de Gompertz double tous les **ln 2 ÷ ln c ≈ 7,0 ans** ; μ₆₅ = 0,0282, μ₇₅ = 0,0742.
- **Démonstration.** cˢ = e^(s × ln c) ⇒ ∫₀ᵗ cˢ ds = (cᵗ − 1) ÷ ln c ; **ₜpₓ = exp(−A × t − B × cˣ × (cᵗ − 1) ÷ ln c)**.

## 4. L'espérance de vie

- **Définition.** K(x) = années entières encore vécues, T(x) = durée exacte ; **eₓ = E[K(x)] = Σₖ≥₁ ₖpₓ** ; **e̊ₓ = E[T(x)]**, aire sous la courbe de survie ; sous l'hypothèse de décès uniformes (UDD), **e̊ₓ = eₓ + 1/2**.
- **Démonstration.** K = Σₖ≥₁ 1(K ≥ k) ⇒ E(K) = Σ P(K ≥ k) (vidéo 9) ; K(x) ≥ k ⇔ vivant à x + k. Récurrence : ₖpₓ = pₓ × ₖ₋₁pₓ₊₁ ⇒ **eₓ = pₓ × (1 + eₓ₊₁)**.
- **Exemple 4.1 (animation).** Table 100, 90, 60, 20, 0 : e₀ = 0,9 + 0,6 + 0,2 = **1,7** ; triangles UDD = 1/2 ; e̊₀ = **2,2**.
- **Exemple 4.2.** p₆₅ = 0,97085 ; e₆₅ = 0,97085 × (1 + 11,686) = **12,316** ans ; e̊₆₅ = **12,816** ans (douze ans et dix mois).

## Erreurs fréquentes

- Diviser par l(0) au lieu de l(x) : 672 905 ÷ 1 000 000 = 0,6729 est la survie d'un nouveau-né jusqu'à 67 ans.
- Garder μ₆₅ dix ans : e^(−0,282) = 0,7543, alors que la vraie survie vaut 0,6222 (la force croît avec l'âge).
- Commencer la somme de eₓ à k = 0 : 13,316 au lieu de 12,316.

## Exercices (réponses)

1. l(60) = 1 000, l(61) = 950, l(62) = 880, l(63) = 780 : p₆₀ = **0,95** ; ₃p₆₀ = **0,78** ; q₆₁ = 70 ÷ 950 = **0,0737**.
2. μ = 0,05 constante : ₅pₓ = e^(−0,25) = **0,7788** ; ₅qₓ = **0,2212**.
3. De Moivre, ω = 100 : μ₆₀ = **0,025** ; ₁₀p₆₀ = **0,75** ; ₂₀p₆₀ = **0,5**.
4. Même table, l(64) = 0 : e₆₀ = 0,95 + 0,88 + 0,78 = **2,61** ; e̊₆₀ = **3,11** ans.
5. *Type examen.* Makeham A = 0,0005, B = 0,00003, c = 1,1 : μ₅₀ = 0,0005 + 0,00003 × 1,1⁵⁰ = **0,00402** ; ∫₀¹⁰ μ = 0,005 + 0,00352 × 16,72 = 0,0639 ; ₁₀p₅₀ = e^(−0,0639) = **0,9381**.

**À retenir.** La force de mortalité dit le risque à chaque instant ; la survie et l'espérance de vie s'en déduisent.
