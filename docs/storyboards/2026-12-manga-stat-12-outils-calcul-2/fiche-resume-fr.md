# Outils de calcul 2 : droites, puissances, exponentielle et logarithme

Parcours statistique, vidéo 12 · Compétences M0.03 et M1.02 à M1.05 · Prérequis : vidéo 4

## 1. Repère et droites

**Définition.** Une droite non verticale est l'ensemble des points M (x ; y) tels que **y = a × x + b**. La **pente** a est ce que gagne y quand x augmente de 1. L'**ordonnée à l'origine** b est la valeur de y quand x = 0.

**Méthode avec deux points.** a = (y₂ − y₁) ÷ (x₂ − x₁), avec x₁ ≠ x₂, puis b = y₁ − a × x₁. a > 0 : la droite monte. a = 0 : elle est horizontale. a < 0 : elle descend.

**Exemple.** 2 km : 500 F ; 6 km : 1 100 F. a = 600 ÷ 4 = 150, b = 500 − 150 × 2 = 200, donc y = 150 x + 200. Pour 10 km : 1 700 F.

## 2. Puissances, racines, suites, factorielle

| Notion | Définition ou règle | Exemple |
|---|---|---|
| Puissance | aⁿ = a × a × … × a (n facteurs) ; pour a ≠ 0 : a⁰ = 1, a⁻ⁿ = 1 ÷ aⁿ | 2⁻³ = 1/8 |
| Règles | aᵐ × aⁿ = aᵐ⁺ⁿ ; aᵐ ÷ aⁿ = aᵐ⁻ⁿ ; (aᵐ)ⁿ = a puissance (m × n) | 2³ × 2⁴ = 2⁷ |
| Racine (a, b ≥ 0) | √a : le nombre ≥ 0 dont le carré vaut a ; √(a × b) = √a × √b | √50 = 5√2 |
| Suite géométrique | chaque terme = le précédent × q ; uₙ = u₀ × qⁿ | + 20 % par an : q = 1,2 |
| Somme (q ≠ 1) | 1 + q + … + qⁿ = (qⁿ⁺¹ − 1) ÷ (q − 1) | 1 + 3 + 9 + 27 + 81 = 121 |
| Factorielle | n! = 1 × 2 × … × n ; 0! = 1 ; nombre d'ordres de n objets | 3! = 6 |

## 3. Exponentielle et logarithme

- **e** ≈ 2,718 est la limite de (1 + 1/n)ⁿ. Règles : eˣ⁺ʸ = eˣ × eʸ ; e⁰ = 1 ; e⁻ˣ = 1 ÷ eˣ. Toujours eˣ > 0.
- **ln a** (a > 0) est l'unique nombre x tel que eˣ = a. Donc ln 1 = 0 et ln e = 1.
- **ln(a × b) = ln a + ln b** ; ln(a/b) = ln a − ln b ; **ln(aⁿ) = n × ln a** : l'exposant descend.
- **Doubler à 8 % par an** : 1,08ⁿ ≥ 2, donc n ≥ ln 2 ÷ ln 1,08 ≈ 9,01, soit 10 ans.
- **Échelle logarithmique** : si uₙ = u₀ × qⁿ, alors log₁₀ uₙ = n × log₁₀ q + log₁₀ u₀. C'est une droite de pente log₁₀ q.

## Erreurs fréquentes

- Faire une règle de trois quand b ≠ 0 : elle ne marche que si la droite passe par l'origine.
- Écrire √(9 + 16) = 3 + 4 : on additionne d'abord, √25 = 5.
- Écrire ln(2 + 3) = ln 2 + ln 3 : cette somme vaut ln 6.
- Diviser une hausse de 44 % en deux ans par 2 : √1,44 = 1,2, donc 20 % par an.

## Exercices et réponses

1. Droite par A (1 ; 7) et B (4 ; 1) ? **y = −2 x + 9.**
2. Citerne : 900 litres après 2 h, 600 litres après 5 h. Équation, heure où elle est vide ? **y = −100 x + 1 100 ; 11 heures.**
3. 2⁶ × 2⁻² et √50 ? **16 ; 5√2 ≈ 7,07.**
4. 100 000 habitants, + 10 % par an, dans 3 ans ? **133 100.**
5. 1 000 F la première semaine, puis le double chaque semaine : total en 6 semaines ? **63 000 F.**
6. ln 8 est-il ln 2 + ln 6, 3 ln 2 ou ln 2 × ln 4 ? **3 ln 2 ≈ 2,08.**
7. Résoudre 5 e²ˣ = 35. **x = ln 7 ÷ 2 ≈ 0,973.**
8. Type examen. Actu-Basics Assurance (entreprise fictive) : 5 000 clients, + 20 % par an. Concurrent sur une droite : 8 000 l'an 0, 14 000 l'an 4. **Concurrent : y = 1 500 x + 8 000. 20 000 clients atteints à l'an 8 (n ≥ ln 4 ÷ ln 1,2 ≈ 7,60) : environ 21 499 contre 20 000, Actu-Basics passe devant.**
