# Fiche-résumé · Parcours probabilités, vidéo 19

**Probabilités et assurance : franchise, plafond et coassurance**

Prérequis : vidéo 6 (espérance), vidéos 9 et 10 (lois exponentielle et uniforme), vidéo 14 (fonction de survie). Actu-Basics Assurance est une entreprise fictive.

## 1. Espérance par la fonction de survie

- Pour X positive, **E(X) = ∫₀^∞ S(x) dx**, avec S(x) = P(X > x) : l'espérance est l'aire sous la survie (chaque tranche dx de perte compte avec la probabilité S(x)).

## 2. Franchise d

- Paiement par sinistre : **Y_L = (X − d)+ = max(X − d, 0)** ; **E(Y_L) = ∫_d^∞ S(x) dx**.
- Paiement par paiement : **E(Y_P) = E(X − d | X > d) = E(Y_L) / S(d)**.
- **Exemple 1.1** : exponentielle de moyenne 1 000, d = 500 : E(Y_L) = 1 000 × e^(−0,5) ≈ 606,53 ; E(Y_P) = 1 000 (absence de mémoire).

## 3. Perte maximale couverte u (plafond)

- **Y_L = (min(X, u) − d)+**, **E(Y_L) = ∫_d^u S(x) dx** ; paiement maximal (plafond) L = u − d.
- **Exemple 2.1** : E(min(X, 3 000)) = 1 000 (1 − e^(−3)) ≈ 950,21 ; avec d = 500 : 1 000 (e^(−0,5) − e^(−3)) ≈ 556,74.

## 4. Coassurance c

- Ordre : limiter la perte à u, retirer la franchise, multiplier par c : **Y_L = c (min(X, u) − d)+**, **E(Y_L) = c ∫_d^u S(x) dx**.

## Erreurs fréquentes

- Écrire E((X − d)+) = E(X) − d : le paiement n'est jamais négatif (606,53 et non 500).
- Prendre le plafond de paiement L pour la borne de l'intégrale : la borne est u = d + L.

## Exercices (réponses)

1. **1.1** Perte uniforme sur [0 ; 2 000], d = 500 : E(Y_L) = 562,5 ; P(X > 500) = 0,75 ; E(Y_P) = 750.
2. **2.1** Même perte, d = 500, u = 1 500 : E(Y_L) = 937,5 − 437,5 = 500.
3. **3.1 (QCM)** Exponentielle de moyenne 1 000, d = 500, c = 80 % : 0,8 × 606,53 ≈ 485,22 (réponse B).
4. **3.2 (type examen)** Uniforme sur [0 ; 2 000], d = 500, u = 1 500, c = 90 % : E(Y_L) = 450 ; E(Y_P) = 450 / 0,75 = 600.
5. **Synthèse** Exponentielle de moyenne 1 000, d = 500, u = 3 000, c = 80 % : E(Y_L) = 800 (e^(−0,5) − e^(−3)) ≈ 445,39 ; E(Y_P) = 800 (1 − e^(−2,5)) ≈ 734,33.

Question au public : exponentielle de moyenne 1 000, franchise 1 000 : paiement moyen par paiement = 1 000 (absence de mémoire).

*Actu-Basics · Éveiller par les chiffres.*
