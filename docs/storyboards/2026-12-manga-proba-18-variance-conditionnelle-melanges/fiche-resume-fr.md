# Fiche-résumé · Parcours probabilités, vidéo 18

**Variance conditionnelle et mélanges de lois**

Prérequis : vidéo 7 (variance), vidéo 8 (loi de Poisson), vidéo 13 (espérance conditionnelle, espérance totale). Actu-Basics Assurance est une entreprise fictive.

## 1. Variance conditionnelle

- **V(Y | X = x) = E(Y² | X = x) − E(Y | X = x)²** : la variance de la loi conditionnelle ; avant de connaître X, V(Y | X) est une variable aléatoire.
- **Exemple 1.1** (tableau des vidéos 11 et 13) : V(Y | X = 0) = 0,24 ; V(Y | X = 1) = 2/9 ; V(Y | X = 2) = 0,25.

## 2. Loi de la variance totale

- **V(X) = E(V(X | Y)) + V(E(X | Y))** : dispersion dans les groupes + dispersion entre les groupes (démontrée avec la loi de l'espérance totale).
- **Vérification** : 0,2367 + 0,0033 = 0,24 = V(Y).

## 3. Mélanges de lois

- Groupe i choisi avec la probabilité pi, puis X dans la loi Fi : **F(x) = Σ pi Fi(x)**, **f = Σ pi fi**, **E(X^k) = Σ pi Ei(X^k)** ; **V(X) = E(X²) − E(X)²** (jamais Σ pi Vi).
- **Exemple 3.1** : 80 % exponentielle de moyenne 1 000, 20 % de moyenne 5 000 : E = 1 800 ; E(X²) = 11 600 000 ; V = 8 360 000 ; P(X > 3 000) = 0,8 × e^(−3) + 0,2 × e^(−0,6) ≈ 0,1496.
- **Poisson mélangée** : V(N) = E(L) + V(L) > E(N) : surdispersion.

## Erreurs fréquentes

- Prendre la moyenne des variances pour la variance totale : il manque V(E(X | Y)).
- Confondre un mélange avec une somme pondérée 0,8 X1 + 0,2 X2 : on pondère les probabilités et les moments, pas les variables.

## Exercices (réponses)

1. **2.1** A (60 %) : 100, variance 400 ; B (40 %) : 300, variance 900 : E = 180 ; E(V) = 600 ; V(E) = 9 600 ; V = 10 200.
2. **3.1 (QCM)** Mélange 50/50 de U[0 ; 2] et U[0 ; 4] : P(X ≤ 1) = 0,25 + 0,125 = 0,375 (réponse B).
3. **3.2 (type examen)** N | L Poisson(L), L uniforme sur [0 ; 2] : E(N) = 1 ; V(N) = 1 + 4/12 = 4/3.
4. **Synthèse** Prudents 70 % Poisson(0,2), risqués 30 % Poisson(1,5) : E(N) = 0,59 ; E(V) = 0,59 ; V(E) = 0,703 − 0,3481 = 0,3549 ; V(N) = 0,9449 > 0,59 : pas une loi de Poisson (surdispersion).

Question au public : même moyenne 0,59 pour tous : V(N) = 0,59 (loi de Poisson).

*Actu-Basics · Éveiller par les chiffres.*
