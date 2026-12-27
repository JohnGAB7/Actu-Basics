# Fiche-résumé · Parcours actuariel, vidéo 8

**Probabilités conditionnelles et formule de Bayes** (séance A2 s01 d'Actuarial Lab)

Prérequis : événements, contraire, intersection et pourcentages (vidéo 1 du Parcours probabilités). Portefeuilles fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. La probabilité conditionnelle

- **Définition.** Pour P(B) > 0 : P(A | B) = P(A ∩ B) / P(B). Règle du produit : P(A ∩ B) = P(A | B) P(B). Le dénominateur est toujours la condition.
- **Exemple 1.1.** 1 000 contrats : 200 jeunes (30 sinistres), 800 autres (40 sinistres), 70 sinistres au total.

| Conducteurs | Sinistre | Sans sinistre | Total |
|---|---|---|---|
| Jeunes | 30 | 170 | 200 |
| Autres | 40 | 760 | 800 |
| Total | 70 | 930 | 1 000 |

- **Exemple 1.2.** P(S | J) = 0,03 / 0,20 = **0,15** ; P(J | S) = 0,03 / 0,07 = **0,4286**. Même cellule, pas le même dénominateur.

## 2. Indépendance et au moins un sinistre

- **Définitions.** A et B indépendants : P(A ∩ B) = P(A) P(B), soit P(A | B) = P(A). Incompatibles : P(A ∩ B) = 0. Deux événements incompatibles de probabilités non nulles ne sont jamais indépendants.
- **Exemple 2.1.** 10 contrats indépendants à 5 % : P(aucun) = 0,95¹⁰ = 0,598737 ; P(au moins un) = **0,4013** (et non 50 %).

## 3. Les probabilités totales

- **Définition.** Pour une partition B 1, …, B k : P(A) = Σ P(A | B j) P(B j). Le taux global est une moyenne des taux de classe pondérée par leurs poids.
- **Exemple 3.1.** P(S) = 0,15 × 0,20 + 0,05 × 0,80 = 0,03 + 0,04 = **0,07**.

## 4. La formule de Bayes

- **Définition.** P(B j | A) = P(A | B j) P(B j) / Σ P(A | B l) P(B l). P(B j) : probabilité a priori ; P(B j | A) : probabilité a posteriori.
- **Démonstration.** P(A ∩ B j) = P(B j | A) P(A) = P(A | B j) P(B j), puis on divise par P(A).
- **Exemple 4.1 (arbre).** Feuilles sinistre : 0,20 × 0,15 = 0,03 et 0,80 × 0,05 = 0,04 ; P(S) = 0,07 ; P(J | S) = 0,03 / 0,07 = **0,4286**.

## Erreurs fréquentes

- Diviser par la mauvaise marge : P(J | S) n'est pas 0,03 / 0,20.
- Additionner les probabilités pour « au moins un » (10 × 5 % = 50 % ; avec 30 contrats, 150 % !).
- Faire la moyenne simple des taux de classe (10 % au lieu de 7 %).
- L'erreur du procureur : confondre P(S | J) = 15 % et P(J | S) = 42,86 %.

## Exercices (réponses)

1. P(A ∩ B) = 0,12 et P(B) = 0,30 : P(A | B) = **0,40**.
2. 25 contrats indépendants à 2 % : 1 − 0,98²⁵ = 1 − 0,603465 = **0,3965** (25 × 2 % = 50 % n'est qu'une borne).
3. Classe X : 10 % des contrats, taux 12 % ; autres : 90 %, taux 4 % : P(S) = 0,012 + 0,036 = **0,048**.
4. Même portefeuille : P(X | S) = 0,012 / 0,048 = **0,25**.
5. *Type examen.* Classes 50 %, 30 %, 20 % ; taux 4 %, 10 %, 20 % : feuilles 0,02 ; 0,03 ; 0,04 ; P(S) = 0,09 ; P(B3 | S) = 0,04 / 0,09 = **0,4444** (les deux autres : 22,22 % et 33,33 %).

**À retenir.** Retourner une condition demande Bayes : le taux d'une classe et sa taille comptent tous les deux.
