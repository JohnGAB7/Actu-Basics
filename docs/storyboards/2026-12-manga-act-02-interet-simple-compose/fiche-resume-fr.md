# Fiche-résumé · Parcours actuariel, vidéo 2

**Intérêt simple et intérêt composé : faire grandir une somme**

Prérequis : pourcentages, puissances, logarithme népérien (niveau bac) ; vidéo 1 du parcours. Taux annuel, temps en années. Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. L'intérêt et l'intérêt simple

- **Définition.** L'intérêt est le prix payé pour l'usage d'un capital pendant une durée. Le taux d'intérêt annuel i est l'intérêt d'une année divisé par le capital placé au début de cette année. La valeur acquise A(t) est ce que vaut le capital C après t années.
- **Intérêt simple** : chaque année rapporte le même intérêt C × i, calculé sur le capital de départ seulement. **A(t) = C (1 + i t)**, t pouvant être une fraction d'année. Croissance en ligne droite.
- **Exemple 1.1.** 2 000 € à 5 % pendant 3 ans : 100 € par an ; 1 + 0,05 × 3 = 1,15 ; A(3) = 2 000 × 1,15 = **2 300 €**.
- **Exemple 1.2.** Même prêt sur 9 mois : t = 9/12 = 0,75 ; 1 + 0,05 × 0,75 = 1,0375 ; A = **2 075 €**.

## 2. L'intérêt composé

- **Définition.** L'intérêt de chaque année s'ajoute au capital et rapporte à son tour : chaque année, le capital est multiplié par le facteur d'accumulation (1 + i). **A(t) = C (1 + i)^t**.
- **Exemple 2.1.** 1 000 € à 10 % : 1 100 ; 1 210 ; 1 331 ; 1 464,10 ; **1 610,51 €** = 1 000 × 1,1^5.
- **Exemple 2.2.** Sur 5 ans, intérêt simple 1 500 €, intérêt composé 1 610,51 € : écart de **110,51 €**, les intérêts des intérêts, qui grandit chaque année.
- **Exemple 2.3 (fil rouge).** Les 1 200 € versés par Marvette à 30 ans, placés 35 ans à 3 % : simple 1 200 × 2,05 = 2 460 € ; composé 1,03^35 = 2,8139, A(35) = **3 376,63 €**, environ 917 € de plus.

## 3. Retrouver un taux ou une durée

De A = C (1 + i)^t :

- **taux** : i = (A / C)^(1/t) − 1 ;
- **durée** : t = ln(A / C) / ln(1 + i) (le logarithme fait descendre la puissance : ln(a^t) = t ln a) ;
- **temps de doublement** : t = ln 2 / ln(1 + i), indépendant du capital de départ.
- **Exemple 3.1.** 2 000 € deviennent 2 420 € en 2 ans : A/C = 1,21 ; 1 + i = 1,21^(1/2) = 1,1 ; **i = 10 %**.
- **Exemple 3.2.** À 5 % : t = ln 2 / ln 1,05 = 0,693147 / 0,048790 = **14,21 ans**.

## Erreurs fréquentes

- Mettre des mois à la place de t : 2 000 × (1 + 0,05 × 9) = 2 900 €, absurde. Taux annuel, donc t = 9/12 = 0,75.
- Additionner des pourcentages successifs : 1,1^5 n'est pas 1,5 mais 1,61051 (+61,051 %).
- Diviser la hausse totale par la durée : +20 % en 4 ans ne fait pas 5 % par an composé (1,05^4 = 1,2155) ; i = 1,2^(1/4) − 1 = 4,66 %.

## Exercices (réponses)

1. 1 500 € à 4 % d'intérêt simple, 2 ans et demi : 1 500 × 1,10 = **1 650 €**.
2. 3 000 € à 4 % d'intérêt composé, 3 ans : 1,04^3 = 1,124864 ; **3 374,59 €** (contre 3 360 € à intérêt simple).
3. 1 000 € sur 10 ans : 5 % simple donne 1 500 € ; 4,5 % composé donne **1 552,97 €** : l'offre composée rapporte plus.
4. *Type examen.* 5 000 € deviennent 6 000 € en 4 ans. (a) i = 1,2^(1/4) − 1 = **4,66 %** ; (b) t = ln 2 / (ln 1,2 / 4) = 0,693147 / 0,045580 = **15,21 ans** ; (c) 5 000 × 1,2^(10/4) = **7 887,20 €**.

**À retenir.** A(t) = C (1 + i t) à intérêt simple, A(t) = C (1 + i)^t à intérêt composé : des pourcentages successifs se multiplient, ils ne s'additionnent pas. Question du public : à 4 % composé, en combien d'années une épargne double-t-elle ?
