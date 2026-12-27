# Non-réponse, calage sur marges et variance sous plan complexe

Parcours statistique, vidéo 36 · Prérequis : vidéos 33 (erreur standard) et 35 (plans de sondage)

## 1. La non-réponse et les poids

**Définitions.** La non-réponse est **totale** quand une personne tirée ne donne aucune réponse, **partielle** quand elle saute certaines questions. Taux de réponse : r ÷ n (répondants sur personnes tirées).

**Biais.** Avec t la part des absents, R les répondants et M les absents : **biais = t × (μ<sub>R</sub> − μ<sub>M</sub>)**.

**Démonstration.** μ = (1 − t) × μ<sub>R</sub> + t × μ<sub>M</sub>. Donc μ<sub>R</sub> − μ = μ<sub>R</sub> − (1 − t) × μ<sub>R</sub> − t × μ<sub>M</sub> = t × μ<sub>R</sub> − t × μ<sub>M</sub> = t × (μ<sub>R</sub> − μ<sub>M</sub>).

**Poids du groupe h** (N<sub>h</sub> habitants, r<sub>h</sub> répondants) :

- poids final : w<sub>h</sub> = N<sub>h</sub> ÷ r<sub>h</sub>, le nombre d'habitants que représente chaque répondant ;
- poids relatif : g<sub>h</sub> = part du groupe dans la population ÷ part du groupe chez les répondants.

**Pourquoi cela marche.** r<sub>h</sub> × (N<sub>h</sub> ÷ r<sub>h</sub>) = N<sub>h</sub> : chaque groupe pèse son vrai effectif, et l'estimation est la moyenne des groupes avec leurs vraies parts. Elle est sans biais si, dans chaque groupe, les absents ressemblent aux répondants.

| Marvette, 1 000 personnes tirées | Tirés | Répondants | Oui | Poids w | Poids g |
|---|---|---|---|---|---|
| Moins de 35 ans (5 000 habitants) | 500 | 200 | 160 | 25 | 1,5 |
| 35 ans et plus (5 000 habitants) | 500 | 400 | 80 | 12,5 | 0,75 |

Brut : 240 ÷ 600 = 40 %. Redressé : (160 × 1,5 + 80 × 0,75) ÷ 600 = 300 ÷ 600 = 50 %.

## 2. Le calage sur marges

**Définitions.** Une **marge** est la répartition connue d'une seule variable. **Caler**, c'est modifier le moins possible les poids de départ pour que l'échantillon pondéré retrouve chaque total connu : somme des w<sub>i</sub> × x<sub>i</sub> = T<sub>x</sub>.

**Méthode (raking).** Multiplier chaque ligne par (total voulu ÷ total obtenu), puis chaque colonne, et recommencer jusqu'à ce que toutes les marges soient bonnes.

| Effectifs | Départ | Après les lignes (80 et 120) | Après les colonnes (110 et 90) | Après 4 passages |
|---|---|---|---|---|
| Jeunes, ville | 25 | 40 | 55 | 52,2 |
| Jeunes, villages | 25 | 40 | 30 | 28 |
| Autres, ville | 50 | 40 | 55 | 57,8 |
| Autres, villages | 100 | 80 | 60 | 62 |

Avec 80 %, 60 %, 40 % et 20 % de oui : brut 75 ÷ 200 = 37,5 % ; calé 94 ÷ 200 = 47 %.

**Pourquoi l'erreur diminue.** Si y = a + b × x + e, la somme pondérée des y vaut a × N + b × T<sub>x</sub> + somme des w<sub>i</sub> × e<sub>i</sub>. Les deux premiers termes sont exacts après calage : seuls les restes e peuvent tromper.

## 3. L'effet de plan et la vraie précision

**Définitions.** **deff** = variance avec le vrai plan ÷ variance d'un tirage aléatoire simple de même taille. **Taille efficace** : n<sub>eff</sub> = n ÷ deff. L'erreur standard est multipliée par √deff.

- **Poids inégaux (Kish)** : deff = n × (somme des w²) ÷ (somme des w)² = 1 + CV², avec CV = écart-type des poids ÷ moyenne des poids. Poids sans lien avec y, réponses de même variance.
- **Grappes de m personnes, corrélation ρ** : deff = 1 + (m − 1) × ρ. Exemple : m = 20 et ρ = 0,05 donnent 1,95 ; 1 000 réponses en valent environ 513.
- **Jackknife à k grappes** : on refait le calcul sans chaque grappe ; variance = (k − 1) ÷ k × somme des (résultat sans la grappe j − résultat complet)².

**Exemple du jackknife.** Quatre villages : 41, 50, 56, 53, moyenne 50. Sans chacun : 53, 50, 48, 49. Écarts : 3, 0, −2, −1 ; carrés : 9 + 0 + 4 + 1 = 14. Variance : 3 ÷ 4 × 14 = 10,5 ; erreur standard : √10,5 ≈ 3,24 points.

## Erreurs fréquentes

- Croire qu'un échantillon redressé n'a plus de biais : les poids corrigent seulement ce qui est lié aux variables utilisées.
- Caler sur trop de critères : des poids de 0,2 à 8 donnent à une personne autant de place qu'à 40 autres.
- Prendre la somme des poids (10 000) pour la taille de l'échantillon (600) : l'erreur standard paraît quatre fois trop petite.

## Exercices et réponses

1. Villages : 40 % des habitants, 25 % des réponses ; oui 30 % (villages) et 70 % (ville) ? **Brut 60 % ; g = 1,6 et 0,8 ; redressé 12 + 42 = 54 %.**
2. Taux de réponse 70 %, moyenne 50 chez les répondants, 30 chez les absents ? **Biais 0,3 × 20 = 6 ; vraie moyenne 44.**
3. Ligne de 30 et 10 réponses, total voulu 60 ? **Facteur 60 ÷ 40 = 1,5 : 45 et 15.**
4. 1 360 réponses, coefficient de variation des poids 0,6 ? **deff = 1,36 ; n<sub>eff</sub> = 1 000.**
5. 60 classes de 31 élèves, ρ = 0,1, erreur standard simple 1,2 ? **deff = 4 ; n<sub>eff</sub> = 465 ; vraie erreur standard 2,4.**
6. Type examen. Jeunes : 40 % de la population, 100 réponses, 70 % de oui ; autres : 60 %, 400 réponses, 30 % ? **g = 2 et 0,75 ; redressé 46 % ; deff = 500 × 625 ÷ 500² = 1,25 ; n<sub>eff</sub> = 400 ; erreur standard √(46 × 54 ÷ 400) ≈ 2,49 ; marge 1,96 × 2,49 ≈ 4,9 points.**

Données fictives, inventées pour le cours.
