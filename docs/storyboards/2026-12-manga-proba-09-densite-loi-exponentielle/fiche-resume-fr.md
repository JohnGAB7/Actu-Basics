# Fiche-résumé · Parcours probabilités, vidéo 9

**Variables continues, densité et loi exponentielle**

Prérequis : vidéo 8 (loi de Poisson, absence de mémoire), vidéos 6 et 7 (espérance, variance), intégrales et primitives usuelles. Actu-Basics Assurance est une entreprise fictive.

## 1. Variable continue et densité

- **Définition.** X est continue de densité f si **f(x) ≥ 0**, **∫ f(x) dx = 1** et **P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx** : une probabilité est une aire sous la courbe.
- **Exemple 1.1.** Réparation, f(x) = x/2 sur [0 ; 2] : aire totale = triangle 2 × 1 / 2 = 1 ; P(0,5 ≤ X ≤ 1,5) = 1,5²/4 − 0,5²/4 = 0,5.
- **Propriétés.** **P(X = a) = 0**, donc ≤ et < donnent la même probabilité. **E(X) = ∫ x f(x) dx**, **V(X) = ∫ x² f(x) dx − E(X)²**.
- **Exemple 1.2.** E(X) = [x³/6]₀² = 4/3 ≈ 1,333 h ; E(X²) = [x⁴/8]₀² = 2 ; V(X) = 2 − 16/9 = 2/9 ≈ 0,222.

## 2. Loi exponentielle

- **Définition.** λ > 0 : X ~ **E(λ)** a pour densité **f(x) = λ × e^(−λx)** pour x ≥ 0 (0 sinon). Loi du temps d'attente du prochain événement, au rythme moyen λ.
- **Queue (démontrée).** **P(X > t) = e^(−λt)**, P(X ≤ t) = 1 − e^(−λt).
- **Théorème.** **E(X) = 1/λ**, **V(X) = 1/λ²** (écart-type = moyenne).
- **Exemple 2.1.** Taxis, moyenne 5 min, λ = 0,2 : P(X > 10) = e^(−2) ≈ 0,135.
- **Absence de mémoire (démontrée).** **P(X > s + t | X > s) = P(X > t)** : déjà attendre ne rapproche pas l'événement.
- **Lien avec Poisson.** Si N_t ~ P(λt), l'attente T du premier événement vérifie P(T > t) = P(N_t = 0) = e^(−λt) : T ~ E(λ).

## Erreurs fréquentes

- Lire une probabilité sur la courbe : f(1) = 0,5 n'est pas P(X = 1), qui vaut 0 ; une densité peut dépasser 1.
- Confondre paramètre et moyenne : moyenne 5 min donne λ = 0,2, pas 5.
- Croire que la moyenne est la médiane : pour E(λ), la médiane vaut ln 2 / λ.

## Exercices (réponses)

1. **1.1** f(x) = c x² sur [0 ; 3] : 9c = 1, c = 1/9 ; P(X < 1) = 1/27 ≈ 0,037.
2. **1.2 (type examen)** f(x) = 3x² sur [0 ; 1] : P(X > 0,5) = 0,875 ; E(X) = 3/4 ; V(X) = 3/5 − 9/16 = 3/80 = 0,0375.
3. **2.1 (QCM)** Moyenne 10 : P(X > 10) = e^(−1) ≈ 0,368 (réponse B).
4. **2.2** λ = 0,5 : P(T ≤ 1) ≈ 0,393 ; P(1 < T < 3) = e^(−0,5) − e^(−1,5) ≈ 0,383 ; E = σ = 2 h.
5. **2.3 (type examen)** Moyenne 1 000 h : P(> 1 500 h) = e^(−1,5) ≈ 0,223 ; sachant 1 000 h, même probabilité ; médiane 1 000 ln 2 ≈ 693 h.
6. **Synthèse** Moyenne 5 min : P(> 10 min) = e^(−2) ≈ 0,135 ; déjà 5 min : encore 0,135 ; P(2 à 5 min) = e^(−0,4) − e^(−1) ≈ 0,302.
7. **Question au public** Médiane de l'attente : 5 ln 2 ≈ 3,47 min.

**À retenir.** Une probabilité continue est une aire sous la densité. Exponentielle : P(X > t) = e^(−λt), E = 1/λ, sans mémoire.
