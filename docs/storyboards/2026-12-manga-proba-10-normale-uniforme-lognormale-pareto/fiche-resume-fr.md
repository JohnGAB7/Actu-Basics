# Fiche-résumé · Parcours probabilités, vidéo 10

**Loi normale, loi uniforme, log-normale et Pareto**

Prérequis : vidéo 9 (densité, probabilité = aire, espérance et variance par intégrales), vidéos 6 et 7 (E(aX + b), V(aX + b)), logarithme népérien et exponentielle. Actu-Basics Assurance est une entreprise fictive.

## 1. Loi uniforme

- **Définition.** a < b : X ~ **U([a ; b])** a pour densité **f(x) = 1/(b − a)** sur [a ; b] (0 ailleurs). **P(c ≤ X ≤ d) = (d − c)/(b − a)** : longueur favorable / longueur totale.
- **Exemple 1.1.** Bus toutes les 15 min, attente U([0 ; 15]) : P(X > 10) = 5/15 = 1/3 ≈ 0,333 ; E(X) = 7,5 min.
- **Démonstration.** **E(X) = (a + b)/2**, E(X²) = (a² + ab + b²)/3, **V(X) = (b − a)²/12** ; pour [0 ; 15], V = 225/12 = 18,75.

## 2. Loi normale

- **Définition.** X ~ **N(μ ; σ²)** : densité en cloche f(x) = e^(−(x − μ)²/(2σ²)) / (σ√(2π)), symétrique autour de μ ; **E(X) = μ**, **V(X) = σ²** (admis). Le second paramètre est la **variance**.
- **Centrer-réduire.** **Z = (X − μ)/σ ~ N(0 ; 1)** ; **P(X ≤ x) = Φ((x − μ)/σ)** ; **Φ(−z) = 1 − Φ(z)**.
- **Exemple 2.2.** Tailles N(170 ; 10²) : P(X ≤ 185) = Φ(1,5) = 0,9332 ; P(X > 185) = 0,0668 ; P(160 ≤ X ≤ 180) = 2Φ(1) − 1 = 0,6826.
- **Règle 68-95-99,7.** P(|Z| ≤ 1) ≈ 0,683 ; P(|Z| ≤ 2) ≈ 0,954 ; P(|Z| ≤ 3) ≈ 0,997. À connaître : Φ(1,645) = 0,95 ; Φ(1,96) = 0,975.
- **Quantile.** Taille dépassée par 5 % des élèves : q = 170 + 1,645 × 10 = 186,45 cm.

## 3. Log-normale et Pareto (gros montants)

- **Log-normale.** X > 0 avec **ln X ~ N(μ ; σ²)** : **P(X ≤ x) = Φ((ln x − μ)/σ)** ; **médiane = e^μ** ; **E(X) = e^(μ + σ²/2)** (admis, démontré dans la vidéo 15).
- **Exemple 3.2.** ln X ~ N(7 ; 1) : ln 2 000 ≈ 7,60 ; P(X > 2 000) = 1 − Φ(0,60) = 1 − 0,7257 = 0,2743 ; E(X) = e^7,5 ≈ 1 808 ; médiane e^7 ≈ 1 097.
- **Pareto (forme de l'examen P).** α, θ > 0 : **f(x) = α θ^α / (x + θ)^(α+1)** pour x ≥ 0 ; **P(X > x) = (θ/(x + θ))^α** (démontré) ; **E(X) = θ/(α − 1)** si α > 1 (sinon infinie).
- **Exemple 3.3.** α = 3, θ = 2 000 : P(X > 3 000) = (2/5)³ = 0,064 ; E(X) = 1 000.

## Erreurs fréquentes

- Diviser par la variance : N(170 ; 100) se réduit avec σ = √100 = 10, pas 100.
- Oublier la symétrie : pour une valeur sous la moyenne, Φ(−z) = 1 − Φ(z).
- Prendre e^μ pour l'espérance d'une log-normale : c'est la médiane ; E(X) = e^(μ + σ²/2).

## Exercices (réponses)

1. **1.1** U([2 ; 6]) : P(X > 5) = 1/4 ; P(X = 4) = 0 ; E(X) = 4 ; V(X) = 16/12 = 4/3 ≈ 1,333.
2. **2.1 (QCM)** N(50 ; 16) : σ = 4 ; P(X < 46) = Φ(−1) = 1 − 0,8413 = 0,1587 (réponse B).
3. **2.2 (type examen)** N(1 000 ; 200²) : P(X > 1 300) = 0,0668 ; P(800 à 1 200) = 0,6826 ; montant dépassé à 2,5 % : 1 000 + 1,96 × 200 = 1 392.
4. **3.1 (type examen)** Pareto α = 2, θ = 500 : P(X > 500) = 0,25 ; E(X) = 500 ; médiane 500√2 − 500 ≈ 207.
5. **Synthèse** ln X ~ N(7 ; 1) : P(X > 2 000) ≈ 0,2743 ; E(X) ≈ 1 808 ; médiane ≈ 1 097.
6. **Question au public** Pareto α = 3, θ = 2 000 : montant médian 2 000 (2^(1/3) − 1) ≈ 520.

**À retenir.** Loi normale : on centre, on réduit avec l'écart-type, on lit la table. Les gros sinistres ont des queues lourdes (log-normale, Pareto).
