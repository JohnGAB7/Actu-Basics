# Fiche-résumé · Parcours probabilités, vidéo 26

**Problèmes de synthèse type examen P (2)**

Prérequis : la méthode de la vidéo 20 et les vidéos 21 à 25. Rien de nouveau n'est enseigné. Actu-Basics Assurance est une entreprise fictive.

## La méthode (vidéo 20)

1. Nommer les variables et reconnaître leurs lois.
2. Écrire en symboles ce que l'on cherche.
3. Choisir l'outil et calculer, sans sauter d'étape.
4. Vérifier l'ordre de grandeur, puis comparer aux choix.

## Les sept problèmes

| N° | Sujet (vidéo) | Outil | Réponse |
|---:|---|---|---|
| 1 | 3e dossier accepté au 5e examen, p = 0,4 (21) | binomiale négative : C(4, 2) × 0,4³ × 0,6² | ≈ 0,138 |
| 2 | 1 fraude parmi 4 tirés sans remise, lot de 20 dont 5 fraudes (21) | hypergéométrique : C(5, 1) × C(15, 3) / C(20, 4) | ≈ 0,470 |
| 3 | Gamma de forme 2, échelle 3 : P(X > 6) (22) | survie à forme entière : e^(−x/θ) × (1 + x/θ) | 3e^(−2) ≈ 0,406 |
| 4 | Taux h(t) = 0,04 × t : P(T > 5) (25) | S = e^(−H), H(5) = 0,04 × 25/2 = 0,5 | e^(−0,5) ≈ 0,6065 |
| 5 | Densité 12x²(1 − x) : P(X > 0,5) (22) | bêta(3, 2), primitive 4x³ − 3x⁴ | 0,6875 |
| 6 | X, Y uniformes indépendantes : P(X + Y > 1,5) (23) | densité en triangle, f_S(s) = 2 − s sur [1, 2] | 0,125 |
| 7 | Normale à deux dimensions, moyennes 10 et 20, σ 2 et 5, ρ = 0,4 : P(Y > 25 \| X = 13) (24) | E = 23, σ = 5 × √0,84 ≈ 4,58 | 1 − Φ(0,44) ≈ 0,33 |

## Synthèse (question d'ouverture)

Deux réparations indépendantes, exponentielles de moyenne 2 heures : S ~ gamma(2 ; 2) (vidéo 22, confirmé par la convolution de la vidéo 23). E(S) = 4, V(S) = 8, P(S > 6) = e^(−3) × (1 + 3) = 4e^(−3) ≈ 0,199.

## Pièges démontés

- Binomiale négative : le dernier essai est imposé ; C(5, 3) × 0,4³ × 0,6² = 0,2304 est faux.
- Sans remise : pas la binomiale (4 × 0,25 × 0,75³ ≈ 0,42 est faux).
- Taux de panne : ce n'est pas une probabilité ; 1 − h(5) = 0,8 est faux.
- Loi bêta : l'espérance 0,6 n'est pas la probabilité demandée.
- Normale à deux dimensions : sachant X, la variance est multipliée par (1 − ρ²).

*Actu-Basics · Éveiller par les chiffres.*
