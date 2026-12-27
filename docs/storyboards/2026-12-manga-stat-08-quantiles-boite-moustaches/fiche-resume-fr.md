# Quantiles, quartiles, écart interquartile et boîte à moustaches

Parcours statistique, vidéo 8 · Compétences S2.06 et S2.07 · Prérequis : vidéos 1 à 7

## 1. Quantiles et quartiles

**Définition.** Un quantile d'ordre p (entre 0 et 1) est une valeur q telle qu'au moins une part p des valeurs est ≤ q et au moins une part 1 − p est ≥ q. Q₁ : p = 0,25. Médiane : p = 0,5. Q₃ : p = 0,75. Centiles : p = 0,01 ; 0,02 ; …

**Méthode.** Ranger les valeurs x₍₁₎ ≤ … ≤ x₍ₙ₎, puis calculer n × p.

| n × p | Quantile | Exemple |
|---|---|---|
| pas entier | arrondir au-dessus : x₍ₖ₎ | 11 × 0,25 = 2,75 : Q₁ = x₍₃₎ |
| entier, égal à k | (x₍ₖ₎ + x₍ₖ₊₁₎) ÷ 2 | 12 × 0,25 = 3 : Q₁ = (x₍₃₎ + x₍₄₎) ÷ 2 |

D'autres règles existent (lycée français : x₍ₖ₎ même si n × p est entier ; tableurs : interpolation). À l'examen, suivre celle de l'énoncé.

**Tableau en classes.** Dans la classe [a ; b[ où la fréquence cumulée atteint p : q = a + (b − a) × (p − F(a)) ÷ (F(b) − F(a)). Exemple : 10 + 10 × 0,10 ÷ 0,35 ≈ 12,9 minutes.

## 2. Dispersion

- **Étendue** : plus grande valeur − plus petite. Sensible à une seule valeur extrême.
- **Écart interquartile** : Q₃ − Q₁, largeur de la moitié centrale. Robuste.
- Si y = a × x + b avec a > 0 : les quartiles deviennent a × Q + b, et l'écart interquartile est multiplié par a (b n'a aucun effet).

| Attente du bus (min) | Moyenne | Médiane | Étendue | Q₁ ; Q₃ | Écart interquartile |
|---|---|---|---|---|---|
| Ligne A | 10 | 10 | 8 | 8 ; 12 | 4 |
| Ligne B | 10 | 10 | 18 | 3 ; 17 | 14 |

## 3. Boîte à moustaches

Boîte de Q₁ à Q₃, trait à la médiane. Limites : Q₁ − 1,5 × (Q₃ − Q₁) et Q₃ + 1,5 × (Q₃ − Q₁). Les moustaches s'arrêtent aux dernières valeurs situées entre les limites. Au-delà, la valeur est **atypique** (un point) : à examiner, pas à effacer.

## Erreurs fréquentes

- Compter les rangs sans avoir rangé les valeurs.
- Soustraire les rangs (9 − 3) au lieu des valeurs (12 − 8).
- Croire qu'une partie longue de la boîte contient plus de valeurs : chaque partie en contient environ un quart.

## Exercices et réponses

1. Notes 12, 5, 9, 15, 8, 17, 11 : quartiles ? **8 ; 11 ; 15.**
2. Sinistres 12, 15, 18, 20, 24, 30, 36, 45, 60, 95 : médiane, Q₁, 90ᵉ centile ? **27 ; 18 ; 77,5.**
3. Prix 300, 350, 400, 450, 500, 650, 900 : étendue, écart interquartile ? **600 F ; 300 F.**
4. Q₁ = 50, Q₃ = 90, hausse de 10 % puis 5 de frais fixes ? **60 ; 104 ; écart 44.**
5. Minimum 2, quartiles 5, 6 et 12, maximum 15 : part entre 6 et 12 ? **Environ 25 %.**
6. Q₁ = 20, Q₃ = 32 : 48 et 55 sont-ils atypiques ? **Limite haute 50 : non, oui.**
7. Type examen. Sinistres 20, 25, 30, 40, 45, 50, 55, 60, 70, 75, 80, 100, 110, 120, 210 ? **Q₁ = 40, médiane 60, Q₃ = 100, écart 60, limites −50 et 190, 210 est atypique, moustaches à 20 et 120.**
