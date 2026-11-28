# ACTU-BASICS · Parcours Actuariat de A à Z (proposition v3.3)

Statut : **proposition v3.3 : v3.2 validée par JG le 2026-11-12, enrichie d'une colonne Canada et d'une colonne France précise ; audit post-fusion de ChatGPT du 2026-11-12 pris en compte. À valider par JG.** La v2 (`PARCOURS-ACTUARIAT.md`) reste la référence tant que la v3.3 n'est pas validée. Rien n'est produit sur cette base avant validation.

Dernière vérification des correspondances d'examens : 2026-11-13.

Demande de JG (2026-11-12) : « Adaptons le programme et débat d'une nouvelle version avec Claude et Perplexity ».

Ce document part du bilan du pilote (trois leçons et six extraits, FR et EN, validés et rendus le 2026-11-11). Chaque changement indique la position retenue après le débat. Les faits extérieurs sont donnés avec leur source et leur date de consultation (2026-11-12). Ce qui n'a pas pu être vérifié à la source est marqué **à vérifier**.

## 1. Bilan du pilote : ce qu'il nous apprend

| Constat | Conséquence pour le programme |
| --- | --- |
| Les trois leçons durent 6 min 29 à 7 min 04 et couvrent leur question sans remplissage. | La cible de 8 à 20 minutes de la v2 ne correspond pas à la matière d'une leçon d'introduction. |
| Les six extraits durent 58 à 88 s. Cinq sur six dépassent 60 s. | La fourchette 45 à 90 s tient, mais il faut une idée par extrait, pas deux. |
| Un écran d'extrait trop chargé est devenu illisible sur mobile (A2.01-x2). | Règle : au plus trois lignes courtes par écran d'étapes dans un extrait. |
| Trois relectures ChatGPT ont été nécessaires sur les versions FR, surtout pour la typographie, la notation et les nuances (« de même loi », « dans 98 % des cas »). | Une liste de contrôle FR (typographie, notation, vocabulaire actuariel) en amont évite des allers-retours. |
| Les fiches PDF à télécharger et les fichiers de tableur prévus par la v2 n'ont pas été produits pour le pilote. | Soit on les produit, soit on les retire de la promesse. |
| Le public visé, « étudiants débutants en actuariat », prépare souvent un examen précis. | Le programme gagne à dire à quel examen chaque module se rattache, prudemment. |

## 2. Changements retenus

### 2.1 Relier chaque module aux examens

**Position retenue (Claude, Perplexity et ChatGPT d'accord, avec la reformulation demandée par ChatGPT).**
- Les codes d'examen vont dans la **description, la fiche PDF et les chapitres**, pas dans le titre.
- Formule de rattachement : **« Ce module aborde certaines notions évaluées dans les examens indiqués ci-dessous. Il contribue à la préparation de ces examens, sans couvrir nécessairement l'ensemble de leur programme. »** On n'écrit jamais « équivaut à », ni « prépare partiellement à ».
- Un pied de tableau mentionne la date de dernière vérification (ici 2026-11-12) ; cette date figure aussi sur la fiche PDF de chaque leçon.

**Repères de recouvrement thématique avec les examens**

| Module | SOA (États-Unis) | CAS (États-Unis) | ICA (Canada) | IFoA (Royaume-Uni) | France |
| --- | --- | --- | --- | --- | --- |
| A1 Mathématiques financières | Exam FM | Exam 2 | SOA FM (via accord) | CM1 (partie financière) | Bases communes |
| A2 Probabilités pour l'assurance | Exam P | Exam 1 | SOA P (via accord) | CS1 (partie probabilités) | Bases communes |
| A2b Statistique pour l'assurance | SRM (en partie) | MAS-I, MAS-II | SOA SRM | CS1 (partie statistique) | Bases communes |
| A3, A4 Vie et provisions vie | FAM (partie vie), ALTAM | — | SOA FAM, ALTAM ; module ICA vie | CM1 (partie vie) ; CS2 (analyse de survie) | Bases communes |
| A5 Sinistres non-vie | FAM (partie courte durée), ASTAM | MAS-I, Exam 5 | CAS 5 ou SOA ASTAM ; module ICA IARD | CS2 | Bases communes |
| A6 Tarification | SRM, PA, ASTAM | Exam 5 | CAS 5, SOA PA | CS1, CS2 (**à vérifier**) | Bases communes |
| A7 Provisionnement non-vie | ASTAM | Exam 5 | CAS 5, SOA ASTAM | **à vérifier** (vraisemblablement CM2 ou SP7) | Bases communes |
| A8 Risque et solvabilité | ALTAM, ASTAM (en partie) | Exam 6 (variante selon le pays) | Exam 6-Canada (CAS) ; cadre OSFI, LICA | CM2, CP1 (mise en perspective, **à vérifier**) | Repères réglementaires : Solvabilité II, ACPR |

« Bases communes » signifie : le module couvre des notions communes à certains cursus reconnus par l'Institut des actuaires (France) ou par l'ICA (Canada), mais ne constitue pas une préparation à une épreuve française ou canadienne spécifique et ne remplace pas un cursus complet. Solvabilité II et l'ACPR sont un cadre réglementaire européen et une autorité de contrôle française ; l'OSFI et la LICA sont les équivalents canadiens, pas des examens.

**Note Canada (utile pour JG)**
- Au Canada, les titres sont **AICA** (Associate / membre associé) et **FICA** (Fellow). Trois parcours de qualification existent (Parcours 1, 2, 3), détaillés sur le site de l'ICA.
- **Parcours 1 (PAU, Programme d'agrément universitaire)** : diplôme d'une université agréée par l'ICA, puis modules et Examen synthèse de niveau AICA administrés par l'ICA, sans note minimale sur les examens universitaires.
- **Parcours 2 et 3** : cursus combinant les examens de la SOA ou de la CAS avec des modules spécifiques de l'ICA (dont les Canadian Practice Modules / Modules de pratique canadienne). Le Parcours 3 est le plus proche du modèle historique SOA/CAS + CIA.
- Une liste de douze universités canadiennes est agréée par l'ICA au titre du PAU : Concordia, Simon Fraser, Montréal, UQAM, Laval, Calgary, Manitoba, Regina, Toronto, Waterloo (premier cycle + M. Sc.), Western Ontario, York (depuis la cohorte d'automne 2025). Source : https://www.cia-ica.ca/fr/commencer-votre-parcours/education-actuarielle-au-canada/

**Reformulation France (utile pour JG)**

L'Institut des actuaires reconnaît **huit formations initiales** donnant accès au statut d'Actuaire Associé après soutenance d'un mémoire devant son jury : Collège des Ingénieurs, ENSAE, ESSEC, EURIA, ISFA, ISUP, Université de Strasbourg, Université Paris-Dauphine. Une **neuvième formation** est accréditée depuis le 12 mars 2024 avec une période probatoire jusqu'en 2030 : l'IRA (Institut du Risque et de l'Assurance, Le Mans). Source : https://www.institutdesactuaires.com/article/les-formations-initiales-1132

Les modules du parcours ACTU-BASICS couvrent des notions communes à ces cursus mais ne constituent pas une préparation à une épreuve française spécifique.

**Sources primaires (consultées le 2026-11-13)**
- **SOA**, page « ASA Pathway Changes and Transition Information » : Exam P, FM, FAM, SRM, PA, puis ALTAM ou ASTAM, plus VEE, modules e-learning, FAP et APC.
- **SOA**, « June 2026 SOA Board of Directors Meeting Recap » : la SOA a lancé une phase d'étude d'une évolution de l'ASA ; le contenu et le calendrier restent à confirmer.
- **CAS**, « Credential Requirements » : l'ACAS comprend MAS-I, MAS-II, Exam 5, Exam 6, le Course on Professionalism et le PCPA (examen et projet). La date d'entrée en vigueur du PCPA (1er janvier 2026, selon Perplexity) est **à vérifier** sur un communiqué officiel CAS.
- **IFoA** : CS1 « Actuarial Statistics », CS2 « Risk Modelling and Survival Analysis », CM1 « Actuarial Mathematics for Modelling », CM2 « Economic Modelling ». Syllabi 2027 annoncés sans changement significatif. Le détail de A6 et A7 reste **à vérifier** dans les syllabi détaillés.
- **ICA / CIA** : page « Éducation en actuariat au Canada » (voir ci-dessus) et pages des trois parcours de qualification. Douze universités agréées listées.
- **Institut des actuaires** : page officielle des formations initiales reconnues (voir ci-dessus).

### 2.2 Durées réalistes

**Position retenue (accord).**
- Leçon longue : **6 à 12 minutes**, la matière décide. Au-delà de 12 minutes, on coupe en deux leçons.
- Extrait vertical : **45 à 75 s** visés, 90 s au plus, une seule idée.
- **Shorts YouTube de 2 à 3 minutes** : réservés aux exercices qui peuvent être entièrement traités dans cette durée (énoncé, méthode, calcul, réponse). Le mot « Short » désigne ici le format de publication, pas un exercice de faible difficulté. YouTube accepte les Shorts jusqu'à 3 minutes depuis le 15 octobre 2024.
- TikTok : pas de durée maximale annoncée, elle varie selon le format et l'application.

### 2.3 Ajouter un module de statistique pour l'assurance (A2b)

**Position retenue (accord, avec les précisions demandées par ChatGPT).** Quatre vidéos entre A2 et A3 : estimation, maximum de vraisemblance, intervalles de confiance, adéquation d'une loi.
- **Chaque vidéo part d'un problème d'assurance** (fréquence de sinistres, montant d'un sinistre, ajustement d'une loi, incertitude d'une estimation) : ce n'est pas un cours de statistique générale.
- **Prérequis mathématiques annoncés** : logarithmes, manipulation de fonctions, dérivation élémentaire. Un rappel court est intégré à la première vidéo pour les notions non supposées acquises.

### 2.4 Des exercices de type examen

**Position retenue (accord, décompte clarifié par ChatGPT).** Une vidéo d'exercices à la fin de chaque module **technique**, de A1 à A8. Problèmes originaux, jamais de questions officielles.

| Modules | Vidéo d'exercices |
| --- | --- |
| A1, A2, A2b | Trois problèmes courts, regroupés dans une vidéo. |
| A3, A4, A5, A6, A7, A8 | Un problème long et contextualisé autour d'Actu-Basics Insurance. |
| A0 | Pas de vidéo d'exercices (module d'orientation). |
| A9 | Projet de synthèse : pas de vidéo d'exercices supplémentaire. |

Chaque problème annonce : **la compétence évaluée, la méthode attendue, puis la correction détaillée**. La durée est déterminée par la résolution complète, pas par un format a priori.

### 2.5 Tenir ou retirer les promesses de la v2

**Position retenue (accord, promesse clarifiée par ChatGPT).**
- **Fiches PDF** : une fiche FR et une fiche EN par leçon, d'une page chacune (formules, exemple, exercice corrigé). Chaque fiche porte la date de dernière vérification des correspondances d'examens. Publiées en même temps que la leçon.
  - Volume prévu : **106 fiches pour 53 leçons**. À intégrer au plan de production.
- **Fichiers tableur, R ou Python** seulement quand ils permettent une vraie manipulation : A1 (actualisation), A3 (table de mortalité), A5 (simulation de sinistres), A6 (tarification), A7 (provisionnement), A9.
- **Aucun calendrier public ne sera annoncé** tant que l'hébergement des fiches PDF et des fichiers de tableur, R et Python n'est pas choisi et testé.

### 2.6 Rythme de production

**Position retenue (accord, formulation ensemble bilingue de ChatGPT).** L'objectif est de publier un **ensemble pédagogique bilingue toutes les une à deux semaines**. Chaque ensemble comprend :
- la vidéo française et la vidéo anglaise de la leçon ;
- les extraits verticaux associés, FR et EN ;
- les deux fiches PDF (FR et EN) ;
- les éventuels fichiers de manipulation.

**Un stock d'au moins deux ensembles entièrement finalisés est constitué avant l'annonce du calendrier public.** Production par lots de 2 ou 3 leçons d'un même module.

### 2.7 Trois rôles de relecture

**Position retenue (accord, précision de Perplexity).**
- **ChatGPT** : langue, pédagogie, typographie FR et anglais naturel, cohérence FR/EN. Toutes les leçons.
- **Perplexity** : faits sourcés. **Toute leçon qui contient un fait externe vérifiable** (examens, réglementation, définitions institutionnelles, chiffres réels, tables de mortalité, dates, plateformes). Pour une leçon purement mathématique, seulement les définitions, notations et sources citées.
- **JG** : validation finale.

## 3. Ajouts issus du débat

- **A0 · nouvelle vidéo « SOA, CAS, IFoA, France : quelles différences ? »** La correspondance est expliquée une fois, au lieu d'être répétée dans chaque module. Les deux nouvelles vidéos A0 sont annoncées comme des **ressources d'orientation**, pas comme des prérequis mathématiques.
- **A0 · nouvelle vidéo « Comment lire un syllabus d'examen »** : sujets, pondérations, formules autorisées, style des questions.
- **A5 et A7 restent séparés** : sinistres et provisionnement non-vie sont deux sujets distincts.
- **A9 précise ses livrables dès le départ** : données fictives, hypothèses, modèle, limites, communication des résultats.

## 4. Parcours révisé (vue d'ensemble)

| Bloc | Modules | Leçons longues (v2 → v3.2) | Vidéos d'exercices |
| --- | --- | --- | --- |
| 1 · Fondamentaux | A0 Métier, contrat et examens ; A1 Mathématiques financières ; A2 Probabilités pour l'assurance ; **A2b Statistique pour l'assurance** | 14 → 20 (A0 : 3 → 5 ; A2b : 4) | 3 (A1, A2, A2b) |
| 2 · Techniques actuarielles | A3 Vie et mortalité ; A4 Provisions vie ; A5 Sinistres non-vie ; A6 Tarification ; A7 Provisionnement non-vie | 25 → 25 | 5 |
| 3 · Risque et pratique | A8 Risque et solvabilité ; A9 Projet de synthèse | 8 → 8 | 1 (A8) |
| **Total** | 11 modules | **47 → 53** | **9**, soit **62 vidéos** |

Le contenu des modules A1 à A9 reste celui de la v2, à l'exception des ajouts ci-dessus.

## 5. Prérequis actualisés

| Module | Prérequis | Où il est couvert |
| --- | --- | --- |
| A0, A1 | Pourcentages et puissances | Niveau 1 déjà publié |
| A2 | Aucun au-delà de A1 | Module autonome |
| **A2b** | **Logarithmes, dérivation élémentaire ; A2** | **Rappels intégrés en A2b.01** |
| A3, A4 | Probabilités conditionnelles, A1 | A2 ; rappel intégré en A3.01 |
| A5 | Lois usuelles, somme de variables, **estimation** | A2 ; **A2b pour l'estimation** ; S5 en complément |
| A6 | Régression, GLM, **estimation** | **A2b** ; rappel intégré ; S10 et S10.06 en complément |
| A7 | A5, **estimation et incertitude** | A5 ; **A2b pour l'estimation et les intervalles** ; S7 en complément |
| A8 | Quantiles et queues de distribution | A5 ; S5 et S12 en complément |
| A9 | Tous les modules | — |

A2b constitue le socle d'inférence statistique utilisé dans les modules actuariels suivants. A7 mobilise notamment les notions d'estimation et d'incertitude introduites dans A2b.

## 6. Ce qui ne change pas

- Actu-Basics Insurance, assureur fictif, toujours annoncé comme tel.
- FR et EN en même temps, mêmes nombres, version FR adaptée et non traduite mot pour mot.
- Chaque calcul passe par le vérificateur ; aucun chiffre réel sans source datée ; aucun conseil personnalisé.
- Aucune publication, fusion ni modification de `main` sans l'accord explicite de JG.

## 7. Décisions à prendre par JG

1. Valider la v3.3 telle quelle, ou indiquer ce qui doit changer.
2. **Hébergement des ressources** (fiches PDF, fichiers tableur, R et Python). Deux options recommandées :
   - **GitHub Pages depuis ce dépôt** : gratuit, URL publique, chaque leçon a sa page `actubasics.github.io/<module>/<leçon>` avec les téléchargements. Hébergé par GitHub, aucune maintenance, intégré à notre flux de production. Option recommandée.
   - **Dossier partagé Claude** (comme actuellement) : seul JG peut l'ouvrir, pas de lien public pour le spectateur. Convient pour les ressources personnelles de JG, pas pour les ressources destinées au public.
   - Un lien `linktree`-style depuis la description YouTube peut être rajouté quand le site est en place.
3. Choisir la suite de la production : A3.01 (recommandé par ChatGPT et validé par JG) ou finir A0 (A0.02 à A0.05) d'abord.
