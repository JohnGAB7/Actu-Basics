# Fiche-résumé · Parcours actuariel, vidéo 19

**Valeur actuelle d'une assurance vie : capital différé, temporaire, vie entière** (séance A3 s02 d'Actuarial Lab)

Prérequis : actualisation et facteur v (vidéo 3) ; espérance et variance d'une variable discrète, Var = E[X²] − E[X]² (vidéo 9) ; loi des grands nombres (vidéo 11) ; table de mortalité, ₜpₓ et ₖ|qₓ (vidéo 18). Exemples d'Actu-Basics Assurance, entreprise fictive ; table du parcours MK (loi de Makeham) et taux technique fictif de 2,5 %.

## 1. Valeur actuelle et capital différé

- **Définition.** Au taux technique i, **v = 1 ÷ (1 + i)**. La valeur actuelle actuarielle d'un contrat est **l'espérance du paiement actualisé**, E[paiement × v^date]. Payer 1 à la date t avec la probabilité p vaut v^t × p. Sur beaucoup d'assurés indépendants, le coût moyen actualisé s'en approche (loi des grands nombres, vidéo 11).
- **Démonstration.** Capital différé : Z = vⁿ si l'assuré est vivant à x + n, 0 sinon ; E(Z) = vⁿ × ₙpₓ + 0 × ₙqₓ, donc **ₙEₓ = vⁿ × ₙpₓ = vⁿ × l(x + n) ÷ l(x)**.
- **Exemple 1.1 (animation).** 1 000 assurés de 65 ans ; ₁₀p₆₅ = 0,6222 : 622 survivants touchent 1 € à 75 ans ; v¹⁰ = 0,7812 : il suffit de placer **486 €** ; par assuré, ₁₀E₆₅ = 0,7812 × 0,6222 = **0,4860**.
- **Exemple 1.2.** Capital de 50 000 € à 75 ans : v¹⁰ = 0,78120 ; ₁₀E₆₅ = 0,48603 ; prime unique nette **24 302 €** (sans risque de décès : 39 060 €).

## 2. L'assurance temporaire décès

- **Définition.** Paie 1 à la fin de l'année du décès, si le décès a lieu avant x + n. **A¹ₓ:ₙ = Σₖ₌₀ⁿ⁻¹ vᵏ⁺¹ × ₖ|qₓ**, avec ₖ|qₓ = d(x + k) ÷ l(x) et d(x) = l(x) − l(x + 1).
- **Démonstration.** K(x) = années entières encore vécues ; décès dans l'année K + 1, payé à la date K + 1 ; Z = v^(K+1) si K ≤ n − 1 ; P(K = k) = ₖ|qₓ (vidéo 18) ; E(Z) = Σ vᵏ⁺¹ × P(K = k).
- **Exemple 2.1 (animation).** Table 100, 90, 60, 20, 0 à 5 % : ₀|q₀ = 0,1 et ₁|q₀ = 0,3 ; 0,1 × v = 0,09524 et 0,3 × v² = 0,27211 ; **A¹₀:₂ ≈ 0,3673** ; capital différé ₂E₀ = 0,6 × v² = 0,54422 ; mixte **≈ 0,9116**.
- **Exemple 2.2.** Table du parcours, 3 ans : (20 871 × v + 22 270 × v² + 23 694 × v³) ÷ 716 046 = (20 362 + 21 197 + 22 002) ÷ 716 046 = **0,0888** ; pour 100 000 € : 8 877 €.

## 3. Vie entière, mixte et vie entière différée

- **Définitions.** Vie entière **Aₓ = Σₖ≥₀ vᵏ⁺¹ × ₖ|qₓ** (jusqu'à ω) ; mixte **Aₓ:ₙ = A¹ₓ:ₙ + ₙEₓ** ; différée **ₙ|Aₓ = ₙEₓ × Aₓ₊ₙ** ; prime unique nette = capital × valeur actuelle.
- **Démonstration.** Mixte : décès avant x + n et vie à x + n s'excluent, on additionne. Différée : ₙ₊ⱼ|qₓ = ₙpₓ × ⱼ|qₓ₊ₙ (vidéo 18), vⁿ⁺ʲ⁺¹ = vⁿ × vʲ⁺¹, on met vⁿ × ₙpₓ en facteur. D'où **Aₓ = A¹ₓ:ₙ + ₙEₓ × Aₓ₊ₙ** et, pour n = 1, la récurrence **Aₓ = v × (qₓ + pₓ × Aₓ₊₁)**.
- **Exemple 3.1 (animation).** Table jouet, vie entière : probabilités 0,1 ; 0,3 ; 0,4 ; 0,2 ; A₀ = 0,09524 + 0,27211 + 0,34554 + 0,16454 ≈ **0,8774**.
- **Exemple 3.2.** Récurrence : A₁ = (30 × v + 40 × v² + 20 × v³) ÷ 90 = 0,91255 ; A₀ = v × (0,1 + 0,9 × 0,91255) = 0,952381 × 0,92130 = **0,8774**.
- **Exemple 3.3.** Table du parcours : ₁₀|A₆₅ = 0,4860 × 0,8304 = 0,4036 ; A₆₅ = 0,3274 + 0,4036 = **0,7310** ; capital 100 000 € : **73 096 €** ; A₄₀ = 0,4605.
- **Exemple 3.4 (animation).** A₆₅ vaut 1 à taux nul, 0,8781 à 1 %, 0,7310 à 2,5 % : passer de 2,5 % à 1 % augmente la prime d'environ **20 %** (87 812 € au lieu de 73 096 €).

## 4. Variance de la valeur actualisée

- **Définition.** Z = v^(K+1), A = E(Z) ; ²Aₓ = vie entière calculée avec v² à la place de v, au taux j = (1 + i)² − 1 ; **Var(Z) = ²Aₓ − (Aₓ)²**.
- **Démonstration.** Var(Z) = E(Z²) − E(Z)² (vidéo 9) ; Z² = (v²)^(K+1) ; E(Z²) = Σ (v²)ᵏ⁺¹ × ₖ|qₓ = ²Aₓ ; v² = 1 ÷ (1 + j).
- **Exemple 4.1.** j = 5,0625 % ; ²A₆₅ = 0,55043 ; Var = 0,55043 − 0,53430 = **0,01613** ; écart type 0,1270, soit **12 700 €** pour 100 000 €.

## Erreurs fréquentes

- Oublier la survie (ₙEₓ = vⁿ = 0,7812) ou l'actualisation (ₙpₓ = 0,6222) : il faut les deux, 0,4860.
- Payer au début de l'année : 0,1 + 0,3 × v = 0,3857 au lieu de 0,3673 ; un décès dans l'année k + 1 se paie à la date k + 1.
- Écrire ₁₀|A₆₅ = A₆₅ × ₁₀E₆₅ = 0,3553 : l'âge avance, c'est A₇₅, d'où 0,4036.
- Prendre ²A pour A² : la variance deviendrait nulle ; ²A₆₅ = 0,5504, pas 0,5343.

## Exercices (réponses)

1. Survie 0,8 sur 10 ans, 3 % : v¹⁰ = 0,74409 ; ₁₀Eₓ = 0,59527 ; prime de 50 000 € : **29 764 €**.
2. qₓ = 0,02, 4 % : A¹ₓ:₁ = 0,02 ÷ 1,04 = **0,019231** ; prime de 100 000 € : **1 923,08 €**.
3. l = 1 000, 980, 950 ; 5 % : A¹ₓ:₂ = **0,04626** ; ₂Eₓ = **0,86168** ; mixte **0,90794**.
4. *Type examen.* Table jouet, 5 %, vie entière à l'âge 0 : A₀ = **0,87742** ; ²A₀ = 0,77137 ; Var = 0,77137 − 0,76987 = 0,0015 ; écart type **0,0387**.

**À retenir.** Une assurance vie vaut la somme de ses paiements possibles, actualisés et pondérés par leur probabilité.
