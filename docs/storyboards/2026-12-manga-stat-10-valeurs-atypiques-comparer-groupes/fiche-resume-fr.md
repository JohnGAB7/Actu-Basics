# Valeurs atypiques et comparaison de groupes

Parcours statistique, vidéo 10 · Compétences S2.09 et S3.01 · Prérequis : vidéos 8 et 9

## 1. Repérer une valeur atypique

**Définition.** Une valeur est atypique si elle est anormalement éloignée des autres. EI = Q₃ − Q₁ ; z = (x − x̄) ÷ σ.

| Règle | x est atypique si | À savoir |
|---|---|---|
| Limites | x < Q₁ − 1,5 × EI ou x > Q₃ + 1,5 × EI | robuste, convient aux petites séries |
| Score z | \|z\| > 3 (parfois 2 ou 2,5 : lire l'énoncé) | seulement si n est assez grand |

**Effet de masque.** Avec l'écart-type divisé par n, \|z\| ≤ √(n − 1). À 10 valeurs, z ne dépasse jamais 3.
**Preuve.** Soit e l'écart de x à la moyenne. La somme des écarts est nulle (vidéo 7) : les n − 1 autres ont pour somme −e et pour moyenne −e ÷ (n − 1). Une moyenne de carrés est au moins le carré de la moyenne, car la variance est positive (vidéo 9) : la somme des autres carrés est au moins (n − 1) × e² ÷ (n − 1)² = e² ÷ (n − 1). Donc n × σ² ≥ e² + e² ÷ (n − 1) = n × e² ÷ (n − 1). On divise par n : σ² ≥ e² ÷ (n − 1), d'où z² = e² ÷ σ² ≤ n − 1.

**Exemple.** 310, 320, 330, 340, 350, 350, 360, 370, 380, 3 500 g : Q₁ = 330, Q₃ = 370, limites 270 et 430, donc 3 500 est atypique. Pourtant z = 2 839 ÷ 946,6 ≈ 2,999 < 3.

## 2. Que faire d'une valeur atypique ?

1. **Erreur prouvée** (saisie, unité, appareil) : corriger, ou retirer si c'est irréparable.
2. **Valeur vraie, même population** : garder, et donner aussi la médiane et l'écart interquartile.
3. **Valeur vraie, autre population** : analyser à part.

Toujours écrire ce qu'on a fait. Dans le doute, donner les résultats avec et sans la valeur.

**Mettre la moyenne à jour.** La somme vaut n × x̄. x remplacé par y : (n × x̄ − x + y) ÷ n = x̄ + (y − x) ÷ n. x retiré : (n × x̄ − x) ÷ (n − 1).
Exemple : 661 + (350 − 3 500) ÷ 10 = 346 g ; la médiane reste à 350 g.

## 3. Comparer des groupes

Même variable, même mesure, même unité, même axe. Quatre questions : centre, dispersion, forme, valeurs atypiques. L'écart entre les médianes se lit face aux écarts interquartiles.

| Délais (jours) | Moyenne | Médiane | Q₁ ; Q₃ | EI | Atypique |
|---|---|---|---|---|---|
| Nord | 15 | 12 | 10 ; 14 | 4 | 47 |
| Sud | 15 | 15 | 12 ; 18 | 6 | aucune |
| Centre | 22 | 22 | 17 ; 27 | 10 | aucune |

## Erreurs fréquentes

- Appliquer « z > 3 » à une petite série.
- Supprimer une valeur parce qu'elle dérange : une valeur vraie est une information.
- Passer du groupe à l'individu : une médiane plus petite ne veut pas dire que chacun est plus rapide.

## Exercices et réponses

1. Appels 2, 3, 3, 4, 5, 6, 14 : 14 est-il atypique ? **Limite haute 10,5 : oui.**
2. Moyenne 50, écart-type 8, seuil 3 : 72 et 20 ? **z = 2,75 : non ; z = −3,75 : oui.**
3. Combien de valeurs au minimum pour que z puisse dépasser 3 ? **11.**
4. Huit valeurs de moyenne 25, 18 saisi 98 : vraie moyenne ? **15.**
5. 20 sinistres de moyenne 60, celui de 440 analysé à part : moyenne des autres ? **40.**
6. Quartiles 4, 6, 8 et 2, 6, 13 : quelle cantine est la plus régulière ? **La première (4 contre 11).**
7. A : Q₁ = 30, Q₃ = 54, maximum 95. B : Q₁ = 42, Q₃ = 58, maximum 84. Atypiques ? **Limites 90 et 82 : les deux.**
8. Type examen. Est : 20, 30, 35, 40, 45, 50, 55, 60, 65, 70, 190, moyenne 60. Ouest : quartiles 45, 60, 75, moyenne 60. 190 est-il atypique ? C'était 80 : qui coûte le plus ? **Limite haute 110 : oui. Moyenne corrigée 50 : l'Ouest coûte 10 de plus, avec la même dispersion (30).**
