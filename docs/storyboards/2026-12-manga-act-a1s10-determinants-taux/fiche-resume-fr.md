# Fiche-résumé · Parcours actuariel, vidéo 25

**Les déterminants des taux d'intérêt : inflation, risque de défaut, liquidité et politique monétaire** (séance A1 s10 d'Actuarial Lab)

Étiquette : contenu universitaire ; l'examen FM 2027 n'en garde que la définition du taux réel.

Prérequis : actualisation (vidéo 3), taux effectifs (vidéo 4), taux spot et à terme (vidéo 7), espérance (vidéos 12 et 13). Exemples fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. Inflation : taux réel et taux nominal

- **Équation de Fisher.** 1 + i = (1 + r) × (1 + π), donc r = (i − π) ÷ (1 + π).
- **Démonstration.** P euros placés donnent P × (1 + i) ; le panier coûte P × (1 + π) ; paniers achetables (1 + i) ÷ (1 + π) = 1 + r.
- **Exemple 1.1.** i = 5 %, π = 2 % : r = 0,03 ÷ 1,02 = **2,9412 %** ; 1 000 € sur 10 ans : 1 628,89 € nominaux, **1 336,26 €** d'aujourd'hui.

## 2. Risque de défaut et recouvrement

- **Définition.** Probabilité de défaut q, taux de recouvrement ρ : P = F × (1 − q × (1 − ρ)) ÷ (1 + i) ; 1 + y = (1 + i) ÷ (1 − q × (1 − ρ)) ; écart de crédit y − i.
- **Exemple 2.1.** F = 1 000 €, q = 2 %, ρ = 40 %, i = 4 % : paiement espéré 988 €, P = **950 €**, y = **5,2632 %**, écart 1,26 point.

## 3. Liquidité, anticipations et banque centrale

- **Prime de liquidité :** supplément exigé pour un titre difficile à revendre.
- **Anticipations :** (1 + s2)² = (1 + s1) × (1 + f2), f2 = E(r) + prime d'échéance. La banque centrale fixe le taux directeur, qui guide les taux courts.
- **Exemple 3.1.** s1 = 3 %, E(r) = 4 %, prime 0,3 point : f2 = 4,3 % ; s2 = **3,6480 %**.

## Erreurs fréquentes

- r = i − π : seulement une approximation (20 % et 15 % : 4,35 %, pas 5 %).
- Oublier le recouvrement : diviser par 1 − q (6,12 % au lieu de 5,26 %).
- Croire que tous les taux montent autant que le taux directeur (s2 passe à 4,15 %, pas 4,65 %).

## Exercices (réponses)

1. r = 1,5 %, π = 3 % : i = 1,015 × 1,03 − 1 = **4,545 %**.
2. Zéro-coupon à 940 €, i = 4 %, ρ = 50 % : q × 0,5 = 0,0224, q = **4,48 %**.
3. *Type examen.* r = 1,5 %, π = 2,5 %, q = 1 %, ρ = 50 %, liquidité 0,3 point : 1 + i = 1,040375 ; 1 + y = 1,045603 ; y = 4,8603 % ; P = **953,65 €** (État : 961,19 €).

**À retenir.** Un taux paie le temps, la hausse des prix et chaque risque accepté : taux réel, inflation, défaut, liquidité.
