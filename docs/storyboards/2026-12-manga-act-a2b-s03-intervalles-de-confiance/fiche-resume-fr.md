# Fiche-résumé · Parcours actuariel, vidéo 16

**Intervalle de confiance : fréquence de sinistres, Poisson, Student, taille d'échantillon** (séance A2b s03 d'Actuarial Lab)

Prérequis : loi binomiale, Var(N) = n × p × (1 − p) (vidéo 9) ; loi normale, Φ(1,96) = 0,975, centrage-réduction, théorème central limite, Var(a × X) = a² × Var(X) (vidéo 11) ; écart-type s et erreur type s ÷ √n (vidéo 14) ; erreur type de Poisson √(λ̂ ÷ n), invariance (vidéo 15). Exemples d'Actu-Basics Assurance, entreprise fictive.

## 1. Le niveau de confiance

- **Définition.** Pour un estimateur θ̂ d'erreur type se, approximativement normal : **intervalle à 95 % = θ̂ ± 1,96 × se** ; la demi-largeur 1,96 × se est la **marge d'erreur**. Sur un grand nombre d'échantillons, 95 % de ces intervalles contiennent θ.
- **Démonstration.** Z = (θ̂ − θ) ÷ se ≈ N(0 ; 1) (vidéo 11) ; P(−1,96 ≤ Z ≤ 1,96) = Φ(1,96) − Φ(−1,96) = 0,975 − (1 − 0,975) = 0,95 (symétrie) ; on multiplie par se > 0 et on isole θ : **θ̂ − 1,96 × se ≤ θ ≤ θ̂ + 1,96 × se**.
- **Exemple 1.1 (animation).** Vingt portefeuilles simulés de 500 contrats, vraie fréquence 7 % : 19 intervalles sur 20 la contiennent.
- **Exemple 1.2 (Kerrich, 10 000 lancers, 5 067 fois face).** p̂ = 0,5067 ; se = 0,0050 ; marge 0,0098 ; [0,4969 ; 0,5165] contient 0,5.

## 2. Proportion et Poisson

- **Démonstration.** p̂ = N ÷ n ; Var(p̂) = Var(N) ÷ n² = p × (1 − p) ÷ n ; **se(p̂) = √(p̂ × (1 − p̂) ÷ n)** ; Poisson : **se(λ̂) = √(λ̂ ÷ n)** (vidéo 15).
- **Exemple 2.1.** 35 sinistres sur 500 : p̂ = 0,07 ; se = 0,0114 ; marge 0,0224 ; **[4,76 % ; 9,24 %]**.
- **Exemple 2.2 (animation).** Tarif à 5 % : avec 500 contrats, l'intervalle contient 5 % (on ne peut pas trancher) ; avec 5 000 contrats, marge 0,71 point, intervalle [6,29 % ; 7,71 %] : le tarif est trop bas.
- **Exemple 2.3.** Décès 11, 14, 9, 13, 16 : λ̂ = 12,6 ; se = 1,59 ; marge 3,11 ; **[9,49 ; 15,71]** décès par an, soit 0,095 % à 0,157 % de 10 000 assurés.

## 3. Moyenne : la loi de Student

- **Définition.** Observations normales, s estimé : T = (X̄ − μ) ÷ (s ÷ √n) suit la **loi de Student à n − 1 degrés de liberté** (queues plus épaisses que la normale ; construction : Parcours statistique, vidéo 34). **Intervalle à 95 % : x̄ ± t(n − 1) × s ÷ √n**, t lu à l'ordre 0,975.
- **Exemple 3.1 (animation).** t(9) à l'ordre 0,975 = **2,262** (plus grand que 1,96).
- **Exemple 3.2.** Dix sinistres, x̄ = 1 950 €, s = 1 313,39 € : s ÷ √10 = 415,33 ; marge 2,262 × 415,33 = 939,48 ; **[1 010,52 € ; 2 889,48 €]**.

## 4. Taille d'échantillon

- **Démonstration.** 1,96 × √(p × (1 − p) ÷ n) ≤ e ⇒ (au carré) 1,96² × p × (1 − p) ÷ n ≤ e² ⇒ **n ≥ 1,96² × p × (1 − p) ÷ e²** ; diviser la marge par 2 demande 4 fois plus de données.
- **Exemple 4.1.** p = 7 %, e = 0,005 : n ≥ 3,8416 × 0,0651 ÷ 0,000025 = 10 003,5 : **10 004 contrats**.
- **Exemple 4.2.** Taux de décès à 10 % près (e = 1,26) : n ≥ 1,96² × 12,6 ÷ 1,26² = 30,5 : **31 années** ; d'où la crédibilité (mêler expérience propre et table de marché).
- **Fait réel** (Assuralia, 2025) : 6,1 millions de voitures, fréquence responsabilité civile 4,56 % : marge d'environ ± 0,017 point.

## Erreurs fréquentes

- Dire « 95 % de chances que p soit dans [0,4969 ; 0,5165] » : une fois calculé, l'intervalle contient p ou non ; les 95 % parlent de la méthode.
- Prendre 1,96 pour la moyenne de dix sinistres avec s estimé : [1 135,95 ; 2 764,05], trop étroit ; utiliser t(9) = 2,262.

## Exercices (réponses)

1. 48 sinistres sur 800 contrats : p̂ = **0,06** ; se = **0,0084** ; marge 0,0165 ; **[4,35 % ; 7,65 %]**.
2. *Type examen.* 150 sinistres sur 3 000 contrats : p̂ = 0,05 ; se = 0,00398 ; **[4,22 % ; 5,78 %]** ; marge 0,5 point : n ≥ 0,18248 ÷ 0,000025 = 7 299 : **7 300 contrats**.

**À retenir.** Une estimation vient toujours avec sa marge d'erreur, et la marge baisse comme un sur racine de n.
