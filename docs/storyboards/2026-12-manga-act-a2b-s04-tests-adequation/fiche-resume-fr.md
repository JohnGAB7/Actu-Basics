# Fiche-résumé · Parcours actuariel, vidéo 17

**Tests d'adéquation : khi-deux, Kolmogorov-Smirnov, Akaike et QQ-plot** (séance A2b s04 d'Actuarial Lab)

Prérequis : loi binomiale et loi de Poisson, Var(N) = E(N) = λ (vidéo 9) ; lois exponentielle et de Pareto, fonction de répartition (vidéo 10) ; loi normale et théorème central limite (vidéo 11) ; méthode des moments (vidéo 14) ; maximum de vraisemblance et log-vraisemblance (vidéo 15) ; lecture d'une table du khi-deux (vidéo 16 et Parcours statistique, vidéo 34). Exemples d'Actu-Basics Assurance, entreprise fictive.

## 1. La logique d'un test

- **Définition.** H0 : « la loi proposée est la bonne ». On calcule une statistique T, grande quand les données s'écartent de H0. **Rejet de H0 ⇔ T > c ⇔ p-valeur < 5 %**, où c est le quantile 0,95 de la loi de T sous H0 et la p-valeur est P(T ≥ valeur observée) calculée en supposant H0 vraie.
- **Démonstration (test de dispersion).** Poisson : Var(N) = E(N) = λ ; (xᵢ − x̄) ÷ √x̄ ≈ N(0 ; 1) ; **T = Σ(xᵢ − x̄)² ÷ x̄ ≈ khi-deux à n − 1 degrés de liberté** ; T trop grand ⇒ variance plus grande que la moyenne ⇒ rejet.
- **Exemple 1.1.** Décès 11, 14, 9, 13, 16 : x̄ = 63 ÷ 5 = 12,6 ; Σ(xᵢ − x̄)² = 2,56 + 1,96 + 12,96 + 0,16 + 11,56 = 29,2 ; T = 29,2 ÷ 12,6 = **2,32** ; 4 ddl, c = 9,488 : on ne rejette pas.
- **Exemple 1.2 (animation).** Sur la loi du khi-deux à 4 ddl : seuil 9,488 lu dans la table, T = 2,32 loin en dessous, p-valeur ≈ 0,68.

## 2. Le test du khi-deux

- **Définition.** n observations en k classes ; Oⱼ observé, **Eⱼ = n × P(classe j)** attendu sous H0, au moins 5 (sinon on regroupe). **χ² = Σ (Oⱼ − Eⱼ)² ÷ Eⱼ**, comparé au khi-deux à **k − 1 − m degrés de liberté** (m paramètres estimés sur les données).
- **Démonstration.** Oⱼ ~ Binomiale(n ; pⱼ) (vidéo 9) ⇒ E(Oⱼ) = n × pⱼ = Eⱼ ; Var(Oⱼ) = n × pⱼ × (1 − pⱼ) ≈ Eⱼ ; (Oⱼ − Eⱼ) ÷ √Eⱼ ≈ N(0 ; 1) (vidéo 11) ; la somme des carrés ≈ khi-deux. On divise par E pour ramener chaque écart à sa variance.
- **Exemple 2.1 (Bortkiewicz, décès par coup de sabot, 200 années).** λ̂ = 122 ÷ 200 = 0,61 ; E₀ = 200 × e^(−0,61) = 108,67 ; E₁ = 200 × 0,61 × e^(−0,61) = 66,29 ; « 3 et plus » attendrait 4,82 < 5, regroupé : E₂₊ = 200 − 108,67 − 66,29 = 25,04 ; **3 classes, 1 ddl**.
- **Exemple 2.2 (animation).** Contributions 0,001 + 0,025 + 0,037 : **χ² = 0,06 ≤ 3,841** : la loi de Poisson n'est pas rejetée.

## 3. Le test de Kolmogorov-Smirnov

- **Définition.** Fn(x) = part des n observations inférieures ou égales à x ; F = fonction de répartition de la loi testée, entièrement donnée à l'avance. **D = maxₓ |Fn(x) − F(x)|**, le plus grand écart vertical entre l'escalier et la courbe. Rejet au seuil de 5 % si D dépasse la table : 0,409 pour n = 10, 0,563 pour n = 5, environ 1,36 ÷ √n pour n grand.
- **Exemple 3.1 (animation).** Dix sinistres face à l'exponentielle du marché de moyenne 2 000 € : à 600 €, F(600) = 1 − e^(−600/2 000) = 0,259 et Fn = 0 juste avant : **D = 0,259 ≤ 0,409**, on ne rejette pas.

## 4. Choisir une loi : Akaike et QQ-plot

- **Définition.** Pour une loi à k paramètres estimés par maximum de vraisemblance : **AIC = 2 × k − 2 × ln L̂** ; on garde la loi au plus petit AIC.
- **Exemple 4.1.** Exponentielle : ln L̂ = −10 × ln 1 950 − 10 = −85,76 ; AIC = 2 × 1 + 2 × 85,76 = **173,51**. Pareto d'échelle 3 000 € : α̂ = 2,12, ln L̂ = −87,27, AIC = **176,55**. On garde l'exponentielle.
- **Exemple 4.2 (animation, QQ-plot).** Quantiles du modèle qᵢ = −θ × ln(1 − (i − 0,5) ÷ n) contre valeurs observées triées ; les points proches de la diagonale valident la loi ; les écarts montrent où elle décroche (q = 5 842 contre x = 4 800 pour le plus grand sinistre).

## Erreurs fréquentes

- Lire la p-valeur comme P(Poisson vraie) : elle se calcule en supposant la loi vraie ; « on ne rejette pas » ≠ « on prouve ».
- Oublier les paramètres estimés : avec λ estimé, ddl = 3 − 1 − 1 = 1 (c = 3,841), pas 2 (c = 5,991).
- Utiliser la table de Kolmogorov-Smirnov avec θ estimé sur les mêmes données : la table est alors trop indulgente.

## Exercices (réponses)

1. 800 contrats : 540, 210, 40, 10 (3 ou plus) contre Poisson 0,4 donnée : E = 536,26 ; 214,50 ; 42,90 ; 6,34 ; χ² = 0,026 + 0,095 + 0,196 + 2,111 = **2,43 ≤ 7,815** (3 ddl) : on garde la loi.
2. Cinq sinistres 200, 300, 800, 1 200, 1 500 € contre exponentielle de moyenne 1 000 € : F = 0,181 ; 0,259 ; 0,551 ; 0,699 ; 0,777 ; **D = 1 − 0,777 = 0,223 ≤ 0,563** : on ne rejette pas.
3. *Type examen.* 500 contrats : 295, 135, 50, 20 (3 ou plus), Poisson ajustée : λ̂ = (135 + 2 × 50 + 3 × 20) ÷ 500 = 0,59 ; E = 277,16 ; 163,53 ; 48,24 ; 11,07 ; χ² = 1,15 + 4,98 + 0,06 + 7,20 = **13,39 > 5,991** (2 ddl) : rejet, surdispersion.

**À retenir.** Un test d'adéquation mesure l'écart entre les données et la loi, et chaque paramètre estimé coûte un degré de liberté.
