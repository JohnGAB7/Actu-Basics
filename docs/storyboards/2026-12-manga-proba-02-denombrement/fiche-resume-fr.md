# Fiche-résumé · Parcours probabilités, vidéo 2

**Dénombrer : principe multiplicatif, arrangements et combinaisons**

Prérequis : vidéo 1 du parcours (univers, équiprobabilité, règle du contraire). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. Le principe multiplicatif

- **Définition.** k choix successifs ; le 1er a n1 possibilités, puis, quel que soit ce choix, le 2e en a n2, etc. Nombre total : **N = n1 × n2 × … × nk**. « Puis » se traduit par « fois » ; dans un arbre, le nombre de chemins se multiplie à chaque étape.
- **Principe additif.** Des cas qui s'excluent (« ou ») s'additionnent.
- **Listes avec répétition.** k éléments choisis parmi n, répétition permise : **n^k**.
- **Exemple 1.1.** 3 moyens de transport puis 2 rues : 3 × 2 = 6 trajets.
- **Exemple 1.2.** 2 entrées, 3 plats, 2 desserts : 2 × 3 × 2 = 12 menus.
- **Exemple 1.3.** Cadenas à 3 chiffres : 10³ = 1 000 codes ; P(bon code au 1er essai) = 1/1 000.

## 2. Factorielle, permutations, arrangements

- **Factorielle.** n! = n × (n − 1) × … × 2 × 1 ; 0! = 1. Exemple : 5! = 120 ; 10! = 3 628 800.
- **Permutations.** n objets distincts se rangent de **n!** façons.
- **Arrangements** (ordre, sans répétition) : **A(n, k) = n × (n − 1) × … × (n − k + 1) = n! / (n − k)!** (en anglais : P(n, k)).
- **Démonstration.** On multiplie et divise par (n − k)! : le numérateur devient n!.
- **Exemple 2.1.** Podium de 3 parmi 8 coureurs : 8 × 7 × 6 = 336 = 8!/5! = 40 320/120.
- **Exemple 2.3.** 4 amis sur 4 chaises : 4! = 24 placements ; Lina et Cubo côte à côte : 3! × 2 = 12 ; P = 1/2.

## 3. Combinaisons

- **Définition.** Partie à k éléments d'un ensemble à n éléments (sans ordre, sans répétition) : **C(n, k) = n! / (k! (n − k)!)**, lu « k parmi n ».
- **Démonstration.** On compte les listes ordonnées A(n, k), puis chaque groupe apparaît k! fois : C(n, k) = A(n, k) / k!. Exemple : 3 dossiers parmi 5 : 60 / 6 = 10.
- **Propriétés.** C(n, 0) = C(n, n) = 1 ; C(n, 1) = n ; C(n, k) = C(n, n − k).
- **Exemple 3.1.** 3 délégués parmi 10 : 720 / 6 = 120 (contre 720 bureaux avec postes).
- **Exemple 3.2.** Sac de 5 rouges et 3 vertes, 2 billes tirées ensemble : C(5, 2) / C(8, 2) = 10/28 = 5/14 ≈ 0,357.

## Méthode : quelle formule ?

| Situation | Ordre ? | Répétition ? | Nombre |
|---|---|---|---|
| Code de cadenas | oui | oui | n^k |
| Podium | oui | non | n!/(n − k)! |
| Groupe, comité | non | non | n!/(k!(n − k)!) |

## Erreurs fréquentes

- Multiplier des cas qui s'excluent : riz (3 sauces) **ou** pâtes (2 sauces) = 3 + 2 = 5 plats, pas 6.
- Oublier qu'il n'y a pas de répétition : codes à 3 chiffres différents = 10 × 9 × 8 = 720, pas 1 000.
- Compter l'ordre dans un groupe : comité de 3 parmi 10 = 120, pas 720. Test : si j'échange deux éléments, le résultat change-t-il ?

## Exercices (réponses)

1. **1.1** 3 tee-shirts, 4 pantalons, 2 paires de chaussures : 3 × 4 × 2 = 24 tenues.
2. **1.2 (type examen)** Plaques 2 lettres + 3 chiffres : (a) 26² × 10³ = 676 000 ; (b) P(3 chiffres identiques) = 6 760 / 676 000 = 1/100.
3. **2.1** Président, secrétaire, trésorier parmi 10 : 10 × 9 × 8 = 720.
4. **2.2 (type examen)** Code de 4 chiffres au hasard : (a) 5 040 codes à chiffres différents ; (b) P = 0,504 ; (c) P(au moins un chiffre répété) = 0,496.
5. **3.1** 6 amis, poignées de main : C(6, 2) = 15.
6. **3.2** Loterie 5 numéros parmi 49 : C(49, 5) = 1 906 884 grilles.
7. **3.3 (type examen)** 12 dossiers dont 4 suspects, 3 tirés : C(12, 3) = 220 ; (a) P(aucun) = 56/220 = 14/55 ≈ 0,255 ; (b) P(au moins un) = 41/55 ≈ 0,745 ; (c) P(exactement un) = 4 × 28 / 220 = 28/55 ≈ 0,509.
8. **Synthèse** 6 filles, 4 garçons, 3 délégués : (a) 120 ; (b) P(exactement 2 filles) = 15 × 4 / 120 = 1/2 ; (c) P(au moins une fille) = 1 − 4/120 = 29/30.
9. **Question au public** Classe de 30 : C(30, 2) = 435 poignées de main.

**À retenir.** A(n, k) = n!/(n − k)! ; C(n, k) = n!/(k!(n − k)!). Avant de compter : l'ordre compte-t-il ? La répétition est-elle permise ?
