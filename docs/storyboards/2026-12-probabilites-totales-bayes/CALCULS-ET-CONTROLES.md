# Calculs et contrôles — Probabilités totales et Bayes

**Statut :** recalcul documentaire préliminaire, à faire confirmer lors de la revue éditoriale.

## Exemple principal — page 6

| Usage | Poids | Taux conditionnel | Contribution |
|---|---:|---:|---:|
| Déplacements personnels | 0,40 | 0,05 | 0,020 |
| Livraisons | 0,35 | 0,08 | 0,028 |
| Transport de passagers | 0,25 | 0,12 | 0,030 |
| **Total** | **1,00** | — | **0,078** |

Donc (P(C)=0,078=7,8\,\%).

## Bayes — page 7

[
P(T\mid C)=\frac{0,12\times0,25}{0,078}
=\frac{0,030}{0,078}
=\frac{5}{13}
\approx0,384615=38,46\,\%.
]

## Exemple du dossier signalé — page 8

[
P(F)=0,70\times0,20+0,10\times0,80
=0,14+0,08=0,22.
]

[
P(H\mid F)=\frac{0,70\times0,20}{0,22}
=\frac{0,14}{0,22}
=\frac{7}{11}
\approx63,64\,\%.
]

## Erreurs fréquentes — pages 9 et 10

- Addition simple des taux : (5\%+8\%+12\%=25\%\), incorrect car les groupes n'ont pas le même poids.
- Inversion naïve : (P(T\mid C)=P(C\mid T)\), incorrect en général. Dans l'exemple, les valeurs sont respectivement environ 38,46 % et 12 %.

## Exercice 1 — page 11

[
P(C)=0,05\times0,40+0,02\times0,60
=0,020+0,012=0,032=3,2\,\%.
]

## Exercice 2 — page 12

[
P(C)=0,10\times0,20+0,02\times0,80
=0,020+0,016=0,036.
]

[
P(A\mid C)=\frac{0,020}{0,036}
=\frac{5}{9}
\approx55,56\,\%.
]

## QCM — page 13

[
P(S)=0,08\times0,20+0,03\times0,50+0,01\times0,30
=0,016+0,015+0,003=0,034.
]

[
P(A\mid S)=\frac{0,016}{0,034}
=\frac{8}{17}
\approx47,06\,\%.
]

Réponse attendue : **C (47,06 %)**.

## Bilan provisoire

- Les poids des groupes de l'exemple principal totalisent 1.
- Les contributions de l'exemple principal totalisent 0,078.
- Les autres probabilités globales et postérieures sont cohérentes avec les données annoncées.
- Les résultats finaux sont arrondis à deux décimales en pourcentage.
- À vérifier en revue : notation, cohérence du vocabulaire et lecture vocale des décimales.
- Pour toute partition utilisée dans la formule, vérifier explicitement les conditions de partition et (P(B_i)>0).
