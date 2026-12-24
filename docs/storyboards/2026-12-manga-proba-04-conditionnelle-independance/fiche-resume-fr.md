# Fiche-résumé · Parcours probabilités, vidéo 4

**Probabilité conditionnelle et indépendance**

Prérequis : vidéos 1 à 3 du parcours (événements, intersection, contraire, dénombrement, formule de l'union). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. Probabilité conditionnelle

- **Définition.** Si P(B) ≠ 0 : **P(A | B) = P(A ∩ B) / P(B)**. B devient le nouvel univers.
- **Cas équiprobable (démonstration).** P(A | B) = card(A ∩ B) / card(B) : on compte dans B seulement.
- **Exemple.** Dé : P(6 | pair) = (1/6) / (1/2) = 1/3.
- **Exemple 1.1 (tableau croisé).** 1 000 conducteurs : 200 jeunes dont 40 accidentés, 800 autres dont 60. P(accident | jeune) = 40/200 = 0,2 ; P(accident) = 100/1 000 = 0,1.
- **Probabilités composées.** **P(A ∩ B) = P(B) × P(A | B)**, à lire dans l'ordre du temps.
- **Exemple 1.2.** Sac de 5 rouges et 3 vertes, deux tirages sans remise : 5/8 × 4/7 = 20/56 = 5/14 ≈ 0,357 (même résultat qu'avec les combinaisons de la vidéo 2).

## 2. Indépendance

- **Définition.** A et B sont indépendants si **P(A ∩ B) = P(A) × P(B)** ; si P(B) ≠ 0, c'est équivalent à P(A | B) = P(A) : savoir B ne change pas les chances de A.
- **Exemple 2.1.** Dé : A = pair, B = {1, 2} : 1/6 = 1/2 × 1/3, indépendants. C = {1, 2, 3} : 1/6 ≠ 1/4, dépendants.
- **Exemple 2.2.** 1 000 clients : 80 nés en mars dont 8 accidentés ; 100 accidents en tout. P(accident | mars) = 0,1 = P(accident) : indépendants.
- **Contraires (démonstration).** Si A et B sont indépendants, Ā et B le sont : P(Ā ∩ B) = P(B) − P(A) × P(B) = (1 − P(A)) × P(B). De même Ā et B̄.
- **Plusieurs épreuves indépendantes.** P(A₁ ∩ … ∩ Aₙ) = P(A₁) × … × P(Aₙ). Exemple : aucun six en 4 lancers, (5/6)⁴.

## Erreurs fréquentes

- Inverser la condition : P(accident | jeune) = 0,2 mais P(jeune | accident) = 40/100 = 0,4.
- Confondre incompatibles et indépendants : deux événements incompatibles de probabilités non nulles sont toujours dépendants (P(A ∩ B) = 0 ≠ P(A) × P(B)).
- Deviner l'indépendance « à l'œil » au lieu de la calculer.

## Exercices (réponses)

1. **1.1** Dé, au moins 5 sachant impair : 1/3.
2. **1.2 (type examen)** 30 % de fumeurs, P(sinistre | fumeur) = 0,2, P(sinistre) = 0,12 : (a) 0,06 ; (b) P(fumeur | sinistre) = 0,5.
3. **2.1** P(A) = 0,4, P(B) = 0,5, indépendants : P(A ∩ B) = 0,2 ; P(A ∪ B) = 0,7.
4. **2.2 (type examen)** Trois clients indépendants, p = 0,1 : (a) 0,9³ = 0,729 ; (b) 0,271 ; (c) 3 × 0,1 × 0,9² = 0,243.
5. **Synthèse** Sport 0,40, maths 0,25, les deux 0,10 : (a) P(maths | sport) = 0,25 ; (b) 0,40 × 0,25 = 0,10 : indépendants ; (c) P(sport ou maths) = 0,55.
6. **Question au public** Deux pièces, A = 1re pile, B = 2e pile, C = les deux pareilles : indépendants deux à deux (chaque paire : 1/4 = 1/2 × 1/2), mais pas mutuellement (P(A ∩ B ∩ C) = 1/4 ≠ 1/8).

**À retenir.** P(A | B) = P(A ∩ B) / P(B) ; indépendants ⇔ P(A ∩ B) = P(A) × P(B). Après la barre, le nouvel univers : on ne l'échange jamais.
