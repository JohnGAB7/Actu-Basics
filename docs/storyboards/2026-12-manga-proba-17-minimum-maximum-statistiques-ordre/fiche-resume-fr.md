# Fiche-résumé · Parcours probabilités, vidéo 17

**Minimum, maximum et statistiques d'ordre**

Prérequis : vidéo 7 (loi binomiale), vidéos 9 et 10 (lois exponentielle et uniforme), vidéo 14 (fonction de répartition), vidéo 16 (indépendance). Actu-Basics Assurance est une entreprise fictive.

## 1. Maximum

- X1, …, Xn indépendantes de fonction de répartition F, M = max : **M ≤ x ⇔ tous les Xi ≤ x**, donc **F_M(x) = F(x)^n** et **f_M(x) = n × F(x)^(n−1) × f(x)**.
- **Exemple 1.1** : 3 délais uniformes sur [0 ; 10] : P(M ≤ 8) = 0,8³ = 0,512 ; f_M(x) = 3x²/1000 ; E(M) = 7,5 jours.

## 2. Minimum

- m = min : **m > x ⇔ tous les Xi > x**, donc **P(m > x) = (1 − F(x))^n** et **F_m(x) = 1 − (1 − F(x))^n**.
- **Exponentielles indépendantes** de paramètres λ1, …, λn : **m suit la loi exponentielle de paramètre λ1 + … + λn** (les taux s'additionnent, pas les moyennes).
- **Uniforme sur [0 ; 10], n = 3** : E(min) = 10/4 = 2,5 ; E(max) = 30/4 = 7,5.

## 3. Statistiques d'ordre

- X(1) ≤ X(2) ≤ … ≤ X(n) ; X(1) = min, X(n) = max.
- **X(k) ≤ x ⇔ au moins k valeurs ≤ x** ; le nombre de valeurs ≤ x suit B(n ; F(x)) : **P(X(k) ≤ x) = Σ_{j=k}^{n} C(n, j) × F(x)^j × (1 − F(x))^(n−j)**.
- **Exemple 3.1** : 3 uniformes sur [0 ; 1] : P(X(2) ≤ 0,3) = 3 × 0,09 × 0,7 + 0,027 = 0,216 ; P(X(2) ≤ 0,5) = 0,5. Pour la loi uniforme sur [0 ; 1], E(X(k)) = k/(n + 1) (admis).

## Erreurs fréquentes

- Écrire F^n pour le minimum : F^n est la loi du maximum ; pour le minimum, on multiplie les queues.
- Additionner les moyennes ou en faire la moyenne pour le minimum d'exponentielles : ce sont les taux qui s'additionnent.

## Exercices (réponses)

1. **1.1** 4 uniformes sur [0 ; 1] : P(M > 0,9) = 1 − 0,9⁴ = 0,3439.
2. **2.1 (QCM)** Exponentielles de moyennes 2 et 3 : taux 1/2 + 1/3 = 5/6, moyenne du minimum 6/5 = 1,2 an (réponse C).
3. **2.2** 2 uniformes sur [0 ; 1] : P(m ≤ 0,5) = 1 − 0,25 = 0,75.
4. **3.1 (type examen)** 4 uniformes sur [0 ; 1] : P(X(3) ≤ 0,5) = 4/16 + 1/16 = 5/16 = 0,3125.
5. **Synthèse** 3 exponentielles de moyenne 6 : m suit la loi exponentielle de paramètre 0,5 ; E(m) = 2 ans ; P(m ≤ 1) = 1 − e^(−0,5) ≈ 0,3935 ; E(max) = 6 × (1 + 1/2 + 1/3) = 11 ans.

Question au public : 5 appareils : E(m) = 6/5 = 1,2 an.

*Actu-Basics · Éveiller par les chiffres.*
