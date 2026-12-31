# Fiche résumé · Parcours actuariel, vidéo 4

**Taux nominaux et paiements mensuels** (séance A1 s02)

Prérequis : facteur v, taux d'escompte, annuités immédiate et due, logarithme (vidéo 3 « Intérêt composé et annuités certaines »). Tous les chiffres sont fictifs.

## 1. Taux nominal et taux effectif

- **Définition.** i⁽ᵐ⁾ est le taux nominal annuel convertible m fois par an (un taux affiché) ; le taux appliqué à chaque m-ième d'année est i⁽ᵐ⁾/m. Taux effectif équivalent : 1 + i = (1 + i⁽ᵐ⁾/m)^m, et i⁽ᵐ⁾ = m [(1 + i)^(1/m) − 1].
- **Exemple 1.1.** 6 % nominal : annuel 6 % ; trimestriel 1,015⁴ − 1 = **6,1364 %** ; mensuel 1,005¹² − 1 = **6,1678 %** ; continu e^0,06 − 1 = **6,1837 %**.
- **Exemple 1.2.** i = 4 % effectif : 1,04^(1/12) = 1,00327374 ; taux mensuel 0,327374 % ; i⁽¹²⁾ = **3,9285 %**.

## 2. Taux nominal d'escompte et limite continue

- **Définition.** 1 + i = (1 − d⁽ᵐ⁾/m)^(−m). Quand m grandit, i⁽ᵐ⁾ et d⁽ᵐ⁾ tendent vers δ = ln(1 + i), et d⁽ᵐ⁾ < δ < i⁽ᵐ⁾.
- **Exemple 2.1.** i = 4 % : 1,04^(−1/12) = 0,99673694 ; d⁽¹²⁾ = 12 × 0,00326306 = **3,9157 %** ; δ = **3,9221 %** ; i⁽¹²⁾ = 3,9285 %.

## 3. Annuités payées m fois par an

| Annuité | Paiements | Valeur actuelle |
|---|---|---|
| immédiate | 1/m à la fin de chaque m-ième d'année, n ans | a⁽ᵐ⁾<sub>n</sub> = (1 − v^n) / i⁽ᵐ⁾ = (i / i⁽ᵐ⁾) a<sub>n</sub> |
| due | 1/m au début de chaque m-ième d'année | ä⁽ᵐ⁾<sub>n</sub> = (1 − v^n) / d⁽ᵐ⁾ |
| continue | flux continu de 1 par an | ā<sub>n</sub> = (1 − v^n) / δ |

- **Démonstration.** (1/m) Σ v^(k/m), k = 1 … mn : somme géométrique = v^(1/m)(1 − v^n) / (1 − v^(1/m)) ; en divisant par v^(1/m), le dénominateur devient m [(1 + i)^(1/m) − 1] = i⁽ᵐ⁾.
- **Exemple 3.1.** Pension de 100 € par mois pendant 10 ans à 4 % : 1 − v¹⁰ = 0,324436 ; a⁽¹²⁾<sub>10</sub> = 8,25854 ; VA = 1 200 × 8,25854 = **9 910,25 €** (annuelle : 9 733,07 €).
- **Comparaison (10 ans, 4 %).** annuelle 8,11090 < mensuelle 8,25854 < continue 8,27205.

## Erreurs fréquentes

- Diviser le taux effectif par 12 : 4 % / 12 = 0,3333 % donne 4,0742 % par an ; le bon taux mensuel est 1,04^(1/12) − 1 = 0,3274 %.
- Prendre a⁽¹²⁾ = 12 × a : l'annuité a⁽ᵐ⁾ verse 1 au total par an ; on multiplie par le total annuel (1 200 €), pas par la mensualité.
- Comparer des taux nominaux de fréquences différentes sans les convertir en taux effectifs.

## Exercices (réponses)

1. 5 % nominal trimestriel : 1,0125⁴ = 1,050945, soit **5,0945 %** effectif.
2. i = 3 % : i⁽¹²⁾ = **2,9595 %**, d⁽¹²⁾ = **2,9522 %**, δ = **2,9559 %**.
3. *Type examen.* Rente de 2 400 € par an, payée chaque mois, 15 ans, à 3 % : v¹⁵ = 0,641862 ; mensuelle **29 042,89 €** ; annuelle **28 651,04 €** ; écart 391,85 €.

**À retenir.** Un taux affiché se convertit toujours en taux effectif avant toute comparaison : 1 + i = (1 + i⁽ᵐ⁾/m)^m. Une annuité payée chaque mois garde son total annuel ; seul le calendrier change : a⁽ᵐ⁾<sub>n</sub> = (1 − v^n) / i⁽ᵐ⁾.
