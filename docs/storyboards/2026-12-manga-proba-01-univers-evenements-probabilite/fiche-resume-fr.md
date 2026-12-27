# Fiche-résumé · Parcours probabilités, vidéo 1

**Expérience aléatoire, univers, événements et définition d'une probabilité**

Prérequis : fractions et pourcentages (Parcours statistique, vidéos 4 et 5). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. Univers et événements

| Mot | Définition | Exemple (un dé) |
|---|---|---|
| Expérience aléatoire | on connaît tous les résultats possibles, pas celui qui sortira | lancer un dé |
| Issue | un résultat possible | 4 |
| Univers Ω | l'ensemble de toutes les issues | Ω = {1, 2, 3, 4, 5, 6} |
| Événement | une partie de l'univers ; réalisé si l'issue obtenue lui appartient | A = « pair » = {2, 4, 6} |
| Certain, impossible | Ω tout entier ; l'ensemble vide ∅ | |

- **Contraire** Ā (« pas A ») : les issues qui ne sont pas dans A. **A ∩ B** : A et B à la fois. **A ∪ B** : A ou B (l'un, l'autre ou les deux). **Incompatibles** : A ∩ B = ∅.
- **Exemple 1.1.** Une pièce : {P ; F}, 2 issues. Un dé : 6 issues. Deux pièces : {PP ; PF ; FP ; FF}, 4 issues (PF et FP sont deux issues différentes).
- **Exemple 1.2.** A = {2, 4, 6}, B = « au moins 4 » = {4, 5, 6} : Ā = {1, 3, 5} ; A ∩ B = {4, 6} ; A ∪ B = {2, 4, 5, 6}.

## 2. Définir une probabilité

- **Définition (univers fini de n issues).** Une loi de probabilité donne à chaque issue ωᵢ un nombre pᵢ ≥ 0, avec p₁ + … + pₙ = 1. Pour un événement A : P(A) = somme des pᵢ des issues de A.
- **Trois lectures.** Symétrie (issues interchangeables, un dé) ; fréquence (part des cas sur de très nombreux essais : f = n_A / n se stabilise près de P(A), 7/10 = 0,7 puis 498/1 000 = 0,498 pour une pièce) ; degré de confiance (la météo).
- **Propriétés.** P(∅) = 0 ; 0 ≤ P(A) ≤ 1 ; si A et B sont incompatibles, P(A ∪ B) = P(A) + P(B) ; **P(Ā) = 1 − P(A)**.
- **Démonstration du contraire.** A ∩ Ā = ∅ et A ∪ Ā = Ω, donc P(A) + P(Ā) = somme de tous les pᵢ = P(Ω) = 1.
- **Exemple 2.2 (dé truqué).** P(6) = 0,25, les 5 autres faces valent p : 5p + 0,25 = 1, p = 0,75/5 = 0,15. P(pair) = 0,15 + 0,15 + 0,25 = 0,55.

## 3. Issues équiprobables

- **Définition.** Les n issues ont la même probabilité. Alors **P(A) = card(A) / card(Ω)** = cas favorables / cas possibles.
- **Démonstration.** n × p = 1 donc p = 1/n ; P(A) = card(A) × 1/n.
- **Exemple 3.1.** Dé équilibré : multiple de 3 = {3, 6}, 2/6 = 1/3 ≈ 0,33 ; nombre premier = {2, 3, 5}, 3/6 = 1/2.
- **Exemple 3.2.** Deux dés : 6 × 6 = 36 couples équiprobables. Double : 6/36 = 1/6 ; pas de double : 1 − 6/36 = 30/36 = 5/6.

## Erreurs fréquentes

- Confondre incompatibles et contraires : {1} et {6} sont incompatibles, mais le contraire de {1} est {2, 3, 4, 5, 6}.
- Juger une probabilité sur un seul cas : 70 % de pluie et un jour sec n'est pas une erreur (environ 3 jours sur 10 sans pluie).
- Appliquer « cas favorables / cas possibles » à des issues non équiprobables : les 11 sommes de deux dés ne se valent pas ; P(somme = 12) = 1/36, pas 1/11.

## Exercices (réponses)

1. **1.1** Roue de 8 secteurs, A « pair », B « multiple de 3 » : Ω = {1, …, 8} ; A = {2, 4, 6, 8} ; B = {3, 6} ; Ā = {1, 3, 5, 7} ; A ∩ B = {6} ; A ∪ B = {2, 3, 4, 6, 8}.
2. **1.2 (type examen)** Deux pièces, A « au moins un pile », B « pareilles » : A = {PP, PF, FP}, B = {PP, FF}, Ā = {FF} ; A ∩ B = {PP} ≠ ∅ : pas incompatibles.
3. **2.1** 500 vols sur 12 500 motos : 500/12 500 = 0,04 = 4 % ; lecture : la fréquence.
4. **2.2 (type examen)** Sinistres 0, 1, 2, 3 de probabilités 0,60 ; 0,25 ; c ; 0,05 : (a) c = 1 − 0,60 − 0,25 − 0,05 = 0,10 ; (b) P(au moins 1) = 1 − 0,60 = 0,40 ; (c) P(au plus 1) = 0,60 + 0,25 = 0,85.
5. **3.1** 5 rouges, 3 bleues, 2 vertes : P(pas rouge) = (3 + 2)/10 = 1/2.
6. **3.2 (type examen)** Deux dés : (a) P(somme = 7) = 6/36 = 1/6 ; (b) P(somme ≥ 10) = (3 + 2 + 1)/36 = 6/36 = 1/6 ; (c) P(somme ≠ 7) = 1 − 1/6 = 5/6 ≈ 83 %.
7. **Question au public** Trois dés : 27 façons d'obtenir 10, 25 d'obtenir 12 (sur 216) : 10 sort plus souvent.

**À retenir.** P(Ā) = 1 − P(A). Avec des issues équiprobables, P(A) = cas favorables / cas possibles ; avant de compter, vérifie que les cas sont équiprobables.
