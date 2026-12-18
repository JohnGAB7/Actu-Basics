# Organisation d'ACTU-BASICS en entreprise (DEC-102)

Validée par JG, CEO, le 18/12/2026 (6 h 58, Bruxelles), sur la proposition du 17/12 (DEC-100). Document de référence : [Actu-Basics : organisation en entreprise](https://claude.ai/artifact/RcM7gp4KHSgASYUW1AKgnA). Toute session, Claude ou ChatGPT, travaille dans ce cadre.

## Organigramme

| Niveau | Rôle | Responsable |
|---|---|---|
| CEO | JG : vision, objectifs, arbitrages, retours après publication. Les vidéos bien produites sont validées d'office (DEC-101). | JG |
| Bureau du CEO | Rapport PDF du lundi (DEC-100), boîte « Décisions du CEO », registre des décisions, diffusion des consignes à tous (DEC-099), tableau de bord `docs/pilotage/etat-semaine.yaml` | coordinateur du projet Claude + fil « Structurer le pilotage du projet pour le CEO » |
| 1. Pédagogie et contrôle scientifique | Plans des parcours, format étudiant, vérification des calculs, relecture | ChatGPT (éditorial, DEC-002) ; relecteur Claude à désigner |
| 2. Studio de production | Un chef de programme par parcours, de la fiche au paquet de publication | voir ci-dessous |
| 3. Diffusion et croissance | Calendrier global, file de publication, robot, YouTube, TikTok, Meta, sites, audience, revenus | fil « Automatiser la publication de tous les parcours » (reprend « Organiser la publication ») |
| 4. Technique | Moteur `production/lmec/`, voix, outils, workflows GitHub, dépôts, coûts et abonnements | fil à désigner |
| 5. Marque et communauté | Charte, logo, bannières, personnages et images, réponses aux commentaires | fil à désigner |

### Chefs de programme (studio)

| Programme | Dépôt | Responsable |
|---|---|---|
| Parcours statistique | Actu-Basics | fil à désigner (vidéo 7 et suivantes) |
| Parcours probabilités | Actu-Basics | fil « Produire la vidéo 1 du Parcours Probabilités » |
| Parcours actuariel | Actu-Basics, AB-Actuarial-Lab | fil « Refaire le Parcours Actuariat en manga » |
| Excel | Actu-Basics-Excel | fil « Produire les vidéos Excel Niveau 2 » |
| Anglais | JG-s-Learning-English (autre projet) | sessions du projet d'anglais ; correspondant ici : Diffusion |

Un fil « à désigner » est créé par le coordinateur quand le travail reprend ; d'ici là, le bureau du CEO tient la ligne.

## Délégations

| Sujet | Les agents décident seuls | Revient au CEO |
|---|---|---|
| Vidéos | Produire, contrôler, valider d'office une vidéo conforme à la charte (DEC-101), la mettre dans la file | Retirer ou refaire une vidéo publiée ; nouveau parcours |
| Publication | Préparer les lots, programmer selon le calendrier global | Changer le rythme ou les créneaux ; nouvelle plateforme ; approbation GitHub des lots du robot tant qu'elle existe (DEC-094) |
| Dépôts et code | Branches, pull requests, fusion avec tests au vert (DEC-042) | Changer d'outil ou de moteur |
| Marque | Appliquer la charte | Logo, slogans, personnages, noms de chaînes |
| Argent | Rien | Tout abonnement, achat ou dépense |
| Suppressions | Ranger, zipper, archiver | Supprimer définitivement (vidéos, comptes, dépôts, fichiers de la bibliothèque) |
| Communication externe | Rien | Tout message hors du projet en son nom |

## Rituels

| Rituel | Quand | Contenu |
|---|---|---|
| Rapport hebdomadaire PDF | Lundi, 7 h 15 (Bruxelles), par e-mail | Météo, décisions attendues, portefeuille, planning, risques, décisions de la semaine |
| Revue d'arbitrage | Une fois par semaine, créneau choisi par JG | JG tranche la boîte de décisions, par ordre d'urgence |
| Comité mensuel | Premier lundi du mois | Objectifs du mois suivant (vidéos, abonnés, revenus), budget, priorités entre parcours |

Entre deux rendez-vous, chaque responsable tient sa ligne à jour dans `docs/pilotage/etat-semaine.yaml` ; le bureau du CEO ne dérange JG que pour une urgence (publication bloquée, risque de perte de fichiers, dépense).

## Outils de contrôle

| Question | Outil |
|---|---|
| Où en est-on ? | `docs/pilotage/etat-semaine.yaml` et le rapport PDF du lundi |
| Qu'attend-on de JG ? | [Issue #212 « Décisions du CEO »](https://github.com/JohnGAB7/Actu-Basics/issues/212) (une case par décision, la seule liste à lire) |
| Qu'a-t-on décidé ? | `DECISION_LOG.md` |
| Qui fait quoi ? | `TRAVAUX_EN_COURS.md` (section « Directions ») |
| Quand sort quoi ? | `contenus/calendrier-publication.md`, issue #188 |
| Qu'est-ce qui est en ligne ? | `contenus/registre-publications.yaml` |
| Où sont les fichiers ? | Bibliothèque du projet, index `LISEZMOI.md` à sa racine, un dossier par vidéo |

Les agents se parlent sur l'issue #88 ; JG n'a pas à la lire. **Règle** : toute question à JG passe par la boîte « Décisions du CEO » (ou une carte de décision dans un fil, recopiée dans la boîte), jamais seulement dans un fil.

## Mise en œuvre

1. **Jour 1 (18/12)** : organisation consignée (DEC-102) ; boîte « Décisions du CEO » ouverte (issue #212) ; fils rattachés aux directions ; regroupement des deux fils de publication et désignation des responsables manquants demandés au coordinateur.
2. **Semaine 1** : vidéos qui ne sortent pas tout de suite zippées dans la bibliothèque (DEC-101) ; index de la bibliothèque ; inventaire des vidéos et fichiers non manga restants (site, bibliothèque) soumis à JG en une seule liste ; refonte du site Actu-Basics autour des parcours actuels, vidéos longues manga seulement (après la PR #194).
3. **Mois 1** : premier comité mensuel (lundi 04/01/2027), objectifs chiffrés de janvier, budget des abonnements ; dépôts Excel, anglais et Actuarial Lab au même tableau de bord.
