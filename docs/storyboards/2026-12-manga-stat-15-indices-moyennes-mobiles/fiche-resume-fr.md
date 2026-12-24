# Évolutions dans le temps : indices et moyennes mobiles

Parcours statistique, vidéo 15 · Compétence S3.08 · Prérequis : vidéos 5, 7 et 12

## 1. Évolutions successives et taux moyen

**Définitions.** Une **série chronologique** est la suite des valeurs d'une même grandeur à des dates régulières. **Taux d'évolution** : t = (y₁ − y₀) ÷ y₀ ; **coefficient multiplicateur** : 1 + t = y₁ ÷ y₀.

- **Enchaîner** : on multiplie les coefficients. +25 %, +44 %, −4 % : 1,25 × 1,44 × 0,96 = 1,728, soit +72,8 % (et non +65 %).
- **Taux moyen m** sur n périodes : (1 + m)ⁿ = yₙ ÷ y₀, donc m est la racine n-ième du coefficient global, moins 1. Ici ∛1,728 = 1,2 : +20 % par an. Quatre dates font trois périodes.

## 2. Indices

| | Formule | Exemple |
|---|---|---|
| Indice simple base 100 | I = 100 × yₜ ÷ y₀ | mangues 500 F puis 650 F : 130 |
| Changement de base | 100 × indice à la date t ÷ indice à la nouvelle base | 100 × 130 ÷ 120 ≈ 108,3 |
| Laspeyres (quantités de base) | L = 100 × Σ(p₁ × q₀) ÷ Σ(p₀ × q₀) | 100 × 19 500 ÷ 15 000 = 130 |
| Paasche (quantités récentes) | P = 100 × Σ(p₁ × q₁) ÷ Σ(p₀ × q₁) | 100 × 15 000 ÷ 12 000 = 125 |
| Valeur réelle | nominale × 100 ÷ indice des prix | 180 000 × 100 ÷ 125 = 144 000 F |

**Démonstration.** L est la moyenne des indices de chaque bien, pondérée par sa part dans la dépense de base : (5 × 130 + 8 × 140 + 2 × 90) ÷ 15 = 130.

## 3. Moyennes mobiles

**Modèle additif** : y = tendance T + saison S + accident e ; sur un cycle complet, la somme des S est nulle.

- **Ordre impair k = 2a + 1** : moyenne des k valeurs centrées sur t.
- **Ordre 4 (trimestres)** : Mₜ = (½yₜ₋₂ + yₜ₋₁ + yₜ + yₜ₊₁ + ½yₜ₊₂) ÷ 4.
- **Règle** : ordre = longueur du cycle (4 trimestres, 12 mois, 7 jours). La saison disparaît et une tendance en droite est conservée exactement.
- **Valeur corrigée** = valeur observée − effet de saison (écart moyen à la tendance).

## Erreurs fréquentes

- Additionner des pourcentages successifs, ou en faire la moyenne.
- Lire 120 puis 130 comme +10 % : ce sont 10 points d'indice, soit +8,3 %.
- Comparer deux trimestres de saisons différentes : comparer au même trimestre de l'année d'avant.

## Exercices et réponses

1. 800 F, +15 % puis −10 % ? **828 F, soit +3,5 %.**
2. 4 000 contrats en 2021, 5 324 en 2024 : taux annuel moyen ? **10 %.**
3. Indice 112 en 2022, 140 en 2025 : évolution ? **+25 %.**
4. 5 cahiers (400 F puis 500 F), 20 stylos (100 F puis 110 F) : Laspeyres ? **117,5.**
5. 8, 11, 14, 5, 11 : moyennes mobiles d'ordre 3 ? **11 ; 10 ; 10.**
6. Trimestres 10, 14, 22, 12, 14 : moyenne centrée d'ordre 4 et écart du 3e ? **15 et +7.**
7. Visites par jour, creux le dimanche : quel ordre ? **7.**
8. Type examen. Coût moyen d'un sinistre 200 000 F (2023) puis 242 000 F (2025), indice des prix 110 ; sinistres 28, 42, 50, 36, 36 ? **10 % par an ; 220 000 F réels ; moyenne mobile 40, le 3e trimestre est 10 au-dessus.**

Données fictives, inventées pour le cours.
