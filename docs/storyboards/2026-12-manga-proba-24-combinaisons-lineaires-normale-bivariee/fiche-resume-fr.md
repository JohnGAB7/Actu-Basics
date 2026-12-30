# Fiche-résumé · Parcours probabilités, vidéo 24

**Combinaisons linéaires et loi normale à deux dimensions**

Prérequis : vidéos 6 (linéarité de l'espérance), 7 (Kœnig-Huygens), 10 (loi normale, centrer-réduire, table de Φ), 11 (covariance, corrélation), 13 (lois conditionnelles) et 15 (fonctions génératrices, unicité). Actu-Basics Assurance est une entreprise fictive.

## 1. Combinaisons de normales et covariance

**Théorème.** X ~ N(μ1 ; σ1²) et Y ~ N(μ2 ; σ2²) indépendantes, a et b non tous deux nuls :

aX + bY + c ~ N(a × μ1 + b × μ2 + c ; a² × σ1² + b² × σ2²).

**Démonstration.** M(t) = e^(ct) × M_X(at) × M_Y(bt) (indépendance, vidéo 11), avec M(t) = exp(μ × t + σ² × t²/2) pour la loi normale (vidéo 15). Les exposants se regroupent en une fonction génératrice de loi normale ; l'unicité conclut.

**Exemple.** Expertise N(40 ; 3²), réparation N(60 ; 4²), indépendantes : S ~ N(100 ; 25), σ = 5, P(S > 110) = 1 − Φ(2) = 0,0228. D = Y − X ~ N(20 ; 25), P(D > 25) = 1 − Φ(1) = 0,1587.

**Bilinéarité de la covariance** (toutes variables, indépendantes ou non) :

Cov(aX + bY, cX + dY) = ac × V(X) + (ad + bc) × Cov(X, Y) + bd × V(Y).

Démonstration : Cov(U, V) = E(U × V) − E(U) × E(V) (vidéo 11), développement et linéarité (vidéo 6), puis Kœnig-Huygens (vidéo 7). Avec c = a et d = b : V(aX + bY) = a² × V(X) + 2ab × Cov(X, Y) + b² × V(Y).

## 2. La loi normale à deux dimensions

**Définition (par construction).** X ~ N(μX ; σX²) et Z ~ N(0 ; 1) indépendantes, −1 < ρ < 1 :

Y = μY + σY × (ρ × (X − μX)/σX + √(1 − ρ²) × Z).

**Propriétés démontrées.**

| Propriété | Résultat |
|---|---|
| Loi de Y | N(μY ; σY²) (combinaison de X et Z, chapitre 1) |
| Covariance, corrélation | Cov(X, Y) = ρ × σX × σY ; Corr(X, Y) = ρ |
| Loi de Y sachant X = x | normale |
| Espérance conditionnelle (droite de régression) | E(Y \| X = x) = μY + ρ × (σY/σX) × (x − μX) |
| Variance conditionnelle | V(Y \| X = x) = σY² × (1 − ρ²), indépendante de x |
| ρ = 0 | X et Y indépendantes (vrai pour cette loi seulement) |

**Exemple.** Auto X : 100, σ 20 ; habitation Y : 50, σ 10 ; ρ = 0,6.
- Sachant X = 120 : E = 50 + 0,6 × (10/20) × 20 = 56 ; V = 100 × 0,64 = 64, σ = 8 ; P(Y > 60 | X = 120) = 1 − Φ(0,5) = 0,3085.
- Sans information : P(Y > 60) = 1 − Φ(1) ≈ 0,159.
- Total : V(X + Y) = 400 + 100 + 2 × 0,6 × 20 × 10 = 740, σ ≈ 27,20 ; P(X + Y > 180) = 1 − Φ(1,10) ≈ 0,135.

## Erreurs fréquentes

- V(Y − X) = V(Y) − V(X) : faux, le coefficient −1 est élevé au carré ; les variances s'additionnent.
- Additionner les écarts-types (3 + 4 = 7) au lieu des variances (√25 = 5).
- Sachant X, déplacer la moyenne mais garder σY : la variance est multipliée par (1 − ρ²).
- Croire qu'une corrélation nulle implique toujours l'indépendance : vrai seulement pour la loi normale à deux dimensions.

## Exercices (réponses)

| N° | Énoncé | Réponses |
|---:|---|---|
| 1.1 | X ~ N(10 ; 4), Y ~ N(5 ; 1) indépendantes, W = 2X − 3Y | W ~ N(5 ; 25) ; P(W < 0) = 0,1587 |
| 1.2 | V(X) = 4, V(Y) = 9, Cov = 2 | Cov(X + Y, X − 2Y) = −16 ; V(X − 2Y) = 32 |
| 2.1 | Normale à deux dimensions, corrélation nulle | X et Y indépendantes |
| 2.2 | Moyennes 70 et 60, σ 10 et 15, ρ = 0,8, X = 80 | E = 72 ; σ = 9 ; P(Y > 81) = 0,1587 |
| Question au public | Sinistres de la vidéo, E(Y \| X = 80) | 50 + 0,6 × 0,5 × (−20) = 44 |

*Actu-Basics · Éveiller par les chiffres.*
