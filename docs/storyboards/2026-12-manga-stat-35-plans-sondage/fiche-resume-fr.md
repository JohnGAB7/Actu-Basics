# Plans de sondage : stratifier, grapper et pondérer

Parcours statistique, vidéo 35 · Compétence S6.04 · Prérequis : vidéos 2, 9 et 33

**Notations.** N : taille de la population ; n : taille de l'échantillon ; μ et σ : moyenne et écart-type de la population ; W(h) = N(h) ÷ N : part de la strate h. Tirages avec remise, ou n petit devant N.

## 1. Plan de sondage et stratification

**Définitions.** Un **plan de sondage** est la règle, écrite à l'avance, qui donne à chaque échantillon possible sa probabilité d'être tiré. La **probabilité d'inclusion** π(i) est la probabilité que l'individu i soit dans l'échantillon ; elle doit être strictement positive pour tous. Tirage aléatoire simple : π(i) = n ÷ N et Var(x̄) = σ² ÷ n.

**Sondage stratifié.** On partage la population en strates et on fait un tirage aléatoire simple, indépendant, dans **chaque** strate. Estimateur sans biais : x̄(st) = Σ W(h) × x̄(h).

| Plan | Tirages dans la strate h | Variance de la moyenne | Ville (n = 200) |
|---|---|---|---|
| Aléatoire simple | au hasard | σ² ÷ n | 169 ÷ 200 = 0,845 |
| Proportionnel | n × W(h) | (1 ÷ n) × Σ W(h) × σ(h)² | 85 ÷ 200 = 0,425 |
| Neyman | n × W(h) × σ(h) ÷ Σ W(k) × σ(k) | (1 ÷ n) × (Σ W(h) × σ(h))² | 64 ÷ 200 = 0,32 |

**Pourquoi on y gagne.** σ² = Σ W(h) × σ(h)² + Σ W(h) × (μ(h) − μ)² : variance **dans** les strates, plus variance **entre** les strates. Le plan proportionnel supprime la seconde (ici 169 = 85 + 84).

**Neyman est optimal.** Pour tout t, Σ (a(h) − t × b(h))² ≥ 0 ; avec t = P ÷ B, on obtient P² ≤ A × B (Cauchy-Schwarz ; A, B : sommes des carrés, P : somme des produits). On prend a(h) = W(h) × σ(h) ÷ √n(h) et b(h) = √n(h) : (Σ W(h) × σ(h))² ≤ Var(x̄(st)) × n, avec égalité si n(h) est proportionnel à W(h) × σ(h).

## 2. Grappes

**Définition.** On tire m grappes parmi M et on interroge tous leurs individus : π(i) = m ÷ M. **Deux degrés** : on tire ensuite b individus sur les B de chaque grappe : π(i) = (m ÷ M) × (b ÷ B).

**Effet de plan** (grappes de même taille b, ρ = corrélation entre deux individus d'une même grappe) : deff = 1 + (b − 1) × ρ ; Var(x̄) = (σ² ÷ n) × deff ; taille efficace = n ÷ deff.

**Démonstration.** Somme d'une grappe : b × σ² + b × (b − 1) × ρ × σ². On divise par b² pour la moyenne de la grappe, puis par m pour la moyenne de m grappes indépendantes ; comme n = m × b, il reste (σ² ÷ n) × [1 + (b − 1) × ρ].

**Exemple.** m = 10, b = 20, ρ = 0,05 : deff = 1,95 ; erreur standard ≈ 1,28 au lieu de 0,92 ; 200 réponses en valent environ 103.

| | Strates | Grappes |
|---|---|---|
| On tire | dans toutes | quelques-unes |
| But | la précision | le coût, ou l'absence de liste |
| Bon groupe | gens semblables | gens variés |

## 3. Poids

**Définition.** Poids de sondage : d(i) = 1 ÷ π(i), le nombre d'individus que chaque réponse représente. Total estimé (Horvitz-Thompson) : T̂ = Σ d(i) × x(i). Moyenne pondérée : Σ d(i) × x(i) ÷ Σ d(i).

**Démonstration.** I(i) = 1 si i est tiré, 0 sinon : E(I(i)) = π(i). Donc E(T̂) = Σ π(i) × x(i) ÷ π(i) = Σ x(i) = T, pour n'importe quel plan où tous les π(i) sont positifs.

**Exemple.** Échantillon de Neyman (75, 75, 50), moyennes 20, 30, 50 : moyenne brute 31,25. Poids 80, 40, 20 : 260 000 ÷ 10 000 = 26.

## Erreurs fréquentes

- Prendre des quotas remplis avec des passants pour un sondage stratifié : la probabilité d'inclusion est inconnue.
- Utiliser σ ÷ √n avec des grappes : il faut multiplier par √deff.
- Pondérer en haut mais diviser par n : on divise par la somme des poids.

## Exercices et réponses

1. Lycée de 500, 300 et 200 élèves, n = 50, plan proportionnel ? **25, 15 et 10.**
2. W = 0,75 et 0,25, écarts-types 4 et 12, n = 60 ? **Proportionnel : 48 ÷ 60 = 0,8. Neyman : 30 et 30, variance 36 ÷ 60 = 0,6.**
3. Reconnaître le plan : 8 classes entières ; 30 assurés par région ; 500 numéros dans la liste ; 12 villages puis 15 foyers ? **Grappes ; stratifié ; aléatoire simple ; deux degrés.**
4. 30 classes de 25 élèves, ρ = 0,10 ? **deff = 3,4 ; taille efficace 750 ÷ 3,4 ≈ 221.**
5. Probabilités 0,01 ; 0,01 ; 0,005 ; 0,002 et valeurs 10, 20, 30, 50 ? **Poids 100, 100, 200, 500 ; total 34 000 ; moyenne 34 000 ÷ 900 ≈ 37,8.**
6. Que signifie un poids de 250 ? **La personne avait 1 ÷ 250 = 0,4 % de chances d'être tirée.**
7. Type examen. 8 000 contrats de particuliers et 2 000 d'entreprises, 100 tirés de chaque ; moyennes 50 et 200, écarts-types 30 et 120 ? **Poids 80 et 20 ; moyenne 80 ; total 800 000 ; variance 5,76 + 5,76 = 11,52 ; erreur standard ≈ 3,39 ; marge à 95 % ≈ 6,65.**

Données inventées pour le cours, dépenses en milliers de francs CFA.
