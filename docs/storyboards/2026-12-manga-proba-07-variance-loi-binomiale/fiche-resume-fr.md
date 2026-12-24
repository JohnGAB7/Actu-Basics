# Fiche-résumé · Parcours probabilités, vidéo 7

**Variance d'une variable aléatoire et loi binomiale**

Prérequis : vidéo 6 (loi, espérance, linéarité), vidéo 2 (combinaisons), vidéo 4 (indépendance), vidéo 5 (arbres). Actu-Basics Assurance est une entreprise fictive.

## 1. Variance et écart-type

- **Définition.** μ = E(X). **V(X) = E[(X − μ)²] = Σ (xi − μ)² pi** ; écart-type **σ(X) = √V(X)**, dans l'unité de X.
- **Exemple 1.1.** Jeu A (0 ou 2) et jeu B (−9 ou 11), une chance sur deux : même espérance 1, mais V(A) = 1, V(B) = 100 ; σ = 1 et 10.
- **Kœnig-Huygens (démontrée).** **V(X) = E(X²) − E(X)²**, avec E(X²) = Σ xi² pi.
- **Exemple 1.2.** Trois pièces : E(X²) = 24/8 = 3 ; V(X) = 3 − 1,5² = 0,75 ; σ ≈ 0,866.
- **Transformation affine.** **V(aX + b) = a² × V(X)**, σ(aX + b) = |a| σ(X).

## 2. Loi binomiale

- **Bernoulli.** Épreuve à deux issues : succès (p), échec (1 − p). Schéma de Bernoulli : n répétitions identiques et indépendantes. Le nombre X de succès suit **B(n, p)**.
- **Théorème.** **P(X = k) = C(n, k) p^k × (1 − p)^(n − k)** pour k = 0, …, n (nombre de chemins × probabilité d'un chemin) ; **E(X) = np**, **V(X) = np(1 − p)**.
- **Exemple 2.1.** Trois tirs au but, p = 0,7 : P(X = 2) = 3 × 0,7² × 0,3 = 0,441.
- **Exemple 2.2.** Loi complète : 0,027 ; 0,189 ; 0,441 ; 0,343 ; E(X) = 2,1 = 3 × 0,7.

## Erreurs fréquentes

- Écrire V(aX + b) = aV(X) + b : la variance n'est pas linéaire ; V(−2X + 5) = 4V(X).
- Oublier le coefficient binomial : 0,7² × 0,3 = 0,147 n'est qu'un chemin ; P(X = 2) = 0,441.
- Appliquer la loi binomiale sans indépendance (tirages sans remise) ou sans nombre d'épreuves fixé.

## Exercices (réponses)

1. **1.1** Dé : E(X²) = 91/6 ; V(X) = 35/12 ≈ 2,917 ; σ ≈ 1,708.
2. **1.2 (type examen)** N : 0 (0,7), 1 (0,2), 2 (0,1) : V(N) = 0,6 − 0,16 = 0,44 ; C = 500N + 100 : V(C) = 110 000, σ(C) ≈ 331,7.
3. **2.1 (QCM)** Binomiale : le nombre de six en 10 lancers (réponse B).
4. **2.2 (type examen)** B(5 ; 0,1) : P(X = 0) = 0,59049 ; P(X = 1) = 0,32805 ; P(X ≥ 2) = 0,08146 ; E = 0,5 ; V = 0,45.
5. **Synthèse** QCM de 10 questions à 4 choix au hasard : X ~ B(10 ; 0,25) ; P(X = 5) = 252 × 0,25⁵ × 0,75⁵ ≈ 0,058 ; E(X) = 2,5 ; σ ≈ 1,37.
6. **Question au public** 20 questions : E = 5 ; σ = √3,75 ≈ 1,94.

**À retenir.** V(X) = E(X²) − E(X)² ; V(aX + b) = a² × V(X) ; binomiale : nombre de chemins × probabilité d'un chemin, E = np, V = np(1 − p).
