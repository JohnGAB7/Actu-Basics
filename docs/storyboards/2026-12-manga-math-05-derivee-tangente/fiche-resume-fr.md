# Dérivée : définition, tangente et règles de calcul

Parcours mathématiques, vidéo 5 · Prérequis : vidéos 1 (second degré) et 4 (limites)

## 1. Nombre dérivé et tangente

**Définition.** f est dérivable en a si le taux de variation (f(a + h) − f(a)) ÷ h a une limite finie quand h tend vers 0. Cette limite est le nombre dérivé f′(a). C'est la pente de la tangente, donc la vitesse de variation de f en a.

**Démonstration pour x².** ((a + h)² − a²) ÷ h = (2ah + h²) ÷ h = 2a + h, qui tend vers 2a. Donc (x²)′ = 2x.

**Tangente en a.** y = f(a) + f′(a) × (x − a) : la valeur, plus la pente fois le déplacement.

Exemple : f(x) = x² en a = 3. f(3) = 9 et f′(3) = 6, donc y = 9 + 6 × (x − 3) = 6x − 9.

**Attention.** La valeur absolue n'est pas dérivable en 0 : le taux vaut 1 à droite et −1 à gauche.

## 2. Règles de calcul

| Fonction | Dérivée | Condition |
|---|---|---|
| constante k | 0 | |
| xⁿ | n × xⁿ⁻¹ | n entier, n ≥ 1 |
| eˣ | eˣ | |
| ln x | 1 ÷ x | x > 0 |
| u + v | u′ + v′ | |
| k × u | k × u′ | k constante |
| u × v | u′ × v + u × v′ | |
| u ÷ v | (u′ × v − u × v′) ÷ v² | v non nul |

**Idée du produit.** u × v est l'aire d'un rectangle. Quand les côtés augmentent de Δu et Δv, l'aire gagne deux bandes, Δu × v et u × Δv, et un coin Δu × Δv, négligeable après division par h.

## 3. Fonction composée

(f ∘ g)′(x) = f′(g(x)) × g′(x) : dérivée de l'extérieur, fois dérivée de l'intérieur.

| Fonction | Dérivée | Exemple |
|---|---|---|
| uⁿ | n × uⁿ⁻¹ × u′ | (2x + 1)⁵ donne 10 × (2x + 1)⁴ |
| exp(u) | exp(u) × u′ | exp(−x ÷ 2 000) donne −(1 ÷ 2 000) × exp(−x ÷ 2 000) |
| ln u (u > 0) | u′ ÷ u | ln(x² + 1) donne 2x ÷ (x² + 1) |

**Estimer une petite variation.** f(a + h) ≈ f(a) + f′(a) × h, si h est petit.

## Erreurs fréquentes

- Échanger f(a) et f′(a) dans l'équation de la tangente : contrôler en remplaçant x par a.
- Écrire que la dérivée d'un produit est le produit des dérivées : (x² × x³)′ = 5x⁴, pas 6x³.
- Oublier la dérivée de l'intérieur : la dérivée de exp(−3x) est −3 × exp(−3x).

## Exercices et réponses

1. Tangente à la courbe de x² en a = −1 ? **y = −2x − 1.**
2. Avec la définition, f′(2) pour f(x) = x² + 3x ? **7.**
3. Limite de ((5 + h)² − 25) ÷ h quand h tend vers 0 ? **10, la dérivée de x² en 5.**
4. f(x) = 4x³ − x² + 6 : f′(1) ? **f′(x) = 12x² − 2x, donc 10.**
5. Dérivée de (2x − 3) × eˣ ? **(2x − 1) × eˣ.**
6. Où la courbe de 2x ÷ (x² + 1) a-t-elle une tangente horizontale ? **En (1 ; 1) et (−1 ; −1).**
7. Dérivée de (5 − 2x)³ ? **−6 × (5 − 2x)².**
8. Pente en x = 2 de la courbe de x × exp(−x ÷ 2) ? **0.**
9. Type examen. 1 000 € dans 10 ans valent P(i) = 1 000 × (1 + i)⁻¹⁰. Le taux passe de 5 % à 5,1 % : baisse du prix ? **P′(0,05) ≈ −5 846,79, donc environ 5,85 € (baisse exacte : 5,82 €).**
