# Fiche-résumé · Parcours probabilités, vidéo 16

**Lois jointes continues, lois marginales et conditionnelles**

Prérequis : vidéo 9 (densité, intégrales), vidéo 11 (couples discrets, marges, indépendance), vidéo 13 (loi et espérance conditionnelles). Actu-Basics Assurance est une entreprise fictive.

## 1. Densité jointe

- **Définition.** f(x, y) ≥ 0, **∬ f(x, y) dy dx = 1**, et **P((X, Y) ∈ A) = ∬_A f(x, y) dy dx**.
- **Méthode** : dessiner la région ; pour x fixé, intégrer en y entre la borne basse et la borne haute de la bande (qui dépendent de x) ; puis intégrer en x.
- **Exemple 1.1** : f = x + y sur [0 ; 1]² : ∫ (x + 1/2) dx = 1, c'est une densité.
- **Exemple 1.2** : P(Y ≤ X) = ∫ (3/2) x² dx = 1/2.
- **Constante** : c = 1 / (intégrale double sans la constante). Pour c (x + 2y) : c = 2/3.

## 2. Lois marginales et indépendance

- **f_X(x) = ∫ f(x, y) dy**, **f_Y(y) = ∫ f(x, y) dx**.
- **Indépendance** ⇔ **f(x, y) = f_X(x) × f_Y(y)** partout ; le support est alors un rectangle.
- **Exemple 2.1** : f = x + y : f_X(x) = x + 1/2, E(X) = 1/3 + 1/4 = 7/12 ; f_X f_Y ≠ f : dépendantes.

## 3. Lois conditionnelles

- **f_{Y|X}(y | x) = f(x, y) / f_X(x)** (si f_X(x) > 0) ; **E(Y | X = x) = ∫ y f_{Y|X}(y | x) dy** ; la loi de l'espérance totale reste vraie.
- **Exemple 3.1** : f = x + y, X = 0,5 : f(y | 0,5) = 0,5 + y ; P(Y ≤ 0,5 | X = 0,5) = 0,375 ; E(Y | X = 0,5) = 7/12.

## Erreurs fréquentes

- Reprendre les bornes du support au lieu de celles de l'événement (P(X + Y ≤ 1) ≠ 1 : la bande s'arrête à y = 1 − x).
- Conclure à l'indépendance parce que la formule se factorise : f = 2 sur le triangle 0 < y < x < 1 donne des variables dépendantes (f_X = 2x, f_Y = 2(1 − y)).

## Exercices (réponses)

1. **1.1 (QCM)** f = c (x + 2y) sur [0 ; 1]² : c = 2/3 (réponse D).
2. **2.1** f = xy sur [0 ; 1] × [0 ; 2] : f_X = 2x, f_Y = y/2, produit = f : indépendantes.
3. **3.1 (type examen)** f = 2 sur 0 < y < x < 1 : f_X(x) = 2x ; Y | X = x uniforme sur [0 ; x], E(Y | X = x) = x/2 ; P(X + Y ≤ 1) = 2 × 1/4 = 1/2.
4. **Synthèse** f = x + y : P(X + Y ≤ 1) = ∫ (1 − x²)/2 dx = 1/2 − 1/6 = 1/3 ; f_X(x) = x + 1/2.

Question au public : P(Y > 1/2) = 1 − (1/8 + 1/4) = 0,625.

*Actu-Basics · Éveiller par les chiffres.*
