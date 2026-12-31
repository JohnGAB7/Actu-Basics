# Fiche résumé · Parcours actuariel, vidéo 7

**Obligations et courbe des taux** (séance A1 s05)

Prérequis : facteur v et annuité immédiate a<sub>n</sub> (vidéo 3 « Intérêt composé et annuités certaines »). Obligations et courbe fictives.

## 1. Le prix d'une obligation

- **Définition.** Nominal F, coupon c = F q en fin d'année pendant n ans, puis F. Au taux de rendement à l'échéance y : P = Σ c/(1 + y)^t + F/(1 + y)^n = c a<sub>n</sub> + F v^n (annuité et v calculés au taux y).
- **Exemple 1.1.** 1 000 €, coupon 5 %, 5 ans, y = 4 % : a<sub>5</sub> = 4,451822, v⁵ = 0,821927 ; P = 222,59 + 821,93 = **1 044,52 €**.

## 2. Prime, pair et décote

- **Définition.** P − F = (c − F y) a<sub>n</sub> : prime si q > y, pair si q = y, décote si q < y. À flux fixés, le prix baisse quand y monte (courbe décroissante et convexe).
- **Exemple 2.1.** Même obligation : **1 044,52 €** à 4 % (prime), **1 000 €** à 5 % (pair), **957,88 €** à 6 % (décote).
- **Exemple 2.2.** Prime à 4 % : (50 − 40) × 4,451822 = **44,52 €**.

## 3. Courbe des taux spot et taux à terme

- **Définitions.** Le taux spot s<sub>t</sub> actualise un flux unique payé dans t ans : P = Σ C<sub>t</sub> / (1 + s<sub>t</sub>)^t. Taux à terme : 1 + f<sub>t−1,t</sub> = (1 + s<sub>t</sub>)^t / (1 + s<sub>t−1</sub>)^(t−1). Ce sont des taux implicites, pas des prévisions.
- **Exemple 3.1.** 1 000 €, coupon 5 %, 3 ans ; s<sub>1</sub> = 3 %, s<sub>2</sub> = 3,5 %, s<sub>3</sub> = 4 % : 48,54 + 46,68 + 933,45 = **1 028,67 €** ; rendement unique ≈ 3,9677 %.
- **Exemple 3.2.** f<sub>1,2</sub> = 1,071225 / 1,03 − 1 = **4,0024 %** ; f<sub>2,3</sub> = 1,124864 / 1,071225 − 1 = **5,0073 %**.

## 4. Duration et convexité

- **Définitions.** D<sub>Mac</sub> = Σ t VA(C<sub>t</sub>) / P ; D<sub>mod</sub> = D<sub>Mac</sub> / (1 + y) ; ΔP/P ≈ −D<sub>mod</sub> Δy + ½ C (Δy)², choc en décimal.

| t | Flux | VA à 4 % | t × VA |
|---|---|---|---|
| 1 | 50 € | 48,08 € | 48,08 |
| 2 | 50 € | 46,23 € | 92,46 |
| 3 | 50 € | 44,45 € | 133,35 |
| 4 | 50 € | 42,74 € | 170,96 |
| 5 | 1 050 € | 863,02 € | 4 315,12 |
| Total | | 1 044,52 € | 4 759,96 |

- **Exemple 4.2.** D<sub>Mac</sub> = **4,5571** ans ; D<sub>mod</sub> = **4,3818** ; C = **24,4766**. Choc de +1 point : −4,3818 % + 0,1224 % ≈ **−4,26 %** (exact : 1 000 € à 5 %, soit −4,26 %).

## Erreurs fréquentes

- Additionner les flux sans actualiser (1 250 €).
- Prendre la moyenne des taux spot pour le taux à terme (3,25 % au lieu de 4,00 %).
- Entrer un choc d'un point comme 1 au lieu de 0,01 (−438 % !).
- Croire que le rendement à l'échéance est un rendement garanti : défaut, liquidité et réinvestissement des coupons comptent.

## Exercices (réponses)

1. Même obligation à 6 % : 210,62 + 747,26 = **957,88 €**.
2. 1 000 €, coupon 4 %, 4 ans, y = 5 % : décote ; 141,84 + 822,70 = **964,54 €**.
3. s<sub>1</sub> = 2 %, s<sub>2</sub> = 3 % : f<sub>1,2</sub> = 1,0609 / 1,02 − 1 = **4,01 %**.
4. *Type examen.* 1 000 €, coupon 5 %, 5 ans, y = 4 % : (a) **1 044,52 €** ; (b) +0,5 point : −2,1909 % + 0,0306 % ≈ **−2,16 %** (exact −2,1606 %).

**À retenir.** P = c a<sub>n</sub> + F v^n ; quand les taux montent, le prix baisse, et la duration dit de combien.
