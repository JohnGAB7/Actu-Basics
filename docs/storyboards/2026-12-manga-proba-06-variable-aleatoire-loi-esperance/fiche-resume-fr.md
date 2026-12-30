# Fiche-résumé · Parcours probabilités, vidéo 6

**Variable aléatoire, loi de probabilité et espérance**

Prérequis : vidéos 1 à 5 du parcours. Montants en francs (F), fictifs. Actu-Basics Assurance est une entreprise fictive.

## 1. Variable aléatoire et loi de probabilité

- **Variable aléatoire.** Une fonction X : Ω → ℝ qui associe un nombre réel à chaque issue. Discrète : un nombre fini de valeurs x1, …, xn.
- **Loi de probabilité.** pi = P(X = xi) pour chaque valeur, avec 0 ≤ pi ≤ 1 et **p1 + … + pn = 1** (les événements X = xi forment une partition).
- **Exemple 1.1.** Trois pièces, X = nombre de piles : 1/8, 3/8, 3/8, 1/8 pour 0, 1, 2, 3.
- **Exemple 1.2.** Jeu de dé (6 : +5 F ; 4 ou 5 : 0 ; 1, 2, 3 : −2 F) : P(G = −2) = 1/2, P(G = 0) = 1/3, P(G = 5) = 1/6.

## 2. Espérance

- **Définition.** **E(X) = x1 p1 + … + xn pn = Σ xi × pi** : moyenne des valeurs pondérée par leurs probabilités ; moyenne des résultats sur un grand nombre d'essais ; point d'équilibre du diagramme en bâtons.
- **Exemple 2.1.** Trois pièces : E(X) = 12/8 = 1,5.
- **Exemple 2.2.** Jeu de dé : E(G) = −1 + 0 + 5/6 = −1/6 ≈ −0,17 F : jeu défavorable au joueur.
- **Linéarité (démontrée).** **E(aX + b) = a × E(X) + b**, car Σ (a xi + b) pi = a Σ xi × pi + b Σ pi et Σ pi = 1.

## Erreurs fréquentes

- Donner la même probabilité à chaque valeur de X : avec deux pièces, P(X = 1) = 2/4, pas 1/3. On compte les issues, pas les valeurs.
- Croire que E(X) doit être une valeur possible : E(X) = 1,5 pile est une moyenne.
- Oublier de vérifier que la somme des probabilités vaut 1.

## Exercices (réponses)

1. **1.1** Urne 2 rouges, 3 bleues, 2 boules à la fois : P(X = 0) = 3/10, P(X = 1) = 6/10, P(X = 2) = 1/10.
2. **1.2 (type examen)** Probabilités 0,1 ; 0,3 ; a ; 0,2 : (a) a = 0,4 ; (b) P(X ≥ 2) = 0,6 ; (c) P(X = 1 | X ≥ 1) = 0,3/0,9 = 1/3.
3. **2.1** Dé : E(X) = 3,5 ; E(10X − 5) = 30.
4. **2.2 (type examen)** N : 0 (0,7), 1 (0,2), 2 (0,1) : E(N) = 0,4 ; C = 500N + 100 : E(C) = 300 F.
5. **2.3 (QCM type examen P)** P(X = x) proportionnelle à x pour 1, 2, 3 : c = 1/6, E(X) = 14/6 = 7/3 ≈ 2,33 (réponse B).
6. **Synthèse** Sinistre 0 F (0,90), 1 000 F (0,08), 5 000 F (0,02) : loi correcte ; prime pure E(X) = 180 F ; avec 30 F de frais, E(X + 30) = 210 F.
7. **Question au public** Mise 1 F, gain 10 F si double six : E(gain net) = 10/36 − 1 ≈ −0,72 F, jeu défavorable.

**À retenir.** E(X) = Σ xi × pi ; E(aX + b) = a × E(X) + b. L'espérance, c'est la moyenne du hasard.
