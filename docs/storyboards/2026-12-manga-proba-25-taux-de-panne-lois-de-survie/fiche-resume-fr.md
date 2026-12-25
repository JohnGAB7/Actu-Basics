# Fiche-résumé · Parcours probabilités, vidéo 25

**Taux de panne et lois de survie**

Prérequis : vidéos 4 (probabilité conditionnelle), 9 (loi exponentielle, absence de mémoire), 14 (fonction de répartition, survie, F' = f) et 19 (E(T) = aire sous la survie). Règle du lycée : la dérivée de ln(u) est u'/u. Actu-Basics Assurance est une entreprise fictive.

## 1. Le taux de panne

**Définition.** T durée de vie de densité f et de survie S(t) = P(T > t). Taux de panne (taux de hasard, force de mortalité) : h(t) = f(t) / S(t).

**Sens (démontré).** P(t < T ≤ t + D | T > t) = (F(t + D) − F(t)) / S(t). Divisé par D, cela tend vers F'(t)/S(t) = f(t)/S(t) = h(t). Donc, pour un petit délai D, P(panne dans D | T > t) ≈ h(t) × D. Le taux est un risque par unité de temps, pas une probabilité (il peut dépasser 1).

**Survie à partir du taux (démontré).** S' = −f, donc h = −S'/S = −(ln S)'. On intègre de 0 à t avec S(0) = 1 :

S(t) = e^(−H(t)), avec H(t) = ∫₀ᵗ h(u) du (taux cumulé).

Et f(t) = h(t) × S(t).

**Taux constant λ = loi exponentielle.** Exemple λ = 0,02 : S(10) = e^(−0,2) ≈ 0,8187 ; E(T) = ∫ S = 1/0,02 = 50 ans ; médiane ln 2 / 0,02 ≈ 34,66 ans.

## 2. Survie conditionnelle et loi de Weibull

**Théorème (démontré).** P(T > t + s | T > t) = S(t + s) / S(t) = e^(−∫ₜ^(t+s) h(u) du).

Démonstration : {T > t + s} ⊂ {T > t}, puis quotient des exponentielles. Si h = λ est constant, on retrouve e^(−λ × s) = S(s) : absence de mémoire. Dès que le taux varie, l'âge compte.

**Exemples.**

| Taux | Calcul | Résultat |
|---|---|---|
| Paliers : 0,01 avant 10 ans, 0,03 après | S(10) = e^(−0,1) ; P(T > 20 \| T > 10) = e^(−0,3) | 0,9048 ; 0,7408 |
| Linéaire : 0,02 + 0,001 × t | H(10) = 0,2 + 0,05 = 0,25 ; aire de 10 à 20 = 0,2 + 0,15 = 0,35 | S(10) ≈ 0,7788 ; P(T > 20 \| T > 10) ≈ 0,7047 |

**Loi de Weibull** (forme τ > 0, échelle θ > 0) : S(t) = e^(−(t/θ)^τ), H(t) = (t/θ)^τ, h(t) = H'(t) = τ × t^(τ−1) / θ^τ. τ = 1 : exponentielle ; τ > 1 : usure (le taux monte) ; τ < 1 : rodage (le taux baisse).

## Erreurs fréquentes

- P(T ≤ 10) = 0,02 × 10 = 0,20 : faux, le taux s'applique aux seuls survivants ; P(T ≤ 10) = 1 − e^(−0,2) ≈ 0,1813.
- Appliquer l'absence de mémoire avec un taux qui varie : on intègre h entre l'âge atteint et l'âge visé.
- Confondre le taux h(t) et la densité f(t) : h = f / S.

## Exercices (réponses)

| N° | Énoncé | Réponses |
|---:|---|---|
| 1.1 | Taux constant 0,05 : S(4), E(T), médiane | ≈ 0,8187 ; 20 ; ≈ 13,86 |
| 1.2 | S(t) = 1 − t/100 sur [0, 100] | h(t) = 1/(100 − t) ; h(50) = 0,02, h(90) = 0,1 ; E(T) = 50 |
| 2.1 | Taux sans mémoire | taux constant (h = 0,03) |
| 2.2 | Weibull τ = 2, θ = 10 | S(5) ≈ 0,7788 ; h(5) = 0,1 ; P(T > 10 \| T > 5) = e^(−0,75) ≈ 0,4724 |
| Question au public | Taux constant 0,04 : durée de vie moyenne | 1/0,04 = 25 ans |

*Actu-Basics · Éveiller par les chiffres.*
