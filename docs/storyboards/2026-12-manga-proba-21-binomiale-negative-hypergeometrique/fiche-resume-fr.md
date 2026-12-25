# Fiche-résumé · Parcours probabilités, vidéo 21

**Lois binomiale négative et hypergéométrique**

Prérequis : vidéos 2 (dénombrement), 4 (indépendance), 7 (variance, Kœnig, loi binomiale), 8 (loi géométrique, absence de mémoire) et 13 (espérance totale). Actu-Basics Assurance est une entreprise fictive.

## 1. La loi binomiale négative : le rang du r-ième succès

**Définition.** On répète une épreuve de Bernoulli de paramètre p, de façon identique et indépendante. X = rang du r-ième succès (valeurs r, r + 1, r + 2…).

P(X = k) = C(k − 1, r − 1) × p^r × (1 − p)^(k − r), pour tout entier k ≥ r.

**D'où vient la formule.** {X = k} = A ∩ B, avec A : « exactement r − 1 succès dans les k − 1 premiers essais » (loi binomiale, vidéo 7) et B : « le k-ième essai est un succès ». A et B sont indépendants (vidéo 4), donc P(X = k) = P(A) × P(B).

**Espérance et variance.**

| Loi | E(X) | V(X) |
|---|---|---|
| Géométrique (r = 1) | 1/p | (1 − p)/p² |
| Binomiale négative (r, p) | r/p | r × (1 − p)/p² |

- Cas géométrique, par le premier essai (espérance totale, vidéo 13 ; absence de mémoire, vidéo 8) : E(G) = p × 1 + (1 − p) × (1 + E(G)), donc p × E(G) = 1 et E(G) = 1/p. De même E(G²) = (2 − p)/p², puis V(G) = E(G²) − E(G)² = (1 − p)/p² (Kœnig, vidéo 7).
- Cas général : X = G1 + G2 + … + Gr, r attentes géométriques indépendantes mises bout à bout. On additionne les espérances, et les variances (indépendance).

**Exemple.** Troisième vente avec p = 0,2 : P(X = 10) = C(9, 2) × 0,2³ × 0,8⁷ = 36 × 0,008 × 0,2097 ≈ 0,0604. E(X) = 3/0,2 = 15 appels ; V(X) = 3 × 0,8/0,04 = 60 ; σ ≈ 7,75.

## 2. La loi hypergéométrique : tirer sans remise

**Définition.** Population de N objets dont K marqués ; on tire n objets sans remise, tous les groupes de n objets étant équiprobables. X = nombre d'objets marqués tirés.

P(X = k) = C(K, k) × C(N − K, n − k) / C(N, n).

**D'où vient la formule.** Cas équiprobable (vidéo 1) : favorables sur possibles. Possibles : C(N, n). Favorables : C(K, k) × C(N − K, n − k) (principe multiplicatif, vidéo 2).

**Espérance et variance** (p = K/N) :

- E(X) = n × K/N = n × p, démontrée par les indicatrices : X = I1 + … + In, chaque P(Ij = 1) = K/N.
- V(X) = n × p × (1 − p) × (N − n)/(N − 1) (admise ici, vérifiée sur l'exemple).

**Exemple.** 5 dossiers contrôlés parmi 20, dont 4 frauduleux : C(20, 5) = 15 504. P(X = 0) = 4 368/15 504 ≈ 0,2817 ; P(X = 1) = 4 × 1 820/15 504 ≈ 0,4696 ; P(X ≥ 1) ≈ 0,7183. E(X) = 1 ; V(X) = 5 × 0,2 × 0,8 × 15/19 ≈ 0,6316.

## Erreurs fréquentes

- Binomiale négative « en échecs » : Y = X − r, nombre d'échecs avant le r-ième succès. Alors E(Y) = r × (1 − p)/p, pas r/p. À l'examen P, lire l'énoncé.
- Utiliser la loi binomiale pour un tirage sans remise : sur l'exemple, 5 × 0,2 × 0,8⁴ ≈ 0,4096 au lieu de 0,4696. La binomiale n'est une bonne approximation que si N est très grand devant n.

## Exercices (réponses)

| N° | Énoncé | Réponses |
|---:|---|---|
| 1.1 | Penalty réussi avec p = 0,4 ; X = rang du 2e but | P(X = 2) = 0,16 ; P(X = 4) = 0,1728 ; E = 5 ; V = 7,5 |
| 1.2 | p = 0,25 ; Y = refus avant le 2e dossier validé | P(Y = 3) ≈ 0,1055 ; E(Y) = 6 ; V(Y) = 24 |
| 2.1 | Laquelle est hypergéométrique ? | (B) nombre de cœurs dans 5 cartes tirées d'un jeu de 52 |
| 2.2 | 10 détecteurs dont 3 défectueux, 4 testés sans remise | 1/6 ≈ 0,167 ; 0,3 ; 1,2 |
| Question au public | 10 dossiers dont 2 frauduleux, 3 contrôlés : P(aucune fraude) ? | C(8, 3)/C(10, 3) = 56/120 ≈ 0,4667 |

*Actu-Basics · Éveiller par les chiffres.*
