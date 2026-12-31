# Fiche résumé · Parcours actuariel, vidéo 24

**Swaps de taux d'intérêt : taux de swap et valeur de marché** (séance A1 s09)

Étiquette : contenu universitaire (les swaps ne figurent plus au programme de l'examen FM 2027).

Prérequis : facteur v (vidéo 3), taux spot et à terme (vidéo 7). Exemples fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. Le swap et son taux

- **Définition.** Sur un notionnel N, aux dates 1 à n, le payeur du fixe verse N × R et reçoit N × (taux variable). R égalise les deux jambes : R × Σ v<sub>t</sub> = Σ f<sub>t</sub> × v<sub>t</sub>, avec v<sub>t</sub> = (1 + s<sub>t</sub>)^(−t).
- **Démonstration.** f<sub>t</sub> × v<sub>t</sub> = v<sub>t−1</sub> − v<sub>t</sub> (vidéo 7), somme télescopique : Σ f<sub>t</sub> × v<sub>t</sub> = 1 − v<sub>n</sub>, d'où **R = (1 − v<sub>n</sub>) ÷ Σ v<sub>t</sub>**.
- **Exemple 1.2.** Spots 3 %, 3,5 %, 4 % : v = 0,970874 ; 0,933511 ; 0,888996 ; Σ v = 2,793381 ; R = 0,111004 ÷ 2,793381 = **3,9738 %**.

## 2. Paiements nets et valeur de marché

- **Paiements nets** (payeur du fixe, N = 1 000 000) : −9 738 ; +286 ; +10 334 (valeur actuelle nulle).
- **Valeur d'un swap en cours.** V payeur du fixe = N × (R' − R) × Σ w t (w t : nouveaux facteurs, R' : nouveau taux de swap).
- **Exemple 2.2.** Un an plus tard, spots 4 % et 4,5 % : Σ w = 1,877268 ; R' = 4,4890 % ; V = **+9 671 €**.

## 3. Swap différé et notionnel variable

- **Différé** (dates k + 1 à n) : R = (v<sub>k</sub> − v<sub>n</sub>) ÷ Σ v<sub>t</sub>. Exemple : années 2 et 3 → 0,081878 ÷ 1,822507 = **4,4926 %**.
- **Notionnel variable :** R = Σ N<sub>t</sub> × f<sub>t</sub> × v<sub>t</sub> ÷ Σ N<sub>t</sub> × v<sub>t</sub> (moyenne pondérée des taux à terme).

## Erreurs fréquentes

- Prendre la moyenne des spots (3,5 %) ou des taux à terme (4,00 %).
- Inverser les rôles : le payeur du fixe **gagne** quand les taux montent.
- Échanger le notionnel : il ne sert qu'à calculer les intérêts.

## Exercices (réponses)

1. Swap à 2 ans : 0,066489 ÷ 1,904385 = **3,4914 %**.
2. Notionnel 3, 2, 1 millions : 0,206619 ÷ 5,668639 = **3,6449 %**.
3. *Type examen.* Spots 2 %, 3 %, 4 %, 5 % : 1 − v4 = 0,177298 ; Σ v = 3,634687 ; R = **4,8779 %**.

**À retenir.** Un taux de swap est une moyenne des taux à terme, pondérée par les facteurs d'actualisation : R = (1 − v<sub>n</sub>) ÷ Σ v<sub>t</sub>.
