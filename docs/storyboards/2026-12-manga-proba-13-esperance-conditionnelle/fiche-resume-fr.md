# Fiche-résumé · Parcours probabilités, vidéo 13

**Espérance conditionnelle et loi de l'espérance totale**

Prérequis : vidéo 5 (probabilités conditionnelles, probabilités totales, Bayes), vidéo 6 (espérance), vidéo 11 (loi d'un couple, marges). Actu-Basics Assurance est une entreprise fictive.

## 1. Espérance conditionnelle

- **Loi conditionnelle.** Si P(X = x) ≠ 0 : **P(Y = y | X = x) = p(x, y) / P(X = x)** (la ligne divisée par sa marge ; somme 1).
- **Espérance conditionnelle.** **E(Y | X = x) = Σ y × P(Y = y | X = x)**.
- **Exemple 1.1.** Tableau de la vidéo 11 : E(Y | X = 2) = 0,1/0,2 = 0,5 ; E(Y | X = 0) = 0,2/0,5 = 0,4 ; E(Y | X = 1) = 0,1/0,3 = 1/3.
- **E(Y | X) est une variable aléatoire** : valeurs 0,4 ; 1/3 ; 0,5 avec les probabilités de X, 0,5 ; 0,3 ; 0,2.

## 2. Loi de l'espérance totale

- **Théorème (démontré).** Partition B1, …, Bk : **E(X) = Σ P(Bi) × E(X | Bi)** ; deux variables : **E(X) = E(E(X | Y))**.
- **Vérification.** E(E(Y | X)) = 0,5 × 0,4 + 0,3 × 1/3 + 0,2 × 0,5 = 0,4 = E(Y).
- **Exemple 2.1.** Prudents 70 % (0,2 sinistre par an), risqués 30 % (1,5) : E(N) = 0,14 + 0,45 = 0,59.

## Erreurs fréquentes

- Oublier de diviser par la marge : les cases d'une ligne sont des probabilités jointes, pas conditionnelles.
- Faire la moyenne simple des moyennes de groupe : (0,2 + 1,5)/2 = 0,85 est faux ; il faut pondérer (0,59).

## Exercices (réponses)

1. **1.1** Ligne X = 1 : 0,1 ; 0,2 ; 0,1 : marge 0,4 ; loi 0,25 ; 0,5 ; 0,25 ; E(Y | X = 1) = 1.
2. **2.1 (QCM)** Dé puis N pièces : E(piles) = E(N/2) = 3,5/2 = 1,75 (réponse D).
3. **2.2 (type examen)** 60 % à 400 €, 30 % à 2 000 €, 10 % à 15 000 € : coût moyen 240 + 600 + 1 500 = 2 340 € ; part des graves 1 500/2 340 ≈ 0,641.
4. **Synthèse** E(N) = 0,59 sinistre par an ; part des sinistres due aux risqués 0,45/0,59 ≈ 0,763.
5. **Question au public** 40 % de risqués : 0,6 × 0,2 + 0,4 × 1,5 = 0,72.

**À retenir.** La moyenne globale est la moyenne pondérée des moyennes de groupe : E(X) = E(E(X | Y)).
