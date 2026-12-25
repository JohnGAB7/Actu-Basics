# Fiche-résumé · Parcours actuariel, vidéo 15

**Maximum de vraisemblance : log-vraisemblance, score, Pareto, information de Fisher** (séance A2b s02 d'Actuarial Lab)

Prérequis : logarithme, ln(a × b) = ln a + ln b et ln(a^k) = k × ln a (vidéo 2) ; indépendance (vidéo 8) ; loi de Poisson (vidéo 9) ; exponentielle de moyenne θ, Pareto S(x) = (θ ÷ (θ + x))^α, f = −S' (vidéo 10) ; E[ΣXᵢ] = n × E[X], Var(X̄) = σ² ÷ n (vidéo 11) ; estimateur, erreur type, méthode des moments (vidéo 14) ; dérivée et maximum (Parcours mathématiques, vidéos 5 et 6). Exemples d'Actu-Basics Assurance, entreprise fictive.

## 1. La vraisemblance

- **Définition.** Pour n observations indépendantes de densité (ou de probabilité) f(x ; θ) : **L(θ) = ∏ f(xᵢ ; θ)** (produit par indépendance), **ℓ(θ) = ln L(θ) = Σ ln f(xᵢ ; θ)**. L'estimateur du maximum de vraisemblance θ̂ est la valeur qui les rend maximales (le logarithme est croissant : même maximum).
- **Fait (Fisher, 1922).** Les données sont fixées ; leur probabilité est vue comme une fonction du paramètre.
- **Exemple 1.1.** Dix contrats, deux sinistres : L(p) = p² × (1 − p)⁸ ; L(0,1) = 0,00430 ; L(0,2) = 0,00671 ; L(0,3) = 0,00519 : **p̂ = 0,2**.
- **Exemple 1.2 (animation).** Dix sinistres de somme 19 500 € : ℓ(θ) = −10 × ln θ − 19 500 ÷ θ ; sommet en **θ̂ = 1 950 €**, ℓ(θ̂) = −85,76 ; avec 100 sinistres, même sommet, courbe plus pointue.

## 2. Le score

- **Définition.** Score = ℓ'(θ) ; **ℓ'(θ̂) = 0** et **ℓ''(θ̂) < 0** (maximum).
- **Démonstration (exponentielle).** ln f = −ln θ − x ÷ θ ; ℓ = −n × ln θ − Σxᵢ ÷ θ ; ℓ' = −n ÷ θ + Σxᵢ ÷ θ² = 0 ⇒ **θ̂ = x̄** ; ℓ''(θ̂) = −n ÷ θ̂² < 0.
- **Démonstration (Poisson).** ln P = −λ + x × ln λ − ln(x!) ; ℓ' = −n + Σxᵢ ÷ λ = 0 ⇒ **λ̂ = x̄**.
- Ici, le maximum de vraisemblance rejoint la méthode des moments.

## 3. Pareto et choix de la loi

- **Démonstration (Pareto, θ connu).** f(x) = α × θ^α ÷ (θ + x)^(α+1) ; ℓ'(α) = n ÷ α − Σ ln(1 + xᵢ ÷ θ) ⇒ **α̂ = n ÷ Σ ln(1 + xᵢ ÷ θ)** ; ℓ'' = −n ÷ α² < 0.
- **Exemple 3.1.** Les dix sinistres, θ = 3 000 € : Σ = 4,7195 ; α̂ = **2,1188** ; ℓ_Pareto = −87,27 < ℓ_exp = −85,76 : à un paramètre chacun, on garde la plus grande, **l'exponentielle**.

## 4. Précision et invariance

- **Définition.** Information de Fisher **I(θ) = −E[ℓ''(θ)]** ; pour un grand échantillon, **Var(θ̂) ≈ 1 ÷ I(θ)** (propriété admise, vérifiée sur l'exponentielle).
- **Démonstration (exponentielle).** ℓ'' = n ÷ θ² − 2 × ΣXᵢ ÷ θ³ ; E[ΣXᵢ] = n × θ ⇒ I = n ÷ θ² ; 1 ÷ I = θ² ÷ n = Var(X̄) (vidéo 11) ; **se(θ̂) = θ̂ ÷ √n**.
- **Invariance.** Une grandeur g(θ) s'estime par g(θ̂).
- **Exemple 4.1.** se = 1 950 ÷ √10 = **616,64 €** ; P(X > 5 000) = e^(−5 000/1 950) = **7,70 %** (exponentielle) contre (3 000/8 000)^2,1188 = **12,52 %** (Pareto) : dans la queue, le modèle compte.

## Erreurs fréquentes

- Oublier le terme −n × ln θ (le facteur 1 ÷ θ de la densité) : ℓ croît sans fin, aucun sommet. On ne supprime que les termes indépendants du paramètre.
- Prendre se = √I (0,0016) : plus d'information doit donner une erreur plus petite ; se = 1 ÷ √I.

## Exercices (réponses)

1. L(p) = p² × (1 − p)⁸ : ℓ' = 2 ÷ p − 8 ÷ (1 − p) = 0 ⇒ 2 × (1 − p) = 8 × p ⇒ **p̂ = 0,2**.
2. Sinistres 500, 1 300, 2 700, 900, 1 600, 3 000 €, exponentielle : θ̂ = **1 666,67 €** ; ℓ(θ̂) = −44,51 − 6 = **−50,51**.
3. Décès 11, 14, 9, 13, 16 (Poisson) : λ̂ = **12,6** ; I = n ÷ λ ; se = √(12,6 ÷ 5) = **1,59** (taux 0,126 %, ± 0,03 point environ).
4. *Type examen.* Sinistres 200, 500, 1 000, 3 000 €, Pareto θ = 1 000 € : Σ ln = ln 1,2 + ln 1,5 + ln 2 + ln 4 = 2,6672 ; α̂ = 4 ÷ 2,6672 = **1,4997** ; P(X > 2 000) = (1 000/3 000)^1,4997 = **19,25 %**.

**À retenir.** On garde la valeur du paramètre qui rend les sinistres observés les plus probables, et sa précision se lit dans la courbure.
