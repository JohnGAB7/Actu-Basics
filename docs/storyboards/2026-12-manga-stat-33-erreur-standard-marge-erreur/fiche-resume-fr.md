# Erreur standard et marge d'erreur d'un sondage

Parcours statistique, vidéo 33 · Prérequis : vidéos 9 (écart-type) et 32 (distribution d'échantillonnage)

## 1. L'erreur standard

**Définition.** L'**erreur standard** (ES) d'une statistique est l'écart-type de sa distribution d'échantillonnage. En mots simples : la distance typique entre le résultat d'un échantillon et la vraie valeur.

| Statistique | Erreur standard | Estimée avec l'échantillon |
|---|---|---|
| Moyenne x̄ de n observations indépendantes | σ ÷ √n | s ÷ √n |
| Proportion p̂ | √(p × (1 − p) ÷ n) | √(p̂ × (1 − p̂) ÷ n) |

**Démonstration.** Var(X + Y) = Var(X) + Var(Y) + 2 × Cov(X, Y), et la covariance de variables indépendantes est nulle (vidéo 13) : Var(X₁ + … + Xₙ) = n × σ². Diviser par n divise la variance par n² : Var(X̄) = n × σ² ÷ n² = σ² ÷ n, d'où ES = σ ÷ √n. Une proportion est la moyenne de 1 (oui) et de 0 (non) : E(X) = p, E(X²) = p, donc σ² = E(X²) − E(X)² = p − p² = p × (1 − p).

**À savoir.** Quatre fois plus de personnes : erreur divisée par deux. L'écart-type décrit les individus ; l'erreur standard décrit la statistique, d'un échantillon à l'autre.

## 2. La marge d'erreur à 95 %

**Définition.** Pour un tirage aléatoire de n personnes, avec au moins 10 oui et 10 non :

E = 1,96 × √(p̂ × (1 − p̂) ÷ n), et l'intervalle va de p̂ − E à p̂ + E.

Le nombre 1,96 vient de la loi normale : 95 % des valeurs sont à moins de 1,96 écart-type du centre.

**Règle rapide.** p × (1 − p) = 1/4 − (p − 1/2)² ≤ 1/4, donc E ≤ 0,98 ÷ √n, soit moins de **1 ÷ √n**. Pour 1 000 personnes : environ 3 points.

**Exemple.** 216 oui sur 400 : p̂ = 0,54 ; ES ≈ 0,0249 ; E ≈ 0,049. Résultat : 54 % ± 4,9 points, de 49,1 % à 58,9 %. L'intervalle contient 50 % : la majorité n'est pas prouvée.

**Bien lire 95 %.** C'est la méthode qui réussit dans environ 95 % des sondages. La vraie valeur ne bouge pas, ce sont les intervalles qui bougent.

## 3. Choisir n, comparer, connaître les limites

- **Taille de l'échantillon** : n ≥ (1,96 ÷ E)² × p × (1 − p), arrondi au-dessus. Sans information sur p, prendre 1/4. Marge de 3 points : n = 1 068.
- **Avance entre deux candidats du même sondage** : ES = √((p_A + p_B − (p_A − p_B)²) ÷ n). Avec 46 % contre 42 % sur 1 000 personnes : marge de l'avance ≈ 5,8 points, plus que 4 : avance non prouvée.
- **Tirage sans remise** : multiplier l'erreur standard par √((N − n) ÷ (N − 1)), presque 1 quand la population N est grande.
- **Limite** : la marge mesure seulement le hasard du tirage, jamais les biais (échantillon mal choisi, question orientée, refus de répondre).

## Erreurs fréquentes

- Croire que doubler n divise l'erreur par deux : on divise seulement par √2 ≈ 1,41.
- Lire « 95 % des habitants » ou « certitude » dans le niveau de 95 %.
- Comparer une avance à la marge d'un seul candidat.
- Oublier d'élever au carré quand on cherche n.

## Exercices et réponses

1. σ = 15 ; n = 25 puis n = 100 : erreur standard de la moyenne ? **15 ÷ 5 = 3, puis 15 ÷ 10 = 1,5.**
2. Type examen. σ = 3 000 euros, ES voulue d'au plus 100 euros ? **√n ≥ 30, donc n ≥ 900 dossiers.**
3. 80 oui sur 400 clients : marge et intervalle ? **p̂ = 0,2 ; ES = 0,02 ; E ≈ 3,9 points ; de 16,1 % à 23,9 %.**
4. Marge de 4 points, rien n'est connu sur p ? **(1,96 ÷ 0,04)² ÷ 4 = 49² ÷ 4 = 600,25, donc 601 personnes.**
5. Type examen. 2 500 personnes, A 48 %, B 44 % : avance prouvée ? **ES = √(0,9184 ÷ 2 500) ≈ 0,0192 ; marge ≈ 3,8 points, moins que 4 : oui, de peu.**
6. Type examen. 640 oui sur 1 000, il faut plus de 60 % : marge, conclusion, taille pour 2 points ? **ES ≈ 0,0152 ; E ≈ 3 points ; de 61 % à 67 %, on peut conclure ; n ≥ 98² × 0,2304 ≈ 2 212,8, donc 2 213 personnes.**

Données fictives, inventées pour le cours.
