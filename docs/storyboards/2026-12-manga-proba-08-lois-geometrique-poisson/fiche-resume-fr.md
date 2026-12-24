# Fiche-résumé · Parcours probabilités, vidéo 8

**Loi géométrique et loi de Poisson**

Prérequis : vidéo 7 (schéma de Bernoulli, loi binomiale, variance), vidéo 3 (complément), vidéo 4 (probabilité conditionnelle), vidéo 2 (factorielle). Actu-Basics Assurance est une entreprise fictive.

## 1. Loi géométrique : le premier succès

- **Définition.** On répète une épreuve de Bernoulli de paramètre p (identique, indépendante) jusqu'au premier succès. Le rang X du premier succès suit **G(p)** : **P(X = k) = (1 − p)^(k − 1) p**, k = 1, 2, 3, …
- **Exemple 1.1.** Premier six : P(X = 3) = (5/6)² × 1/6 = 25/216 ≈ 0,116.
- **Queue (démontrée).** **P(X > k) = (1 − p)^k** (k échecs de suite) ; P(X ≤ k) = 1 − (1 − p)^k tend vers 1. Exemple : P(X > 6) = (5/6)⁶ ≈ 0,335.
- **Théorème.** **E(X) = 1/p**, **V(X) = (1 − p)/p²**. Premier six : E = 6, V = 30, σ ≈ 5,48.
- **Absence de mémoire (démontrée).** **P(X > m + n | X > m) = P(X > n)** : avoir raté ne rapproche pas du succès.
- **Autre convention (examen P).** Y = nombre d'échecs avant le premier succès = X − 1 : P(Y = k) = (1 − p)^k p, k = 0, 1, … ; **E(Y) = (1 − p)/p**, V(Y) = V(X).

## 2. Loi de Poisson : les événements rares

- **Définition.** λ > 0. X suit **P(λ)** si **P(X = k) = e^(−λ) λ^k / k!**, k = 0, 1, 2, … (e ≈ 2,718). λ = nombre moyen d'événements sur la période.
- **Théorème.** **E(X) = V(X) = λ**.
- **Exemple 2.1.** λ = 2 sinistres par jour : P(X = 0) = e^(−2) ≈ 0,135 ; P(X = 1) = P(X = 2) = 2e^(−2) ≈ 0,271 ; P(X ≤ 2) = 5e^(−2) ≈ 0,677 ; P(X ≥ 3) ≈ 0,323.
- **Origine.** B(n, p) avec n grand et p petit est proche de P(np) : B(100 ; 0,02) donne P(X = 2) ≈ 0,273, contre 0,271 pour P(2).
- **Méthode.** Au rythme λ par unité de temps, sur une durée t : **P(λt)**. 2 par jour, c'est 14 par semaine.

## Erreurs fréquentes

- Confondre « rang du premier succès » (E = 1/p) et « nombre d'échecs avant » (E = (1 − p)/p).
- Garder le λ de l'énoncé : 3 appels par heure, aucun appel en 20 minutes : λ = 1, P = e^(−1) ≈ 0,368 (et non e^(−3) ≈ 0,050).
- Oublier un terme dans « au moins » : P(X ≥ 2) = 1 − P(X = 0) − P(X = 1).

## Exercices (réponses)

1. **1.1** Penalties, p = 0,4 : P(X = 3) = 0,144 ; P(X > 3) = 0,216 ; E(X) = 2,5.
2. **1.2 (type examen)** p = 0,1, N = années sans sinistre avant le premier : P(N = 2) = 0,081 ; P(N ≥ 3) = 0,729 ; E(N) = 9 ; V(N) = 90.
3. **2.1 (QCM)** Poisson : nombre de sinistres déclarés en un mois à une grande agence (réponse C).
4. **2.2** P(3) : P(X = 0) ≈ 0,0498 ; P(X = 2) = 4,5e^(−3) ≈ 0,224 ; P(X ≥ 2) = 1 − 4e^(−3) ≈ 0,801.
5. **2.3 (type examen)** 6 appels par heure ; 10 minutes : λ = 1 ; P(X = 2) = e^(−1)/2 ≈ 0,184 ; P(X ≥ 1) ≈ 0,632 ; sur 1 h : σ = √6 ≈ 2,449.
6. **Synthèse** P(0,2) par an : P(au moins un) = 1 − e^(−0,2) ≈ 0,181 ; première année sinistrée : G(0,181), E ≈ 5,52 ans ; aucun sinistre en 5 ans : e^(−1) ≈ 0,368.
7. **Question au public** 0,5 sinistre par an, aucun en deux ans : e^(−1) ≈ 0,368.

**À retenir.** Attendre le premier succès : géométrique, E = 1/p, sans mémoire. Compter les événements rares : Poisson, E = V = λ, λ proportionnel à la durée.
