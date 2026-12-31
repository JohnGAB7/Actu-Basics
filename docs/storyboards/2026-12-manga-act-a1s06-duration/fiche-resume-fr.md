# Fiche résumé · Parcours actuariel, vidéo 21

**Duration de Macaulay et duration modifiée** (séance A1 s06)

Prérequis : prix d'une obligation et courbe des taux (vidéo 7), dérivée (Mathématiques 5). Exemples fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. La duration de Macaulay, date moyenne des flux

- **Définition.** D<sub>Mac</sub> = Σ t × VA(C<sub>t</sub>) ÷ P : chaque date pondérée par la part du prix qu'elle représente.
- **Exemple 1.1.** 1 000 €, coupon 8 %, 3 ans, à 6 % : VA = 75,47 ; 71,20 ; 906,79 ; P = **1 053,46 €** ; Σ t × VA = 2 938,24 ; D<sub>Mac</sub> = **2,7891 ans** (poids 0,0716 ; 0,0676 ; 0,8608).
- Zéro-coupon : D<sub>Mac</sub> = son échéance. Perpétuité : D<sub>Mac</sub> = (1 + i) ÷ i.

## 2. La duration modifiée, sensibilité du prix

- **Démonstration.** P'(i) = −Σ t × C<sub>t</sub> × (1 + i)^(−t−1) = −D<sub>Mac</sub> × P ÷ (1 + i), d'où D<sub>mod</sub> = −P'/P = D<sub>Mac</sub> ÷ (1 + i).
- **Approximation.** ΔP ≈ −D<sub>mod</sub> × P × Δi (Δi en décimal).
- **Exemple 2.1.** D<sub>mod</sub> = 2,7891 ÷ 1,06 = **2,6312** ; à 7 % : ΔP ≈ −2,6312 × 1 053,46 × 0,01 = **−27,72 €** (exact −27,22 €).

## 3. Portefeuilles

- La duration d'un portefeuille est la moyenne des durations pondérée par les valeurs (pas la moyenne simple).
- **Exemple.** Obligation (1 053,46 € ; 2,7891) + zéro-coupon 10 ans (558,39 € ; 10) : D = **5,2872** (moyenne simple 6,39 : faux).

## Erreurs fréquentes

- Pondérer par les flux nominaux au lieu des valeurs actuelles (2,8065 au lieu de 2,7891).
- Utiliser D<sub>Mac</sub> au lieu de D<sub>mod</sub> dans l'approximation (−29,38 € au lieu de −27,72 €).
- Entrer un choc d'un point comme 1 au lieu de 0,01.

## Exercices (réponses)

1. Annuité de 4 ans à 5 % : (Ia) = 8,648760 ; a = 3,545951 ; D<sub>Mac</sub> = **2,4391**.
2. Zéro-coupon 10 000 € à 5 ans, 4 % : P = 8 219,27 € ; D<sub>mod</sub> = 4,8077 ; ΔP ≈ **−98,79 €** (exact −98,08 €).
3. *Type examen.* Perpétuité 2 000 € (D = 21) + zéro-coupon 613,91 € (D = 10) : D = **18,4165** ; D<sub>mod</sub> = 17,5395 ; ΔP ≈ **−229,23 €** (exact −210,30 €).

**À retenir.** D<sub>Mac</sub> est une date moyenne ; D<sub>mod</sub> = D<sub>Mac</sub> ÷ (1 + i) dit de combien le prix baisse quand le taux monte.
