# Tableaux croisés, pourcentages conditionnels et paradoxe de Simpson

Parcours statistique, vidéo 11 · Compétences S3.02 et S3.03 · Prérequis : vidéos 5 et 7

## 1. Le tableau croisé

**Définition.** Les mêmes n individus sont rangés selon deux variables. Case (i, j) : effectif de la ligne i et de la colonne j. Marges : totaux des lignes et des colonnes.

| Véhicule | Sinistre | Pas de sinistre | Total |
|---|---|---|---|
| Moto | 24 | 56 | 80 |
| Voiture | 24 | 96 | 120 |
| Total | 48 | 152 | 200 |

**Trois pourcentages pour une même case.** Toujours se demander : parmi qui ?

- En ligne : 24 ÷ 80 = 30 % des motos ont eu un sinistre.
- En colonne : 24 ÷ 48 = 50 % des sinistres viennent des motos.
- Du total : 24 ÷ 200 = 12 % des clients ont une moto et un sinistre.

## 2. Lien et taux total

- **Pas de lien** : mêmes pourcentages en ligne sur toutes les lignes. Chaque case vaut alors total de la ligne × total de la colonne ÷ n (effectif théorique).
  Démonstration : si la même proportion p vaut sur toutes les lignes, case = p × total de la ligne ; en additionnant, total de la colonne = p × n, donc p = total de la colonne ÷ n ; on remplace p.
- **Taux total** = somme des (part du groupe × taux du groupe). Exemple : 0,4 × 30 + 0,6 × 20 = 12 + 12 = 24 %.
  Démonstration : cas favorables d'un groupe = effectif du groupe × taux du groupe ; on additionne et on divise par n ; effectif du groupe ÷ n = part du groupe. Les parts ont pour somme n ÷ n = 1.
- **Effet de structure** : le total peut changer sans qu'aucun taux ne change, si les parts changent.

## 3. Le paradoxe de Simpson

**Définition.** A a un meilleur taux que B dans chaque groupe, mais un moins bon taux au total. La variable qui forme les groupes (variable de confusion) est liée au choix comparé et au résultat.

| Réussite (centres fictifs) | Baobab | Soleil |
|---|---|---|
| Débutants | 40 sur 80 = 50 % | 8 sur 20 = 40 % |
| Avancés | 18 sur 20 = 90 % | 64 sur 80 = 80 % |
| Total | 58 % | 72 % |
| Taux standardisé, moitié-moitié | 70 % | 60 % |

**Pourquoi des droites ?** Avec x = part des avancés : Baobab = 50 × (1 − x) + 90 × x = 50 + 40 × x ; Soleil = 40 × (1 − x) + 80 × x = 40 + 40 × x. L'écart vaut 10 points pour tout x.

**Démonstration.** Avec les mêmes parts w et 1 − w, la différence des totaux est w × (différence du groupe 1) + (1 − w) × (différence du groupe 2) . Les deux différences sont strictement positives, les parts sont positives ou nulles et l'une au moins n'est pas nulle (leur somme vaut 1) : la différence des totaux est strictement positive. L'inversion vient donc toujours de parts différentes.

**Méthode.** Variable fixée avant le choix et qui influence le résultat : comparer dans chaque groupe, ou avec un taux standardisé. Variable qui est une conséquence du choix : ne pas découper selon elle.

**Cas réel.** Berkeley, 1973 : 44 % des 8 442 candidats admis, 35 % des 4 321 candidates. Par département, l'écart disparaît (Bickel, Hammel et O'Connell, Science, 1975).

## Erreurs fréquentes

- Confondre ligne et colonne : « 50 % des sinistres » n'est pas « 50 % des motos ».
- Faire la moyenne simple des taux quand les groupes n'ont pas la même taille.
- Comparer deux totaux sans regarder la composition des groupes.

## Exercices et réponses

1. Cantine : 45 oui et 30 non en seconde, 45 oui et 80 non en terminale ? **60 % ; 36 % ; total 45 %.**
2. 180 clients en ville dont 45 sinistres, 120 au village dont 18 : part de la ville parmi les sinistres ? **45 ÷ 63 = 71,4 %.**
3. Retards : 30 sur 120 le matin, 20 sur 80 le soir ? **25 % et 25 % : pas de lien.**
4. Taux 12 % (jeunes) et 7 % (seniors), part des jeunes de 60 % à 50 % ? **10 % puis 9,5 %.**
5. A meilleur que B dans chaque groupe, mêmes parts : et au total ? **A est meilleur, c'est certain.**
6. Type examen. Nord 45 sur 50 et 60 sur 150, Sud 128 sur 160 et 12 sur 40 ? **Nord 90 %, 40 %, total 52,5 % ; Sud 80 %, 30 %, total 70 % : paradoxe de Simpson. Standardisé moitié-moitié : 65 % contre 55 %.**
