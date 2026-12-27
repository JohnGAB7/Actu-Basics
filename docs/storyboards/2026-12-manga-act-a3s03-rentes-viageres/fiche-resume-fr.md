# Fiche-résumé · Parcours actuariel, vidéo 20

**Rentes viagères : rente due, temporaire, différée, immédiate et ä = (1 − A) ÷ d** (séance A3 s03 d'Actuarial Lab)

Prérequis : annuité certaine due et taux d'escompte d = i ÷ (1 + i) (vidéo 3) ; espérance, variance et Var(a × X + b) = a² × Var(X) (vidéo 9) ; table de mortalité, ₖpₓ et durée de vie entière K (vidéo 18) ; capital différé, vie entière Aₓ et ²Aₓ (vidéo 19). Exemples d'Actu-Basics Assurance, entreprise fictive ; table du parcours MK et taux technique fictif de 2,5 %.

## 1. La rente viagère due

- **Définition.** Verse 1 aujourd'hui puis 1 à chaque anniversaire tant que l'assuré d'âge x vit (paiements en début d'année) : **äₓ = Σₖ≥₀ vᵏ × ₖpₓ = Σₖ≥₀ ₖEₓ**.
- **Démonstration.** Iₖ = 1 si l'assuré vit à x + k, 0 sinon ; Y = Σ vᵏ × Iₖ ; E(Iₖ) = 1 × ₖpₓ + 0 × ₖqₓ = ₖpₓ ; l'espérance d'une somme est la somme des espérances, d'où äₓ = Σ vᵏ × ₖpₓ.
- **Exemple 1.1 (animation).** Table 100, 90, 60, 20, 0 à 5 % : survies 1 ; 0,9 ; 0,6 ; 0,2 (somme 2,7 = 1 + e₀) ; actualisées 1 + 0,85714 + 0,54422 + 0,17277 : **ä₀ ≈ 2,5741**.
- **Exemple 1.2.** Table du parcours, 3 ans à 65 ans : 1 + 0,97561 × 695 175 ÷ 716 046 + 0,95181 × 672 905 ÷ 716 046 = 1 + 0,94717 + 0,89447 = **2,8416** (annuité certaine : 2,9274).

## 2. Rentes temporaire, différée et immédiate

- **Définitions.** Temporaire **äₓ:ₙ = Σₖ₌₀ⁿ⁻¹ vᵏ × ₖpₓ** ; différée de n ans **ₙ|äₓ = Σₖ≥ₙ vᵏ × ₖpₓ** ; immédiate (fin d'année) **aₓ = äₓ − 1**.
- **Démonstration.** k = n + j ; vⁿ⁺ʲ = vⁿ × vʲ et ₙ₊ⱼpₓ = ₙpₓ × ⱼpₓ₊ₙ ; on met vⁿ × ₙpₓ en facteur : **ₙ|äₓ = ₙEₓ × äₓ₊ₙ** et **äₓ = äₓ:ₙ + ₙ|äₓ**.
- **Exemple 2.1 (animation).** Table jouet, coupure à 2 ans : ä₀:₂ = 1,8571 ; ₂|ä₀ = 0,54422 × 1,3175 = 0,7170 ; total 2,5741.
- **Exemple 2.2.** Table du parcours : ä₆₅:₁₀ = 7,6504 ; ₁₀|ä₆₅ = 0,48603 × 6,9547 = 3,3802 ; **ä₆₅ = 11,0306**.

## 3. Le lien avec la vie entière

- **Démonstration.** Décès dans l'année K + 1 : Y = 1 + v + … + v^K ; (1 − v) × Y = 1 − v^(K+1) et 1 − v = d ; Y = (1 − Z) ÷ d avec Z = v^(K+1) ; en espérance **äₓ = (1 − Aₓ) ÷ d**, soit **Aₓ = 1 − d × äₓ**.
- **Exemple 3.1.** Table jouet : d = 0,047619 ; (1 − 0,8774225) ÷ 0,047619 = **2,5741**, comme la somme des barres.
- **Exemple 3.2.** Marvette, 65 ans : d = 0,024390 ; ä₆₅ = (1 − 0,73096) ÷ 0,024390 = 11,0306 ; 12 000 € par an à vie : **132 367 €**. À 1 % : ä₆₅ = 12,3102, soit 147 722 € (15 355 € de plus).

## 4. Le risque d'une rente

- **Démonstration.** Y = 1 ÷ d − Z ÷ d ; Var(a × X + b) = a² × Var(X) ; Var(Z) = ²Aₓ − Aₓ² ; **Var(Y) = (²Aₓ − Aₓ²) ÷ d²**.
- **Exemple 4.1.** Var(Z) = 0,55043 − 0,73096² = 0,01613 ; d² = 0,00059488 ; Var(Y) = **27,11** ; écart type **5,21** pour une moyenne de 11,03.

## Erreurs fréquentes

- Oublier le paiement sûr de la date 0 : 1,8416 au lieu de 2,8416.
- Différer par simple actualisation : v¹⁰ × ä₇₅ = 5,4330 au lieu de ₁₀E₆₅ × ä₇₅ = 3,3802.
- Diviser par i au lieu de d : 10,7616 au lieu de 11,0306.
- Arrondir trop tôt une petite variance : 0,0015 donne 0,6615 au lieu de 0,6604.

## Exercices (réponses)

1. pₓ = 0,98, ₂pₓ = 0,95, 4 %, 100 € pendant 3 ans : 1 + 0,94231 + 0,87833 = 2,82064 ; **282,06 €**.
2. 12 000 € par an à vie en fin d'année à 65 ans : a₆₅ = 10,0306 ; **120 367 €**.
3. Prime unique à 45 ans pour 12 000 € par an dès 65 ans : 0,47248 × 11,0306 = 5,21174 ; **62 541 €**.
4. 4 %, äₓ = 15 : Aₓ = 1 − 0,038462 × 15 = **0,4231**.
5. *Type examen.* Table jouet, 5 %, âge 0 : ä₀ = **2,5741** ; Var(Z) = 0,77136772 − 0,87742247² = 0,00149753 ; Var(Y) = 0,66041 ; écart type **0,8127**.

**À retenir.** Une rente viagère est une pile de capitaux différés, et le revers exact d'une assurance vie entière.
