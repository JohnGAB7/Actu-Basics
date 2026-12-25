# Fiche-résumé · Parcours probabilités, vidéo 22

**Loi gamma et loi bêta**

Prérequis : vidéos 6 et 7 (espérance, linéarité, Kœnig-Huygens), 9 (densité, loi exponentielle, primitives), 10 (loi uniforme), 14 (fonction de répartition, F' = f) et 15 (fonctions génératrices des moments, unicité, sommes). Actu-Basics Assurance est une entreprise fictive.

## 1. La fonction gamma

**Définition.** Pour α > 0 : Γ(α) = ∫₀^∞ x^(α − 1) × e^(−x) dx. Γ(1) = 1 (aire sous la densité exponentielle de paramètre 1).

**Outil : l'intégration par parties.** De (u × v)' = u' × v + u × v', on intègre entre a et b :
∫ u × v' dx = [u × v] − ∫ u' × v dx.

**Propriété démontrée.** Avec u = x^α et v' = e^(−x) : Γ(α + 1) = α × Γ(α) (le crochet est nul : en 0, x^α = 0 ; à l'infini, l'exponentielle l'emporte).

Conséquences : Γ(n) = (n − 1)! pour tout entier n ≥ 1 ; Γ(1/2) = √π (admis) ; Γ(5/2) = 3/2 × 1/2 × √π ≈ 1,329.

## 2. La loi gamma (forme α, échelle θ)

f(x) = x^(α − 1) × e^(−x/θ) / (Γ(α) × θ^α), pour x > 0.

- α = 1 : loi exponentielle de moyenne θ (vidéo 9, λ = 1/θ).
- Aire totale 1 : on pose x = θ × u (dx = θ × du), ∫ x^(α − 1) e^(−x/θ) dx = θ^α × Γ(α).
- E(X) = α × θ ; E(X²) = α × (α + 1) × θ² ; V(X) = α × θ² (Kœnig-Huygens).
- Somme de n exponentielles indépendantes de moyenne θ : M(t) = (1 − θt)^(−n), qui est la fonction génératrice de la loi gamma (n ; θ). Par unicité (vidéo 15), c'est le temps jusqu'au n-ième événement.
- Survie pour α entier (démontrée par dérivation, avec F' = f) : P(X > x) = e^(−u) × (1 + u + u²/2! + … + u^(α − 1)/(α − 1)!), avec u = x/θ.

**Exemple.** Sinistres espacés d'attentes exponentielles de moyenne 2 jours ; T = temps jusqu'au 3e sinistre, loi gamma (3 ; 2). P(T > 4) = e^(−2) × (1 + 2 + 2) = 5e^(−2) ≈ 0,6767, donc P(T ≤ 4) ≈ 0,3233. E(T) = 6 ; V(T) = 12 ; σ ≈ 3,46.

## 3. La loi bêta (paramètres a et b)

f(x) = Γ(a + b) / (Γ(a) × Γ(b)) × x^(a − 1) × (1 − x)^(b − 1), pour 0 ≤ x ≤ 1.

- a = b = 1 : loi uniforme sur [0, 1] (vidéo 10).
- Intégrale bêta (admise) : ∫₀¹ x^(a − 1) (1 − x)^(b − 1) dx = Γ(a) × Γ(b) / Γ(a + b). Vérification pour a = 2, b = 3 : 1/2 − 2/3 + 1/4 = 1/12 = 1 × 2/24.
- E(X) = a/(a + b) ; E(X²) = a(a + 1)/((a + b)(a + b + 1)) ; V(X) = ab/((a + b)²(a + b + 1)).
- Lire les paramètres : la puissance de x vaut a − 1, celle de (1 − x) vaut b − 1.

**Exemple.** f(x) = 12x(1 − x)² : loi bêta (2 ; 3), constante 24/2 = 12. P(X > 0,5) = 12 × (1/12 − 11/192) = 5/16 = 0,3125. E(X) = 0,4 ; V(X) = 0,04 ; σ = 0,2.

## Erreurs fréquentes

- Loi gamma : θ est une échelle, pas un taux. E(X) = α × θ, pas α/θ. Avec le taux λ = 1/θ : E = α/λ, V = α/λ².
- Loi bêta : E(X) = a/(a + b), pas a/b. Ne pas lire a et b directement sur les puissances (ajouter 1).

## Exercices (réponses)

| N° | Énoncé | Réponses |
|---:|---|---|
| 1.1 | Γ(5) ; Γ(7/2) | 24 ; 15/8 × √π ≈ 3,323 |
| 1.2 | Sinistre de loi gamma (2 ; 500) : E, σ, P(X > 1 000) | 1 000 ; ≈ 707,1 ; 3e^(−2) ≈ 0,4060 |
| 2.1 | f(x) = 30x(1 − x)⁴ | bêta (2 ; 5), constante 720/24 = 30 |
| 2.2 | f(x) = 6x(1 − x) : paramètres, P(X < 0,25), E, V | (2 ; 2) ; 0,15625 ; 0,5 ; 0,05 |
| Question au public | Sinistre de loi gamma (4 ; 250) : E et σ ? | E = 1 000 ; σ = √(4 × 250²) = 500 |

*Actu-Basics · Éveiller par les chiffres.*
