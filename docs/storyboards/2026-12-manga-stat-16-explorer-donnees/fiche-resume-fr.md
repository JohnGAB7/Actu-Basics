# Explorer un jeu de données de A à Z

Parcours statistique, vidéo 16 · Compétence S3.09 · Prérequis : vidéos 6 à 14

## 1. La méthode en cinq étapes

**Définitions.** Un **jeu de données** est un tableau : une ligne par individu, une colonne par variable. L'**explorer**, c'est résumer et représenter ces données pour répondre à une question, sans aller au-delà de ce qu'elles permettent de dire.

| Étape | Ce que l'on fait | Dans l'étude des taxis |
|---|---|---|
| 1. Question | L'écrire avant tout calcul ; repérer individus, variables, types, unités | Combien coûte un taxi par an, et de quoi ce coût dépend-il ? |
| 2. Nettoyer | Copies, valeurs impossibles, valeurs manquantes | 14 lignes, une copie retirée, 40 ans corrigé en 4, une ligne incomplète : 12 lignes complètes |
| 3. Décrire | Un graphique, un centre, une dispersion pour chaque variable | x̄ = 120, σ = 55, Me = 135, EI = 100 |
| 4. Relier | Deux variables ensemble, puis chercher la troisième | r ≈ 0,94 et ŷ = 20x + 20 |
| 5. Conclure | Répondre, avec les limites | 20 de plus par année d'âge, entre 1 et 9 ans |

Coûts en milliers de francs CFA. Une correction se justifie toujours en retournant à la source.

## 2. Décrire chaque variable

- **Variable qualitative** : effectifs, pourcentages, diagramme en barres. La moyenne de codes (1, 2, 3) n'a aucun sens.
- **Variable quantitative** : histogramme ou boîte à moustaches, puis centre, dispersion, forme et valeurs atypiques.
- **Forme dissymétrique ou valeur atypique** : préférer la médiane et l'écart interquartile (EI) à la moyenne et à l'écart-type.

**Calculs.** Quartiles des 12 coûts : 12 × 0,25 = 3, donc Q₁ = (55 + 75) ÷ 2 = 65 ; Me = (120 + 150) ÷ 2 = 135 ; Q₃ = (160 + 170) ÷ 2 = 165. Variance : 36 300 ÷ 12 = 3 025, donc σ = √3 025 = 55. Limites : 65 − 1,5 × 100 = −85 et 165 + 1,5 × 100 = 315 : aucun coût atypique.

## 3. Relier deux variables

| Les deux variables | Graphique | Nombres |
|---|---|---|
| deux qualitatives | tableau croisé | pourcentages |
| une de chaque | boîtes côte à côte | Me et EI |
| deux quantitatives | nuage de points | r et la droite |

**Âge et coût.** cov = 1 600 ÷ 12 ≈ 133,3 ; σₓ = √(80 ÷ 12) ≈ 2,58 ; r ≈ 133,3 ÷ (2,58 × 55) ≈ 0,94 ; a = 1 600 ÷ 80 = 20 ; b = 120 − 20 × 5 = 20.

**La route ou l'âge ?** La zone Route coûte 160 en moyenne, la zone Ville 80. Mais ses taxis ont 7 ans en moyenne, contre 3 : la part liée à l'âge est 20 × (7 − 3) = 80. À âge égal, il ne reste aucun écart.

**Démonstration.**

1. Pour chaque individu, le résidu est e = y − (a × x + b), donc y = a × x + b + e.
2. On additionne pour les n individus du groupe : Σy = a × Σx + n × b + Σe (a est en facteur, b apparaît n fois).
3. On divise par n : ȳ = a × x̄ + b + ē.
4. On écrit cette égalité pour les groupes A et B, puis on soustrait : ȳ(B) − ȳ(A) = a × x̄(B) − a × x̄(A) + (b − b) + (ē(B) − ē(A)).
5. Comme b − b = 0, avec a en facteur : **ȳ(B) − ȳ(A) = a × (x̄(B) − x̄(A)) + (ē(B) − ē(A))**, soit écart brut = part liée à x + écart à x égal.

Pour les taxis : ē(Ville) = 80 − (20 × 3 + 20) = 0 et ē(Route) = 160 − (20 × 7 + 20) = 0, donc 80 = 20 × 4 + 0.

## Erreurs fréquentes

- Remplacer une case vide par 0 : 1 440 ÷ 13 ≈ 110,8 au lieu de 1 440 ÷ 12 = 120. Une valeur inconnue n'est pas nulle.
- Prendre deux valeurs égales pour une copie : c'est l'identifiant qui révèle une copie.
- Accuser la zone sans comparer des taxis du même âge.
- Prédire hors des données : à 20 ans, la droite annonce 420, sans aucune observation pour le confirmer.

## Exercices et réponses

1. Client 12 saisi deux fois ; voiture de 12 kg ; deux clients de 30 ans ; 31 février ; gros sinistre réel ? **Retirer la copie ; vérifier à la source la voiture et la date ; garder les deux clients et le gros sinistre.**
2. 22 lignes, moyenne affichée 45, un 50 est une copie et un 0 remplace une case vide : vraie moyenne ? **(990 − 50 − 0) ÷ 20 = 47.**
3. Bidons vendus : 12, 14, 16, 17, 19, 20, 22, 50. Quel centre ? **x̄ = 21,25 ; Me = 18 ; Q₁ = 15, Q₃ = 21, limite 30 : 50 est atypique, on préfère la médiane.**
4. Carburant codé 1, 2, 3, moyenne affichée 1,8 ? **Aucun sens : donner des pourcentages.**
5. Loyer moyen : 90 pour 40 m² (A), 195 pour 70 m² (B), pente commune 3 : écart à surface égale ? **105 − 3 × 30 = 15.**
6. Quelle phrase dans la conclusion ? **« De 1 à 9 ans, un an de plus va avec environ 20 000 F de plus. »**
7. Type examen. Surfaces 1, 2, 3, 3, 4, 5 ha ; sacs 14, 14, 20, 20, 22, 30 ; la parcelle 3 est saisie deux fois ? **Sans la copie : ŷ = 4x + 8 ; 18 sacs pour 2,5 ha ; pas de prédiction à 20 ha, hors des données.**

Données fictives, inventées pour le cours.
