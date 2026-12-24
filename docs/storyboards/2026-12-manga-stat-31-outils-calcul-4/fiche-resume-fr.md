# Outils de calcul 4 : développements de Taylor, intégrales et changements de variables

Parcours statistique, vidéo 31 · Prérequis : vidéo 12, « Outils de calcul 2 : droites, puissances, exponentielle et logarithme »

## 1. Développements de Taylor

**Définition.** Si f est n fois dérivable en a, son **polynôme de Taylor d'ordre n** en a est la somme, pour k de 0 à n, des termes f⁽ᵏ⁾(a) ÷ k! × (x − a)ᵏ. À l'ordre 2 :

T₂(x) = f(a) + f′(a) × (x − a) + f″(a) ÷ 2 × (x − a)²

**D'où viennent les factorielles.** On cherche P(x) = c₀ + c₁ × x + c₂ × x² qui copie f en 0. P(0) = c₀ = f(0) ; P′(0) = c₁ = f′(0) ; P″(0) = 2c₂ = f″(0), donc c₂ = f″(0) ÷ 2.

**Reste de Lagrange (admis).** Si f est n + 1 fois dérivable, à dérivées continues, il existe c entre a et x tel que f(x) − Tₙ(x) = f⁽ⁿ⁺¹⁾(c) ÷ (n + 1)! × (x − a)ⁿ⁺¹. On majore ce terme pour borner l'erreur.

| Fonction | Près de 0 |
|---|---|
| eˣ | 1 + x + x² ÷ 2 + x³ ÷ 6 + … |
| ln(1 + x) | x − x² ÷ 2 + x³ ÷ 3 − … |

**Exemple.** T₂(0,1) = 1 + 0,1 + 0,1² ÷ 2 = 1,105. L'erreur vaut eᶜ ÷ 6 × 0,001, avec eᶜ < 2 : elle est sous 0,00034. Donc 1,105 < e^0,1 < 1,10534.

## 2. Calculer une intégrale

**Définition.** L'intégrale de f, continue, de a à b est l'aire entre la courbe et l'axe, comptée en négatif sous l'axe. Si F est une primitive de f (F′ = f), alors ∫ₐᵇ f(x) dx = F(b) − F(a).

**Démonstration.** A(x) est l'aire entre a et x. Un pas h ajoute une bande proche d'un rectangle : A(x + h) − A(x) ≈ f(x) × h. On divise par h, h tend vers 0 : A′ = f. A et F diffèrent d'une constante, car leur différence a une pente nulle partout. Comme A(a) = 0, l'aire est A(b) − A(a) = F(b) − F(a).

| Méthode | Formule | D'où elle vient |
|---|---|---|
| Par parties | ∫ₐᵇ u × v′ dx = [u × v]ₐᵇ − ∫ₐᵇ u′ × v dx | on intègre (u × v)′ = u′ × v + u × v′ |
| Changement de variable | ∫ₐᵇ f(g(x)) × g′(x) dx = ∫ f(u) du, de g(a) à g(b) | on intègre (F(g(x)))′ = f(g(x)) × g′(x) |

**Par parties.** ∫₀² x × e⁻ˣ dx, avec u = x et v′ = e⁻ˣ : [−x × e⁻ˣ]₀² + ∫₀² e⁻ˣ dx = −2e⁻² − e⁻² + 1 = 1 − 3e⁻² ≈ 0,594.

**Changement de variable.** ∫₀² x × e^(−x²) dx, avec u = x² et du = 2x dx ; les bornes 0 et 2 deviennent 0 et 4 : ½ × (1 − e⁻⁴) ≈ 0,4908.

## 3. Deux variables et jacobien

**Fubini (admis).** Si y va de g(x) à h(x) quand x est fixé, on intègre d'abord en y, puis en x.

**Jacobien (théorème admis).** J = ∂x/∂u × ∂y/∂v − ∂x/∂v × ∂y/∂u, et ∬ f dx dy = ∬ f × |J| du dv. Pour une transformation linéaire, |J| est l'aire du parallélogramme image du carré unité : |a × d − b × c|.

**Polaires.** x = r × cos θ, y = r × sin θ. J = cos θ × r × cos θ − (−r × sin θ) × sin θ = r × (cos² θ + sin² θ) = r. Donc **dx dy = r × dr dθ**.

**D'où vient √(2π).** Soit I = ∫ e^(−x²/2) dx sur toute la droite. I² est le produit de deux intégrales égales, donc l'intégrale double de e^(−(x² + y²)/2) sur le plan. En polaires, I² = 2π × [−e^(−r²/2)] de 0 à l'infini = 2π × (0 + 1) = 2π. Comme I > 0, I = √(2π) ≈ 2,5066.

## Erreurs fréquentes

- Utiliser Taylor loin du point : pour ln(1 + x) en x = 2, T₄(2) ≈ −1,333 au lieu de 1,099.
- Changer de variable en gardant les anciennes bornes : 0,4323 au lieu de 0,4908.
- Oublier le facteur r : 6π au lieu de 9π pour l'aire du disque de rayon 3.

## Exercices et réponses

1. √(1 + x) en 0 à l'ordre 2, puis √1,2 ? **1 + x ÷ 2 − x² ÷ 8 ; 1 + 0,1 − 0,005 = 1,095.**
2. Type examen. Actu-Basics Assurance (fictive) : P = 1 − e⁻ˣ avec x = 0,04, à l'ordre 2, et l'erreur ? **0,04 − 0,0008 = 3,92 % ; erreur sous 0,000011.**
3. ∫₀¹ x × eˣ dx ? **e − (e − 1) = 1.**
4. Type examen. Coût moyen m = ∫ x × (1 ÷ 1 000) × e^(−x/1 000) dx, de 0 à l'infini ? **1 000 euros.**
5. x = u + v, y = u − v, u et v entre 0 et 1 : jacobien et aire ? **J = −2, |J| = 2, aire 2.**
6. ∬ (x² + y²) dx dy sur le disque de rayon 2 ? **2π × 4 = 8π ≈ 25,1.**
7. Type examen. Écarts d'un tir indépendants, de loi normale centrée réduite : probabilité d'être à moins de R du centre ? **1 − e^(−R²/2) ; R = 2 : environ 0,865 ; R = 0,2 : 0,02 − 0,02² ÷ 2 = 0,0198.**

Données fictives, inventées pour le cours.
