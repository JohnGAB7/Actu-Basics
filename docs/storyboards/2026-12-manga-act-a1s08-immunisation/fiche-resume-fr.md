# Fiche-résumé · Parcours actuariel, vidéo 23

**Adossement des flux et immunisation : Redington et immunisation complète** (séance A1 s08 d'Actuarial Lab)

Prérequis : duration (vidéo 21) et convexité (vidéo 22). Exemples fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. Adossement exact des flux

- **Idée.** Acheter des titres dont les flux reproduisent exactement ceux du passif : aucun risque de taux.
- **Exemple.** Passif 1 000 € à 1 an et 2 000 € à 2 ans ; obligation à 2 ans, coupon 5 %, et zéro-coupon à 1 an : F = **1 904,76 €**, coupon 95,24 €, Z = **904,76 €**.

## 2. Immunisation de Redington

- **Conditions.** Au taux i0 : (1) VA actifs = VA passif ; (2) durations égales ; (3) convexité des actifs > convexité du passif. Alors le surplus S(i) a un minimum nul en i0 : il est positif pour de petites variations.
- **Poids avec deux zéro-coupons aux dates a < t < b :** P b = (t − a) ÷ (b − a) × L, P a = L − P b.
- **Exemple.** Passif 10 000 € à 10 ans, 5 % : L = 6 139,13 € ; zéro-coupons 5 et 15 ans à 3 069,57 € chacun : X5 = **3 917,63 €**, X15 = **6 381,41 €** ; C actifs 122,45 > C passif 99,77. S(2 %) = 86,32 € ; S(8 %) = 46,02 €.

## 3. Immunisation complète

- **Conditions.** Un actif avant et un après chaque passif, valeurs et durations égales : le surplus est positif pour **tout** changement uniforme des taux.
- **Exemple.** Choc à 10 % : actifs 3 960,20, passif 3 855,43, S = **+104,77 €** ; à 1 % : S = **+171,24 €**.

## Erreurs fréquentes

- Acheter des montants nominaux égaux (6 322,72 € de valeur au lieu de 6 139,13 €).
- Oublier la condition de convexité.
- Croire l'immunisation définitive : il faut rééquilibrer quand le temps passe et quand la courbe se déforme.

## Exercices (réponses)

1. Adossement : 1 442,31 € ; 57,69 € ; 442,31 €.
2. Passif à 6 ans : L = 3 951,57 € ; 1 975,79 € chacun ; X2 = **2 137,01 €**, X10 = **2 924,65 €**.
3. *Type examen.* L = 792,09 € ; P6 = 475,26 € ; P1 = 316,84 € ; X1 = **335,85 €** ; X6 = **674,16 €**.

**À retenir.** Mêmes valeurs, mêmes durations, actifs plus convexes : le surplus reste positif quand les taux bougent un peu.
