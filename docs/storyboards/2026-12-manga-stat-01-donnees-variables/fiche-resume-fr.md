# Fiche-résumé · Parcours statistique, vidéo 1

**Décrire une étude : population, échantillon, variables et échelles de mesure**

Prérequis : niveau bac (fraction, pourcentage, moyenne). Actu-Basics Assurance est une entreprise fictive.

## 1. Population, unité, échantillon, variable

| Notion | Définition | Exemple (moto-taxi, Lomé) |
|---|---|---|
| Population | toutes les unités visées par l'étude, effectif N | les 5 000 clients |
| Unité statistique ω | un élément observé de la population | un client |
| Échantillon | partie de la population vraiment observée, effectif n | les 200 interrogés |
| Variable X | à chaque unité, une valeur ou une catégorie | la satisfaction de 1 à 5 |
| Observation X(ω) | la valeur de X pour une unité précise | « 4 » pour Koffi |

- **Taux de sondage** : n/N. Ici, 200/5 000 = 2/50 = 4/100 = 0,04 = 4 %.
- **Population cible** : celle que l'on veut décrire. **Population couverte** : celle que l'on peut atteindre.
- **Erreur de couverture** : l'écart entre la population cible et la population couverte. Exemple : une enquête par application qui exclut les personnes sans smartphone.

## 2. Types de variables et échelles de mesure

- **Qualitative nominale** : catégories sans ordre (ville). **Qualitative ordinale** : catégories ordonnées (satisfaction de 1 à 5).
- **Quantitative discrète** : des valeurs que l'on compte (nombre de sinistres). **Quantitative continue** : toutes les valeurs d'un intervalle (montant, durée).

| Échelle | Ce qui a un sens | Résumés permis |
|---|---|---|
| Nominale | = et ≠ | effectifs, mode |
| Ordinale | en plus, < | médiane, quantiles |
| Intervalle | en plus, les écarts x₁ − x₂ (zéro conventionnel) | moyenne, écart-type |
| Rapport | en plus, les rapports x₁/x₂ (vrai zéro) | « deux fois plus » |

- **Démonstration.** Un changement d'unité affine y = ax + b (a > 0) garde les rapports d'écarts : (y₁ − y₂)/(y₃ − y₄) = (x₁ − x₂)/(x₃ − x₄). Il ne garde pas les rapports : y₁/y₂ ≠ x₁/x₂ dès que b ≠ 0. Exemple : 20 °C / 10 °C = 2, mais en Fahrenheit 68/50 = 1,36, et en kelvins 293,15/283,15 ≈ 1,035.
- **Échelle de rapport** (b = 0) : 300 000 F / 150 000 F = 2 = 457,35 € / 228,67 €. Le rapport ne dépend pas de la devise.
- **Échelle ordinale** : recoder les modalités en gardant l'ordre peut inverser l’ordre des moyennes, pas celui des médianes (avec un nombre impair de réponses, la médiane est une réponse observée).

## 3. Table, clé, granularité, fréquence

- **Table** : une ligne = une unité, une colonne = une variable, une cellule = une observation. **Clé** : la colonne qui identifie chaque ligne sans doublon. **Granularité** : ce que représente une ligne (contrat, sinistre…).
- **Exposition** : la durée de couverture d'un contrat, en années (6 mois = 0,5 contrat-année).
- **Fréquence de sinistres = nombre de sinistres ÷ exposition totale.**
  - Exemple : 1 + 1 + 0,5 + 1 + 0,25 + 0,75 = 4,5 contrats-années, 4 sinistres, donc 4/4,5 = 8/9 ≈ 0,89.

## Erreurs fréquentes

1. Confondre la population (N = 5 000) et l'échantillon (n = 200).
2. Prendre la variable pour l'unité : l'unité est le client, la satisfaction est la variable.
3. Faire la moyenne d'un code nominal (1 = Dakar, 2 = Abidjan…) : on donne les effectifs et le mode.
4. Dire « 20 °C, c'est deux fois plus chaud que 10 °C » : sur une échelle d'intervalle, seuls les écarts ont un sens.
5. Diviser par le nombre de contrats au lieu de l'exposition : 4/6 ≈ 0,67 est faux, 4/4,5 ≈ 0,89 est juste.
6. Confondre la fréquence avec la part de contrats sinistrés (3/6) : ce sont deux granularités différentes.

## À retenir

D'abord : population, unité, granularité, échelle. Ensuite seulement, on calcule.
