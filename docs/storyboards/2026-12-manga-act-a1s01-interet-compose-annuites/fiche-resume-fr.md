# Fiche résumé · Parcours actuariel, vidéo 3

**Intérêt composé et annuités certaines** (séance A1 s01)

Prérequis : puissances, fractions, intérêt composé (vidéo 2 « Intérêt simple et intérêt composé »). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. Capitaliser et actualiser

- **Définition.** Au taux annuel effectif i, un capital C vaut C (1 + i)^t à la date t : c'est la **capitalisation**. L'**actualisation** est l'opération inverse, avec le facteur v = 1 / (1 + i) : VA = F v^t.
- **Méthode.** Des sommes de dates différentes ne s'additionnent qu'à une même date : tracer la frise, actualiser chaque flux avec son propre exposant, puis additionner. Contrôle : à taux nul, on retrouve la somme des flux.
- **Exemple 1.1.** 10 000 € dans 5 ans à 4 % : v = 0,961538 ; v^5 = 0,821927 ; VA = **8 219,27 €** (et 8 219,27 × 1,04^5 = 10 000 €).
- **Exemple 1.2.** 1 000 € dans 5 ans et 500 € dans 10 ans à 2,5 % : 883,85 + 390,60 = **1 274,45 €** (et non 1 500 €).

## 2. Taux d'escompte et force d'intérêt

- **Définitions.** d = i / (1 + i) = i v = 1 − v (intérêt payé d'avance) ; δ = ln(1 + i), et (1 + i)^t = e^(δ t). Pour i > 0 : d < δ < i.
- **Exemple 2.1.** i = 2,5 % : v = 0,975610 ; d = 2,4390 % ; δ = 2,4693 %.
- **Exemple 2.2.** Prêt de 1 000 € escompté à 6 % : 60 € retenus, 940 € reçus ; i = d / (1 − d) = 60 / 940 = **6,38 %**.

## 3. Annuités certaines immédiate et due

| Annuité | Dates des paiements de 1 € | Valeur actuelle |
|---|---|---|
| immédiate | 1, 2, …, n (fin de période) | a<sub>n</sub> = (1 − v^n) / i |
| due | 0, 1, …, n − 1 (début de période) | ä<sub>n</sub> = (1 − v^n) / d = (1 + i) a<sub>n</sub> |

- **Démonstration.** S = v + … + v^n ; S − vS = v − v^(n+1) ; comme 1 − v = i v, S = (1 − v^n) / i. À taux nul, a<sub>n</sub> = n.
- **Exemple 3.1.** 3 × 1 000 € en fin d'année à 2,5 % : 975,61 + 951,81 + 928,60 = **2 856,02 €** = 1 000 × 2,856024.
- **Exemple 3.2.** Mêmes paiements en début d'année : 1 000 + 975,61 + 951,81 = **2 927,42 €** = 1,025 × 2 856,02.

## 4. Valeur acquise d'une annuité

- **Définition.** s<sub>n</sub> = ((1 + i)^n − 1) / i = (1 + i)^n a<sub>n</sub> : valeur à la date n des n paiements.
- **Exemple 4.1 (fil rouge).** Marvette verse 1 200 € en fin d'année pendant 35 ans à 3 % : 1,03^35 = 2,813862 ; s<sub>35</sub> = 60,462082 ; **72 554,50 €** pour 42 000 € versés (30 554,50 € d'intérêts).
- **Sensibilité.** Un taux plus haut fait baisser les valeurs actuelles ; les paiements lointains réagissent le plus. Modèle : taux fixe, flux certains, sans risque.

## Erreurs fréquentes

- Additionner des euros de dates différentes (1 000 + 500 = 1 500 €) ou actualiser tous les flux avec le même exposant.
- Confondre taux d'escompte et taux d'intérêt : un escompte de 6 % coûte 6,38 % d'intérêt.
- Utiliser l'annuité immédiate pour des paiements en début de période : écrire d'abord les dates sur une frise.

## Exercices (réponses)

1. VA de 500 € dans 2 ans à 4 % : 500 / 1,0816 = **462,28 €**.
2. Loyer de 900 € en début d'année pendant 5 ans à 3 % : a<sub>5</sub> = 4,579707 ; ä<sub>5</sub> = 4,717098 ; **4 245,39 €**.
3. *Type examen.* Versés 2 000 € (t = 1) et 1 500 € (t = 4), reçus 300 € (t = 2), à 5 % : (a) 1 904,76 + 1 234,05 − 272,11 = **2 866,71 €** ; (b) taux nul : **3 200 €** ; (c) d = **4,76 %**, δ = **4,88 %**.

**À retenir.** Avant toute formule, trace la frise : chaque paiement a sa date, et on n'additionne qu'à une même date. a<sub>n</sub> = (1 − v^n) / i, ä<sub>n</sub> = (1 + i) a<sub>n</sub>, s<sub>n</sub> = ((1 + i)^n − 1) / i.
