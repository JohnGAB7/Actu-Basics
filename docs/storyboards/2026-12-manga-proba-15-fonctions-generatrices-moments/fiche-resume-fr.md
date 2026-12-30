# Fiche-résumé · Parcours probabilités, vidéo 15

**Fonctions génératrices des moments**

Prérequis : vidéo 7 (variance, loi binomiale), vidéo 8 (loi de Poisson), vidéo 9 (loi exponentielle), vidéo 10 (loi normale), vidéo 11 (indépendance, E(XY) = E(X) × E(Y)). Actu-Basics Assurance est une entreprise fictive.

## 1. Définition

- **M_X(t) = E(e^(tX))** pour t proche de 0 : **Σ e^(tx) × P(X = x)** (discret) ou **∫ e^(tx) × f(x) dx** (continu). Toujours **M(0) = 1**.
- **Série de l'exponentielle (admise)** : 1 + u + u²/2! + u³/3! + … = e^u.
- **Lois usuelles** : Bernoulli 1 − p + p × e^t ; Poisson **e^(λ(e^t − 1))** ; exponentielle **λ/(λ − t)** pour t < λ ; normale N(μ ; σ²) e^(μt + σ²t²/2) ; binomiale (1 − p + p × e^t)^n.

## 2. Moments par dérivation

- **Théorème (démontré)** : **M^(k)(0) = E(X^k)** ; **M′(0) = E(X)**, **M″(0) = E(X²)**, **V(X) = M″(0) − M′(0)²**.
- **Poisson 2** : M′(0) = 2, M″(0) = 6, V = 6 − 4 = 2.
- **Exponentielle** : M′(0) = 1/λ, M″(0) = 2/λ², V = 1/λ².

## 3. Unicité et sommes indépendantes

- **Unicité (admise)** : même fonction génératrice autour de 0, même loi.
- **X, Y indépendantes** : **M_{X+Y}(t) = M_X(t) × M_Y(t)** (démontré avec E(UV) = E(U) × E(V)).
- **Affine** : M_{aX+b}(t) = e^(bt) × M_X(at).
- **Binomiale** = somme de n Bernoulli(p) indépendantes : (1 − p + p × e^t)^n.
- **Poisson** : Poisson(λ1) + Poisson(λ2) indépendantes = Poisson(λ1 + λ2).

## Erreurs fréquentes

- Prendre M″(0) pour la variance : il faut retrancher M′(0)².
- Additionner les fonctions génératrices d'une somme : c'est un produit, et seulement si les variables sont indépendantes (test : M(0) doit valoir 1).

## Exercices (réponses)

1. **1.1** N = 0, 1, 2 avec 0,5 ; 0,3 ; 0,2 : M(t) = 0,5 + 0,3 × e^t + 0,2 × e^(2t), M(0) = 1.
2. **2.1** E(N) = 0,3 + 0,4 = 0,7 ; E(N²) = 0,3 + 0,8 = 1,1 ; V(N) = 1,1 − 0,49 = 0,61.
3. **2.2 (type examen)** M(t) = (1 − 3t)^(−2) : M′(0) = 6, M″(0) = 54, V(X) = 54 − 36 = 18.
4. **3.1 (QCM)** M(t) = e^(3t + 2t²) : N(3 ; 4) (réponse C).
5. **3.2 (type examen)** (0,6 + 0,4 × e^t)³ × (0,6 + 0,4 × e^t)² = (0,6 + 0,4 × e^t)⁵ : X + Y suit B(5 ; 0,4) ; P(X + Y = 0) = 0,6⁵ ≈ 0,0778 ; E = 2.
6. **Synthèse** Poisson(2) + Poisson(3) indépendantes = Poisson(5) ; P(S = 2) = e^(−5) × 25/2 ≈ 0,0842.

Question au public : un troisième portefeuille Poisson(1) donne Poisson(6) ; P(aucun sinistre) = e^(−6) ≈ 0,0025.

*Actu-Basics · Éveiller par les chiffres.*
