# Fiche résumé · Parcours actuariel, vidéo 22

**Convexité et approximation de la variation de valeur actuelle** (séance A1 s07)

Prérequis : duration (vidéo 21), dérivée seconde (Mathématiques 6). Exemples fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. La convexité

- **Définition.** C = P''(i) ÷ P = Σ t × (t + 1) × C<sub>t</sub> × v^(t+2) ÷ P.
- **Exemple 1.1.** Obligation 1 000 €, coupon 8 %, 3 ans, à 6 % : termes 134,34 ; 380,20 ; 9 684,47 ; somme 10 199,01 ; C = **9,6814**.
- Zéro-coupon d'échéance n : C = n × (n + 1) ÷ (1 + i)² (5 ans à 4 % : 27,7367). Perpétuité : C = 2 ÷ i².

## 2. Duration et convexité ensemble

- **Démonstration (parabole).** ΔP ≈ −D<sub>mod</sub> × P × h + ½ × C × P × h² : le ½ vient de la dérivée seconde de h².
- **Exemple 2.1.** À 7 % : −27,72 + 0,51 = **−27,21 €** (exact −27,22 €).
- Choc de 3 points (animation) : tangente −83,16 ; parabole −78,57 ; exact −78,77.
- Variante de Macaulay : P(i1) ≈ P(i0) × ((1 + i0) ÷ (1 + i1))^D = **1 026,23 €**.

## 3. Comparer des portefeuilles

- À duration égale, le portefeuille le plus convexe perd moins quand les taux montent et gagne plus quand ils baissent.
- **Exemple.** Obligation unique (bullet) C = 27,21 contre haltère (barbell) C = 41,72.

## Erreurs fréquentes

- Utiliser v^t au lieu de v^(t+2) (C = 10,878 au lieu de 9,6814).
- Oublier le ½ (−26,70 € au lieu de −27,21 €).
- Perpétuité : 2 ÷ i (40) au lieu de 2 ÷ i² (800).

## Exercices (réponses)

1. Zéro-coupon 10 000 €, 5 ans, 4 %, +1 point : −98,79 + 0,71 = **−98,08 €**.
2. Perpétuité à 5 % : C = **800**.
3. *Type examen.* Portefeuille de la vidéo 21 : C = **635,54** ; terme de convexité +20,77 ; estimation **−208,46 €** (exact −210,30 €).

**À retenir.** ΔP ≈ −D<sub>mod</sub> × P × h + ½ × C × P × h² : la duration donne la pente, la convexité la courbure.
