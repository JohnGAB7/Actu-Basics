# Fiche-résumé · Parcours actuariel, vidéo 6

**Prêts, amortissement et taux de rendement** (séance A1 s04 d'Actuarial Lab)

Prérequis : facteur v, annuité immédiate a n, valeur acquise s n (vidéo 3 « Intérêt composé et annuités certaines »). Exemples fictifs.

## 1. L'échéance constante

- **Définition (équation de valeur).** Un prêt L, remboursé par n échéances P en fin de période au taux effectif i : L = P a n, donc P = L / a n = L i / (1 − (1 + i)^(−n)). À taux nul seulement, P = L / n.
- **Exemple 1.1.** 10 000 € à 6 % en 5 échéances : a 5 = 4,212364 ; P = **2 373,96 €** (et non 2 000 €).
- **Exemple 1.2.** Intérêts totaux : 5 × 2 373,96 − 10 000 = **1 869,82 €**.

## 2. Tableau d'amortissement et solde restant dû

- **Définitions.** I k = i B k−1 ; capital remboursé P − I k ; B k = B k−1 − (P − I k). Solde après k échéances : prospectif B k = P a (n−k) ; rétrospectif B k = L (1 + i)^k − P s k. Les deux sont égaux.

| Échéance | Intérêts | Capital remboursé | Solde |
|---|---|---|---|
| 1 | 600,00 € | 1 773,96 € | 8 226,04 € |
| 2 | 493,56 € | 1 880,40 € | 6 345,63 € |
| 3 | 380,74 € | 1 993,23 € | 4 352,41 € |
| 4 | 261,14 € | 2 112,82 € | 2 239,59 € |
| 5 | 134,38 € | 2 239,59 € | 0,00 € |

- **Exemple 2.2.** Solde après 2 échéances : 2 373,964 × 2,673012 = 11 236 − 2 373,964 × 2,06 = **6 345,63 €**.

## 3. Amortissement constant

- **Définition.** On rembourse chaque année A = L / n de capital, plus les intérêts du solde : P k = A + i × (solde du début).
- **Exemple 3.1.** 10 000 € à 6 % sur 5 ans, A = 2 000 € : P 1 = **2 600 €**, P 5 = **2 120 €** ; intérêts totaux **1 800 €** (contre 1 869,82 € avec échéances constantes).

## 4. Valeur actuelle nette et taux de rendement interne

- **Définitions.** VAN(j) = Σ C t / (1 + j)^t ; le TRI est un taux j tel que VAN(j) = 0. VAN positive au taux exigé : le projet crée de la valeur.
- **Exemple 4.1.** Flux −1 000, +600, +600 : VAN(10 %) = **41,32 €** ; avec x = 1/(1 + j), 600x² + 600x − 1 000 = 0, x = 0,884437, TRI = **13,0662 %**.

## Erreurs fréquentes

- Calculer les intérêts sur le prêt de départ à chaque échéance (600 € à la 3e échéance au lieu de 380,74 €).
- Diviser le prêt par n (2 000 €) : cela oublie les intérêts.
- Garder une échéance trop arrondie dans le calcul du solde : garder trois décimales.

## Exercices (réponses)

1. 6 000 € à 4 % en 3 échéances : a 3 = 2,775091 ; P = **2 162,09 €**.
2. Projet −2 000, +1 200, +1 200 : VAN(8 %) = **139,92 €** ; flux = 2 × (−1 000 ; 600 ; 600), donc TRI = **13,0662 %**.
3. *Type examen.* 25 000 € à 3,5 %, 12 échéances : (a) a 12 = 9,663334, P = **2 587,10 €** ; (b) B 10 = P a 2 = **4 914,70 €** ; (c) intérêts de la 11e échéance 0,035 × 4 914,70 = **172,01 €** (capital remboursé 2 415,09 €).

**À retenir.** P = L / a n ; I k = i B k−1 ; B k = P a (n−k). Les intérêts se paient toujours sur ce qui reste dû.
