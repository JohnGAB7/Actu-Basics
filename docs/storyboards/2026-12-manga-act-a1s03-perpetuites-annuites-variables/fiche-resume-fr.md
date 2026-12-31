# Fiche résumé · Parcours actuariel, vidéo 5

**Perpétuités et annuités variables** (séance A1 s03)

Prérequis : facteur v, annuités immédiate et due (vidéo 3 « Intérêt composé et annuités certaines »). Exemples fictifs.

## 1. Perpétuités

- **Définitions.** Une perpétuité immédiate verse 1 à la fin de chaque année, pour toujours : a<sub>∞</sub> = 1 / i (limite de a<sub>n</sub> = (1 − v^n)/i, car v^n tend vers 0). Une perpétuité due verse dès aujourd'hui : ä<sub>∞</sub> = 1 / d = 1 + 1 / i.
- **Exemple 1.1.** Bourse de 10 000 € par an, pour toujours, à 5 % : 10 000 / 0,05 = **200 000 €** (après 50 ans, on n'a cumulé que 182 559,25 €).
- **Exemple 1.2.** Première bourse versée aujourd'hui : 10 000 × (1 + 1/0,05) = **210 000 €**.
- **Intuition.** Le capital C = 1/i rapporte exactement i × C = 1 chaque année, sans jamais être entamé.

## 2. Annuités arithmétiques

- **Définitions.** (Ia)<sub>n</sub> verse 1, 2, …, n aux dates 1 à n ; (Da)<sub>n</sub> verse n, n − 1, …, 1.
  (Ia)<sub>n</sub> = (ä<sub>n</sub> − n v^n) / i ; (Da)<sub>n</sub> = (n − a<sub>n</sub>) / i ; contrôle : (Ia)<sub>n</sub> + (Da)<sub>n</sub> = (n + 1) a<sub>n</sub>.
- **Exemple 2.1.** 1 000, 2 000, 3 000, 4 000 € à 5 % : 952,38 + 1 814,06 + 2 591,51 + 3 290,81 = **8 648,76 €** = 1 000 (Ia)<sub>4</sub>.
- **Exemple 2.2.** À 5 % sur 10 ans : ä<sub>10</sub> = 8,107822 ; 10 v¹⁰ = 6,139133 ; (Ia)<sub>10</sub> = **39,37378**.
- **Exemple 2.3.** a<sub>10</sub> = 7,721735 ; (Da)<sub>10</sub> = **45,56530** ; 39,37378 + 45,56530 = 84,93908 = 11 × a<sub>10</sub>.

## 3. Annuités géométriques et perpétuité croissante

- **Définition.** Paiements 1, (1 + g), (1 + g)², … aux dates 1 à n : VA = [1 − ((1 + g)/(1 + i))^n] / (i − g). Pour toujours, si g < i : VA<sub>∞</sub> = 1 / (i − g).
- **Exemple 3.1.** Rente indexée de 1 000 € (+ 2 % par an) pendant 10 ans à 5 % : (1,02/1,05)¹⁰ = 0,748357 ; VA = **8 388,11 €** (sans indexation : 7 721,73 €).
- **Exemple 3.2.** 1 000 € croissant de 3 % par an, pour toujours, à 5 % : 1 000 / 0,02 = **50 000 €**.

## Erreurs fréquentes

- Oublier le premier paiement d'une perpétuité due : 1/d = 1 + 1/i, pas 1/i.
- Utiliser 1/(i − g) quand g ≥ i : à 2,5 % avec g = 3 %, on trouverait −200 000 €, absurde ; la valeur est infinie, la formule ne s'applique pas.
- Confondre (Ia)<sub>n</sub> (paiements croissants) et (Da)<sub>n</sub> (paiements décroissants).

## Exercices (réponses)

1. Capital pour 2 400 € par an pour toujours, dès l'an prochain, à 4 % : 2 400 / 0,04 = **60 000 €** (contrôle 60 000 × 0,04 = 2 400).
2. À 3 %, paiements 1, 2, …, 8 : (Ia)<sub>8</sub> = (7,230283 − 6,315274) / 0,03 = **30,5003**.
3. *Type examen.* 1 000 € dans un an puis + 3 % par an pour toujours : (a) à 5 % **50 000 €** ; (b) à 2,5 % : g > i, valeur infinie, formule hors domaine ; (c) sans croissance, à 5 % : **20 000 €**.

**À retenir.** a<sub>∞</sub> = 1/i ; ä<sub>∞</sub> = 1 + 1/i ; VA<sub>∞</sub> = 1/(i − g), seulement si g < i.
