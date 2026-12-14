# Fiche-résumé · Parcours statistique, vidéo 2

**D'où viennent les données : sources, échantillons et biais de sélection**

Prérequis : vidéo 1 « Décrire une étude » (population, échantillon, variable). Actu-Basics Assurance est une entreprise fictive ; tous les chiffres sont fictifs.

## 1. Reconnaître la source d'un chiffre

| Source | Définition | Point faible typique |
|---|---|---|
| Recensement | on observe toutes les unités de la population | cher, lent, vite daté |
| Enquête par sondage | un échantillon choisi selon une règle écrite à l'avance | tout dépend de qui est interrogé |
| Données administratives | enregistrements produits pour gérer (contrats, déclarations), réutilisés pour compter | ne contiennent que ce qui a été déclaré ou enregistré |
| Données de transaction | traces laissées automatiquement par des achats, des paiements, des usages | comptent des actes, pas des personnes |

- **Exemple 1.1 (coût).** 10 000 clients à 5 € l'appel : 10 000 × 5 = 50 000 € (recensement). 400 appels : 400 × 5 = 2 000 €, soit 2 000/50 000 = 0,04 = 4 % du prix (sondage).
- **Exemple 1.2 (transaction).** 12 000 détecteurs vendus aux 10 000 clients : 12 000/10 000 = 1,2 détecteur par client. « 120 % de clients équipés » est impossible : on compte des achats, pas des logements.
- **Règle.** Ce qui n'est pas collecté n'existe pas dans les données, et ce qui est collecté n'est pas toujours ce que l'on cherche. Avant de comparer deux chiffres, compare leurs sources et leurs définitions.

## 2. Tirer au hasard et repérer un biais de sélection

| Échantillon | Définition |
|---|---|
| Aléatoire simple de n unités | tiré au sort dans la liste de toute la population : chaque groupe de n unités a la même chance d'être choisi |
| De convenance | ceux qu'on atteint facilement |
| De volontaires | ceux qui décident eux-mêmes de répondre |

- **Biais d'une méthode** = moyenne de ses estimations (sur tous les échantillons qu'elle peut donner) − vraie valeur. **Biais de sélection** : biais dû à la façon de choisir l'échantillon.
- **Hasard ou biais (la cible).** Le hasard disperse les estimations autour de la vraie valeur ; le biais les décale toutes du même côté.
- **Démonstration (4 clients, A et B équipés, vraie part 50 %).** Tirage de 2 au sort : 6 paires AB, AC, AD, BC, BD, CD, de parts 100, 50, 50, 50, 50, 0 %. Moyenne 300/6 = 50 % : biais nul. Si D ne vient jamais (agence) : AB, AC, BC, moyenne (100 + 50 + 50)/3 = 200/3 ≈ 66,7 %, biais ≈ 16,7 points, quelle que soit la taille.
- **Exemple 2.1 (agence).** 90 citadins (50 % équipés) et 10 ruraux (25 %) : 90 × 0,5 = 45 ; 10 × 0,25 = 2,5 ; (45 + 2,5)/100 = 47,5 %. Avec 1 000 clients (900 et 100) : (450 + 25)/1 000 = 47,5 % encore.
- **Exemple 2.2 (tirage au sort de 400).** 158/400 = 39,5 % ; puis 164/400 = 41 % et 161/400 = 40,25 % : les estimations bougent mais entourent la même valeur.
- **Exemple 2.3 (volontaires du site).** 300/500 = 60 % : ceux qui répondent s'intéressent déjà à la sécurité incendie.
- **Vraie valeur.** (6 000 × 0,5 + 4 000 × 0,25)/10 000 = 4 000/10 000 = 40 %. Écarts : agence 47,5 − 40 = 7,5 points ; volontaires 60 − 40 = 20 points ; tirage au sort 39,5 − 40 = −0,5 point.

## Erreurs fréquentes

- Croire que deux chiffres officiels différents se contredisent : même mot ne veut pas dire même mesure.
- Croire que plus c'est grand, plus c'est fiable : la taille réduit le hasard, jamais le biais.
- Croire qu'un formulaire ouvert à tous donne un échantillon au hasard : au hasard veut dire tiré au sort par l'enquêteur.

## Exercices (réponses)

1. **1.1** Sinistres déclarés : administratif, seulement les sinistres déclarés. Population tous les 10 ans : recensement, vite daté. Paiements par carte : transaction, compte des paiements et oublie les espèces.
2. **1.2 (type examen)** Part des habitants qui prennent le bus chaque semaine : l'enquête auprès de 800 habitants bien choisis. Les validations comptent des trajets, le fichier des abonnés oublie les tickets à l'unité.
3. **2.1** Jamais interrogés : par courriel, ceux sans adresse enregistrée ; à la sortie d'une salle de sport, ceux qui n'y vont jamais ; au centre commercial le mardi à 10 h, ceux qui travaillent.
4. **2.2** 300 contrats tirés par logiciel : aléatoire simple. Auditeurs d'une radio et « Notez-nous ! » : volontaires. Clients d'une seule agence : convenance.
5. **2.3 (type examen)** 1 000 salariés, 30 % de cyclistes. (a) 120/200 = 60 %, biais 60 − 30 = 30 points ; (b) 240/400 = 60 % : même biais ; (c) 28/100 = 28 %, écart −2 points : le hasard.
6. **Synthèse** Formulaire rempli par 3 000 clients sur 50 000 (3 000/50 000 = 6 %), 85 % satisfaits : réponse C, les répondants se sont choisis, biais possible que plus de réponses ne corrige pas.

**À retenir.** Biais = moyenne des estimations − vraie valeur. Un grand échantillon mal choisi reste mal choisi : on juge d'abord la façon de choisir.
