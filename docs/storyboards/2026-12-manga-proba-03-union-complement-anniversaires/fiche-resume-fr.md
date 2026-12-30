# Fiche-résumé · Parcours probabilités, vidéo 3

**Formule de l'union, règle du complément et paradoxe des anniversaires**

Prérequis : vidéos 1 et 2 du parcours (contraire, équiprobabilité, listes n^k, arrangements, combinaisons). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. Formule de l'union

- **Formule.** Pour deux événements quelconques : **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)** (l'intersection est comptée deux fois dans la somme). Si A et B sont incompatibles, P(A ∪ B) = P(A) + P(B).
- **Démonstration.** A ∪ B = (A \ B) ∪ B, incompatibles ; et P(A \ B) = P(A) − P(A ∩ B).
- **Trois événements (examen P).** P(A ∪ B ∪ C) = P(A) + P(B) + P(C) − P(A ∩ B) − P(A ∩ C) − P(B ∩ C) + P(A ∩ B ∩ C).
- **Exemple 1.1.** 52 cartes, cœur (13) ou figure (12), 3 cœurs-figures : 13 + 12 − 3 = 22 ; P = 22/52 = 11/26 ≈ 0,42.
- **Exemple 1.2.** Auto 0,60, habitation 0,45, les deux 0,25 : P(au moins une) = 0,80 ; aucune : 0,20.
- **Exemple 1.3.** Santé 0,50, vie 0,40, voyage 0,30 ; paires 0,20, 0,15, 0,10 ; les trois 0,05 : 1,20 − 0,45 + 0,05 = 0,80.

## 2. Règle du complément : « au moins un »

- **Méthode.** P(au moins un) = 1 − P(aucun).
- **Exemple 2.1 (Méré).** Au moins un six en 4 lancers : 1 − 5⁴/6⁴ = 1 − 625/1 296 = 671/1 296 ≈ 0,518.
- **Exemple 2.2.** Au moins un double six en 24 lancers de deux dés : 1 − (35/36)²⁴ ≈ 0,491.

## 3. Paradoxe des anniversaires

- **Modèle.** 365 jours équiprobables (sans le 29 février), dates sans lien : 365^n listes équiprobables ; dates toutes différentes : 365 × 364 × … × (365 − n + 1).
- **Formule.** **P(au moins deux partagent) = 1 − 365 × 364 × … × (365 − n + 1) / 365^n**.
- **Valeurs.** n = 3 : 0,0082 ; n = 10 : 0,117 ; n = 23 : 0,507 ; n = 50 : 0,970.

## Erreurs fréquentes

- Additionner sans retirer l'intersection : 0,60 + 0,45 = 1,05 > 1, impossible.
- « 4 lancers, donc 4/6 » : les événements ne sont pas incompatibles (7 lancers donneraient 7/6).
- Confondre « deux élèves partagent » et « quelqu'un partage mon anniversaire » : avec 23 élèves, 253 paires, mais seulement 1 − (364/365)²² ≈ 0,059 pour ma date.

## Exercices (réponses)

1. **1.1** Dé, pair ou multiple de 3 : 3/6 + 2/6 − 1/6 = 2/3.
2. **1.2 (type examen)** P(A) = 0,7, P(B) = 0,5, P(A ∪ B) = 0,85 : (a) 0,35 ; (b) P(A seulement) = 0,35 ; (c) P(ni A ni B) = 0,15.
3. **2.1** Trois pièces, au moins un pile : 1 − 1/8 = 7/8.
4. **2.2 (type examen)** Code de 3 chiffres : (a) au moins un 7 : 1 − 729/1 000 = 0,271 ; (b) au moins un chiffre répété : 1 − 720/1 000 = 0,28.
5. **3.1** Quatre amis, jours de la semaine : 1 − 840/2 401 ≈ 0,650.
6. **3.2 (type examen)** Cinq amis, mois : (a) 12⁵ = 248 832 ; (b) 95 040 ; (c) 1 − 95 040/248 832 ≈ 0,618.
7. **Synthèse** Classe de 23 : (a) 253 paires ; (b) ≈ 0,507 ; (c) au moins un élève né le même jour que la professeure : 1 − (364/365)²³ ≈ 0,061.
8. **Question au public** Il faut 41 personnes pour dépasser 90 % (0,903).

**À retenir.** P(A ∪ B) = P(A) + P(B) − P(A ∩ B) ; P(au moins un) = 1 − P(aucun). Tu lis « au moins » ? Passe par le contraire.
