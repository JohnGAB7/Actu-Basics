# Fiche-résumé · Parcours actuariel, vidéo 13

**Prime pure, franchise et prime commerciale : plafond, chargement, ratios** (séance A2 s06 d'Actuarial Lab)

Prérequis : prime pure simple (vidéo 1), probabilité conditionnelle (vidéo 8), espérance (vidéo 9), loi exponentielle, survie S(x) = e^(−x/θ), absence de mémoire et moyenne = aire sous la survie (vidéo 10), espérance d'une somme et marge de sécurité (vidéo 11), E[S] = E[N] × E[X] (vidéo 12). Exemples d'Actu-Basics Assurance, entreprise fictive.

## 1. La prime pure

- **Définition.** Charge moyenne des sinistres d'un contrat sur un an : **π = E[S] = E[N] × E[X]** (fréquence moyenne × sévérité moyenne).
- **Exemple 1.1.** 0,08 sinistre par an, 2 500 € en moyenne : π = 0,08 × 2 500 = **200 €**.
- **Fait réel** (Assuralia, responsabilité civile automobile 2025) : 4,56 % × 4 865 € ≈ 221,84 € pour une prime moyenne de 328 € hors taxes : les sinistres font environ **68 %** de la prime.

## 2. La franchise

- **Définition.** Franchise d : l'assureur paie **(X − d)+ = max(X − d, 0)**, l'assuré garde min(X, d), et X = min(X, d) + (X − d)+.
- **Démonstration** (deux cas, vidéo 12 ; survie et absence de mémoire, vidéo 10 ; espérance d'une somme, vidéo 11). E[(X − d)+] = P(X ≤ d) × 0 + P(X > d) × E[X − d | X > d] ; P(X > d) = e^(−d/θ) ; E[X − d | X > d] = θ ; donc **E[(X − d)+] = θ × e^(−d/θ)** et E[min(X, d)] = θ × (1 − e^(−d/θ)).
- **Définition.** Taux d'élimination des sinistres (LER) = E[min(X, d)] ÷ E[X] = **1 − e^(−d/θ)** pour l'exponentielle.
- **Exemple 2.1.** θ = 2 500, d = 250 : paiement moyen 2 500 × e^(−0,1) = 2 262,09 € ; π = 0,08 × 2 262,09 = **180,97 €** ; LER = **9,52 %**.
- **Exemple 2.2 (animation, aires sous la survie).** d = 1 000 : paiement 1 675,80 €, part de l'assuré 824,20 €, LER = 32,97 %, π = **134,06 €**.

## 3. Le plafond

- **Définition.** Plafond u : l'assureur paie min(X, u). Franchise d et plafond u : **paiement = min(X, u) − min(X, d)** (0 sous d ; X − d entre d et u ; u − d au-delà).
- **Démonstration.** min(X, u) − min(X, d) = (X − d)+ − (X − u)+ (trois cas) ; par linéarité et le chapitre 2 : **E[paiement] = θ × (e^(−d/θ) − e^(−u/θ))** ; sans franchise : θ × (1 − e^(−u/θ)).
- **Exemple 3.1 (animation).** d = 250, u = 10 000 : 2 500 × (e^(−0,1) − e^(−4)) = 2 216,30 € ; π = **177,30 €**.
- **Exemple 3.2.** Plafond seul de 10 000 € : 2 500 × (1 − e^(−4)) = 2 454,21 € ; part retirée e^(−4) = **1,83 %** (peu en moyenne, mais toute la queue extrême).

## 4. La prime commerciale et les ratios

- **Définition.** Chargement de sécurité η (en % de π), frais c (en % de P) : **P = π × (1 + η) ÷ (1 − c)**.
- **Démonstration.** P = π + η × π + c × P ⇒ P − c × P = π × (1 + η) ⇒ P × (1 − c) = π × (1 + η) ⇒ P = π × (1 + η) ÷ (1 − c).
- **Exemple 4.1.** π = 180,97 €, η = 15 %, c = 30 % : P = 180,97 × 1,15 ÷ 0,70 = **297,31 €** ; sinistres ÷ primes = 0,70 ÷ 1,15 = 60,87 % ; ratio combiné = 60,87 % + 30 % = **90,87 %** (sous 100 % : bénéfice technique).

## Erreurs fréquentes

- Prendre E[X] pour la prime pure : on oublie la fréquence (2 500 € au lieu de 200 €).
- Calculer E[X] − d : un petit sinistre donne 0, jamais un paiement négatif (1 500 € au lieu de 1 675,80 €).
- Multiplier par (1 + c) au lieu de diviser par (1 − c) : 270,55 €, dont 81,17 € de frais ; il reste 189,39 € < 208,12 € nécessaires.

## Exercices (réponses)

1. 0,05 sinistre par an, 3 000 € en moyenne : π = **150 €**.
2. Fréquence 0,1, θ = 1 500, d = 300 : π = 0,1 × 1 500 × e^(−0,2) = **122,81 €** ; LER = **18,13 %** ; paiement moyen par sinistre payé = **1 500 €** (absence de mémoire).
3. Même contrat, plafond 4 500 € : 1 500 × (e^(−0,2) − e^(−3)) = 1 153,42 € ; π = **115,34 €**.
4. *Type examen.* Fréquence 0,1, θ = 1 500, d = 300, u = 6 000, η = 10 %, c = 20 % : paiement 1 500 × (e^(−0,2) − e^(−4)) = 1 200,62 € ; π = 120,06 € ; P = 120,06 × 1,10 ÷ 0,80 = **165,08 €** ; sinistres ÷ primes = 72,73 %.

**À retenir.** Le prix d'un contrat part de la charge moyenne payée par l'assureur, puis ajoute la sécurité et couvre les frais.
