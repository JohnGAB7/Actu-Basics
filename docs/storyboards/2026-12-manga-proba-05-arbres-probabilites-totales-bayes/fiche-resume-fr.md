# Fiche-résumé · Parcours probabilités, vidéo 5

**Arbres, probabilités totales et formule de Bayes**

Prérequis : vidéos 1 à 4 du parcours (probabilité conditionnelle, probabilités composées). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs. Cette vidéo est la référence Bayes consolidée (DEC-038).

## 1. Arbres pondérés

- **Règles.** (1) Les branches issues d'un même nœud ont une somme égale à 1. (2) Au second niveau, ce sont des probabilités conditionnelles. (3) Probabilité d'un chemin = produit de ses branches : **P(B ∩ R) = P(B) × P(R | B)**.
- **Exemple 1.1.** Bus 0,7 / taxi 0,3 ; retard 0,2 en bus, 0,1 en taxi : P(B ∩ R) = 0,14 ; P(T ∩ R) = 0,03 ; P(R) = 0,17.

## 2. Formule des probabilités totales

- **Partition.** B1, …, Bn de probabilités non nulles, incompatibles deux à deux, de réunion Ω (exemple : B et B̄).
- **Théorème.** **P(A) = P(B1) × P(A | B1) + … + P(Bn) × P(A | Bn)** : somme des chemins qui mènent à A.
- **Démonstration.** A = (A ∩ B1) ∪ … ∪ (A ∩ Bn), morceaux incompatibles ; puis probabilités composées.
- **Exemple 2.1.** Usages 0,40 / 0,35 / 0,25 ; sinistre 0,05 / 0,08 / 0,12 : P(S) = 0,02 + 0,028 + 0,03 = 0,078.

## 3. Formule de Bayes

- **Théorème.** Si P(A) ≠ 0 : **P(Bk | A) = P(Bk) × P(A | Bk) / P(A)**, avec P(A) donné par les probabilités totales : un chemin divisé par tous les chemins vers A.
- **Démonstration.** Définition de P(Bk | A), puis probabilités composées au numérateur et probabilités totales au dénominateur.
- **Exemple 3.1.** P(passagers | sinistre) = 0,03 / 0,078 = 5/13 ≈ 0,385 (contre 0,25 avant le sinistre).
- **Exemple 3.2.** Dossiers : H 0,2, N 0,8 ; signalés 70 % des H, 10 % des N : P(F) = 0,22 ; P(H | F) = 0,14 / 0,22 = 7/11 ≈ 0,636.

## Erreurs fréquentes

- Lire le nombre d'une branche du second niveau comme la probabilité du chemin : 0,2 = P(R | B), mais P(B ∩ R) = 0,14.
- Additionner les taux sans les pondérer : 5 % + 8 % + 12 % = 25 % au lieu de 7,8 %.
- Inverser la condition : P(S | T) = 0,12 mais P(T | S) ≈ 0,385.

## Exercices (réponses)

1. **1.1** Sac 5 rouges et 3 vertes, deux tirages sans remise : (a) deux vertes 3/28 ≈ 0,107 ; (b) une de chaque 15/28 ≈ 0,536.
2. **2.1** Groupes 40 % / 60 %, taux 5 % / 2 % : P(S) = 0,032.
3. **2.2 (type examen)** Mangues A 50 %, B 30 %, C 20 % ; abîmées 0,1 / 0,2 / 0,3 : (a) 0,17 ; (b) 0,83.
4. **3.1** A 20 % (taux 10 %), B 80 % (taux 2 %) : P(S) = 0,036 ; P(A | S) = 5/9 ≈ 0,556.
5. **3.2 (QCM type examen P)** Groupes 20/50/30 %, taux 8/3/1 % : P(S) = 0,034 ; P(A | S) = 8/17 ≈ 0,471 (réponse D).
6. **Synthèse** Maladie 1 %, test positif 95 % des malades et 5 % des sains : (a) P(+) = 0,059 ; (b) P(M | +) ≈ 0,161 ; (c) sur 10 000 personnes, 95 malades positifs contre 495 sains positifs.
7. **Question au public** Second test positif (indépendant) : départ 0,161 → P(M | ++) ≈ 0,785.

**À retenir.** P(A) = Σ P(Bi) × P(A | Bi) ; P(Bk | A) = P(Bk) × P(A | Bk) / P(A). Bayes : un chemin divisé par tous les chemins.
