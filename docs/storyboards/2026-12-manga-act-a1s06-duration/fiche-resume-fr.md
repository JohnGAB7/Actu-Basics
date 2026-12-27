# Fiche-résumé · Parcours actuariel, vidéo 21

**Duration de Macaulay et duration modifiée** (séance A1 s06 d'Actuarial Lab)

Prérequis : prix d'une obligation et courbe des taux (vidéo 7), dérivée (Mathématiques 5). Exemples fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. La duration de Macaulay, date moyenne des flux

- **Définition.** D Mac = Σ t × VA(C t) ÷ P : chaque date pondérée par la part du prix qu'elle représente.
- **Exemple 1.1.** 1 000 €, coupon 8 %, 3 ans, à 6 % : VA = 75,47 ; 71,20 ; 906,79 ; P = **1 053,46 €** ; Σ t × VA = 2 938,24 ; D Mac = **2,7891 ans** (poids 0,0716 ; 0,0676 ; 0,8608).
- Zéro-coupon : D Mac = son échéance. Perpétuité : D Mac = (1 + i) ÷ i.

## 2. La duration modifiée, sensibilité du prix

- **Démonstration.** P'(i) = −Σ t × C t × (1 + i)^(−t−1) = −D Mac × P ÷ (1 + i), d'où D mod = −P'/P = D Mac ÷ (1 + i).
- **Approximation.** ΔP ≈ −D mod × P × Δi (Δi en décimal).
- **Exemple 2.1.** D mod = 2,7891 ÷ 1,06 = **2,6312** ; à 7 % : ΔP ≈ −2,6312 × 1 053,46 × 0,01 = **−27,72 €** (exact −27,22 €).

## 3. Portefeuilles

- La duration d'un portefeuille est la moyenne des durations pondérée par les valeurs (pas la moyenne simple).
- **Exemple.** Obligation (1 053,46 € ; 2,7891) + zéro-coupon 10 ans (558,39 € ; 10) : D = **5,2872** (moyenne simple 6,39 : faux).

## Erreurs fréquentes

- Pondérer par les flux nominaux au lieu des valeurs actuelles (2,8065 au lieu de 2,7891).
- Utiliser D Mac au lieu de D mod dans l'approximation (−29,38 € au lieu de −27,72 €).
- Entrer un choc d'un point comme 1 au lieu de 0,01.

## Exercices (réponses)

1. Annuité de 4 ans à 5 % : (Ia) = 8,648760 ; a = 3,545951 ; D Mac = **2,4391**.
2. Zéro-coupon 10 000 € à 5 ans, 4 % : P = 8 219,27 € ; D mod = 4,8077 ; ΔP ≈ **−98,79 €** (exact −98,08 €).
3. *Type examen.* Perpétuité 2 000 € (D = 21) + zéro-coupon 613,91 € (D = 10) : D = **18,4165** ; D mod = 17,5395 ; ΔP ≈ **−229,23 €** (exact −210,30 €).

**À retenir.** D Mac est une date moyenne ; D mod = D Mac ÷ (1 + i) dit de combien le prix baisse quand le taux monte.
