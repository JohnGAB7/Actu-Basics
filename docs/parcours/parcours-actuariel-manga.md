# Parcours actuariel en manga : inventaire, ordre de refonte et méthode

**Statut : une vidéo manga par séance d'Actuarial Lab, adopté par JG (DEC-086, 16/12/2026, remplace le découpage en 21 vidéos de DEC-085) ; fil rouge et créneau de publication encore proposés.** Version 1 du 15/12/2026 (fil « Refaire le Parcours Actuariat en manga »), écrite pour appliquer DEC-082 : les vidéos du Parcours actuariel sont refaites en manga, comme les dernières vidéos du Parcours statistique et d'Excel, chaque refonte meilleure que la précédente. Voix : Qwen3 en français, Chatterbox en anglais (DEC-043).

English playlist: « Actuarial path ».

## 1. Inventaire de l'existant (état du 15/12/2026)

Sources : `contenus/registre-publications.yaml`, en-têtes des fiches `contenus/fiches/2026-11-act-*.yaml`, `docs/actuariat/videos-seances.yaml`.

### Vidéos en ligne (ancien format, sans manga)

| Vidéo (titre publié) | Fiche | En ligne depuis | Ce qu'elle devient |
|---|---|---|---|
| Actuaire : comment les maths aident à prendre des décisions face au risque | `act-a0-01` | 11/11 | vidéo 1 (introduction) |
| 1 000 € aujourd'hui ou dans 30 ans : est-ce vraiment la même somme ? | `act-a1-01` | 11/11 | vidéos 2 et 3 (A1 s01) |
| Pourquoi le coût moyen des sinistres est-il plus prévisible avec 10 000 contrats ? | `act-a2-01` | 11/11 | vidéo 11 (A2 s04) |
| Intérêt simple, intérêt composé et annuités : la valeur du temps | `act-a1-s01` | 29/11 | vidéo 3 (A1 s01) |
| Taux nominaux et paiements mensuels : 6 % par an, est-ce vraiment 6 % ? | `act-a1-s02` | 29/11 | vidéo 4 (A1 s02) |
| Perpétuités et annuités variables : combien vaut une rente qui ne s'arrête jamais ? | `act-a1-s03` | 02/12 | vidéo 5 (A1 s03) |
| Prêts et amortissement : dans une mensualité, combien rembourse vraiment ? | `act-a1-s04` | 03/12 | vidéo 6 (A1 s04) |
| Obligations et courbe des taux : pourquoi le prix baisse quand les taux montent ? | `act-a1-s05` | 04/12 | vidéo 7 (A1 s05) |

Plus six extraits verticaux des trois pilotes (`act-x-*`, validés le 11/11) et la capsule « La valeur du temps » (`act-a1-c01`, site du parcours). Ils sont remplacés par les Shorts des nouvelles vidéos.

### Écrites, jamais publiées (brouillons, pause DEC-021 levée par DEC-041)

| Séance | Fiche | Ce qu'elle devient |
|---|---|---|
| Probabilités conditionnelles et formule de Bayes | `act-a2-s01` (+ manga Bayes de la PR #79, DEC-038) | vidéo 8 (A2 s01) |
| Nombre de sinistres : binomiale et Poisson | `act-a2-s02` | vidéo 9 (A2 s02) |
| Montant d'un sinistre : lois continues | `act-a2-s03` | vidéo 10 (A2 s03) |
| Mutualisation et loi des grands nombres | `act-a2-s04` (+ PR #74) | vidéo 11 (A2 s04) |
| Fréquence, sévérité et charge totale | `act-a2-s05` | vidéo 12 (A2 s05) |
| Prime pure, franchise et prime commerciale | `act-a2-s06` | vidéo 13 (A2 s06) |
| Estimer une loi de sinistres : la méthode des moments | `act-a2b-s01` | vidéo 14 (A2b s01) |
| Le maximum de vraisemblance | `act-a2b-s02` | vidéo 15 (A2b s02) |
| Intervalles de confiance | `act-a2b-s03` | vidéo 16 (A2b s03) |
| Tests d'adéquation | `act-a2b-s04` | vidéo 17 (A2b s04) |

Ces brouillons gardent leur valeur : les séances sources de JG (dépôt `parcours-actuariel`), les chiffres déjà vérifiés et les faits sourcés. La refonte reprend leurs **compétences** et leurs **contrôles**, pas leur mise en scène.

## 2. Découpage adopté : une vidéo manga par séance d'Actuarial Lab (DEC-086)

Le Parcours actuariel est aligné sur le site Actuarial Lab (dépôt public `JohnGAB7/AB-Actuarial-Lab`, `contenus/parcours.yaml`) : chaque séance du site a sa vidéo (champ `actu_basics.videos`, un identifiant YouTube par langue), et la même vidéo alimente YouTube. Chaque vidéo est **complète** : elle reprend tout ce que contenaient les anciennes vidéos du parcours sur la même matière, pour que rien ne se perde, et aucune vidéo n'en recouvre une autre (JG, 16/12/2026 : « si certaines vidéos seront imbriquées dans d'autres, ça ne sert à rien »).

| Ordre | Vidéo | Séance du Lab | Reprend (anciennes vidéos et fiches) |
|---|---|---|---|
| 1 | Le métier d'actuaire : risque, contrat d'assurance et prime pure (faite, PR #155) | introduction du parcours | `act-a0-01` et ses extraits |
| 2 | Intérêt simple et intérêt composé : faire grandir une somme (faite, PR #158) | prérequis de A1 s01 | `act-a1-01` (en partie), début de `act-a1-s01` |
| 3 | Intérêt composé et annuités certaines | A1 s01 | `act-a1-01`, `act-a1-s01`, capsule `act-a1-c01` ; fiche « Actualisation, facteur v et taux d'escompte » (branche `claude/project-thread-2avjyc-video03`, non rendue) reprise en chapitres |
| 4 | Taux nominaux et paiements mensuels | A1 s02 | `act-a1-s02` |
| 5 | Perpétuités et annuités variables | A1 s03 | `act-a1-s03` |
| 6 | Prêts, amortissement et taux de rendement | A1 s04 | `act-a1-s04` |
| 7 | Obligations et courbe des taux | A1 s05 | `act-a1-s05` |
| 8 | Probabilités conditionnelles et formule de Bayes | A2 s01 | `act-a2-s01`, manga Bayes de la PR #79 (DEC-038) |
| 9 | Nombre de sinistres : binomiale et Poisson | A2 s02 | `act-a2-s02` |
| 10 | Montant d'un sinistre : lois continues | A2 s03 | `act-a2-s03` |
| 11 | Mutualisation et loi des grands nombres | A2 s04 | `act-a2-01`, `act-a2-s04` (PR #74) |
| 12 | Fréquence, sévérité et charge totale | A2 s05 | `act-a2-s05` |
| 13 | Prime pure, franchise et prime commerciale | A2 s06 | `act-a2-s06` ; renvoie à la vidéo 1 et va plus loin (portefeuille, plusieurs sinistres, type examen) |
| 14 | Estimer une loi de sinistres : la méthode des moments | A2b s01 | `act-a2b-s01` |
| 15 | Le maximum de vraisemblance | A2b s02 | `act-a2b-s02` |
| 16 | Intervalles de confiance : quelle précision pour une fréquence ? | A2b s03 | `act-a2b-s03` |
| 17 | La loi colle-t-elle aux données ? Tests d'adéquation | A2b s04 | `act-a2b-s04` |
| 18 | Force de mortalité et espérance de vie | A3 s01 | nouveau |
| 19 | Valeur actuelle d'une assurance | A3 s02 | nouveau |

Les séances suivantes du Lab (A3+, A4…, retraite, non-vie, ALM, risque) auront leur vidéo à mesure qu'elles sont écrites sur le site. Titres repris du site ; la vidéo peut ajouter un sous-titre qui nomme les compétences. Les recouvrements avec le Parcours probabilités (vidéos 8 à 10) et le Parcours statistique (14 à 17) restent à accorder sur l'issue #88 : la vidéo actuarielle part d'un problème d'assurance et renvoie à l'autre parcours pour les bases.

Les vidéos « Actualisation, facteur v et taux d'escompte » et « Taux équivalents » du plan précédent ne sont pas produites à part : elles sont contenues dans les séances A1 s01 et A1 s02.

## 3. Fil rouge

Le fil rouge validé (DEC-020, `docs/actuariat/FIL-ROUGE.md`) est le contrat d'épargne-pension de Léa chez Actu-Basics Assurance (100 € par mois de 30 à 65 ans, taux fictif de 4 %). Proposition pour le manga : **Marvette** (personnage récurrent, DEC-074) signe ce contrat, avec les mêmes chiffres ; **John**, actuaire, construit le contrat composante après composante ; **Lina et Cubo** apprennent et font les exercices ; **Andrea** peut porter les parties statistiques (A2b). Rien de nouveau à dessiner pour les personnages. À valider par JG ; sinon, Léa devient un nouveau personnage (planche à faire dessiner).

Actu-Basics Assurance (FR) et Actu-Basics Insurance (EN), toujours annoncée comme fictive (DEC-037).

## 4. Ce que chaque refonte reprend des réalisations récentes

Liste de contrôle pour chaque vidéo, tirée des vidéos 1 à 6 du Parcours statistique et de la vidéo longue Excel :

1. **Structure** (`00_STRATEGY/FORMAT_ETUDIANT.md`) : salutations (DEC-057), accroche avec la question d'examen dans les 30 premières secondes (DEC-067), prérequis, plan, chapitres au format étudiant (définition formelle puis explication simple), exercices gradués avec énoncé complet d'abord (DEC-058), exercice de synthèse qui reprend l'accroche, résumé, appel à l'action et question au public, titre de la vidéo suivante, mot de fin.
2. **Style de la vidéo 6** (DEC-066) : décor qui se dessine trait par trait, leçon à la craie au tableau, crayon visible, profondeur, jingle, ambiances et bruitages ElevenLabs (DEC-065), personnages qui parlent et clignent ; effets réservés aux ouvertures de vidéo et de chapitre (DEC-061).
3. **Animations vectorielles** (DEC-059, 061, 062) : chaque calcul de capitalisation, d'actualisation, d'annuité ou de prix d'obligation se déroule en Manim (frise des flux, somme géométrique qui se replie, courbe des taux) ; seulement là où cela aide à comprendre.
4. **Cartes de chapitre animées** et fondus entre chapitres (idée de DEC-080 pour les compilations), une seule salutation, gros logo une seule fois.
5. **Plan d'ouverture animé** (DEC-064, 070) : prompt et image de départ demandés à JG pour chaque vidéo, intégré dès réception (rendu en deux temps, voix en cache, PR #122).
6. **Images d'abord** (DEC-052, 063) : Pixabay d'abord, prompt ChatGPT complet par image seulement si rien ne convient (DEC-056).
7. **Voix** : Qwen3 (FR) et Chatterbox (EN), débit 0,9, morceaux d'au moins quatre mots commençant par une majuscule (DEC-044), aucun sigle prononcé, clôture au tutoiement ; -14 LUFS.
8. **Pièges connus** : police Comic Neue sans Σ, ≈, √, ≤, →, × ni indices Unicode (écrire en mots ou en formule) ; énoncé d'exercice de deux lignes au plus ; ffmpeg 8 du runner (commandes découpées, issue #88) ; ne pas pousser pendant un rendu ; une branche de rendu par vidéo.
9. **Livraison** (DEC-075) : dossier `actu-basics/parcours-actuariel/video-NN-<titre>/` dans la bibliothèque (vidéos FR et EN, sous-titres, miniatures, fiches-résumés PDF, fiche de mise en ligne, `shorts/` avec 3 à 5 Shorts sans logo, DEC-071), date au calendrier global (DEC-081) et annonce sur #88.
10. **Contrôle** : chaque nombre recalculé par `verifier` ; relecture des faits externes (examens, organismes) avant rendu ; rien n'est publié sans JG.

À chaque vidéo livrée, ajouter ici ce qu'elle a appris (section 6), pour que la suivante fasse mieux.

## 5. Programmation (proposition, DEC-081)

- **Vidéo longue** : un jour fixe pour le parcours, proposé le **vendredi** (FR 10 h, EN 16 h, heure de Bruxelles), une vidéo par semaine dès qu'elle est validée. Le dimanche reste au Parcours statistique et le mercredi aux vidéos hors parcours (Excel…).
- **Shorts** : trois par vidéo, du **samedi au lundi à 12 h (FR) et 20 h (EN)**, pour ne pas tomber à la même heure que les Shorts du Parcours statistique (mar.–ven. 18 h) et d'Excel (sam. et lun. 18 h).
- **Première date possible** : vendredi 08/01/2027 pour la vidéo 1 ; puis une vidéo par vendredi dans l'ordre du tableau de la section 2, si JG la valide d'ici là ; la date exacte entre au calendrier à la livraison.
- **Anciennes vidéos** : elles restent en ligne jusqu'à la sortie de leur refonte ; JG décide ensuite de les passer en privé ou non (registre `contenus/registre-publications.yaml`).

## 6. Ce que chaque vidéo a appris

(À compléter à chaque livraison.)

## 7. Suite du parcours : des fondamentaux à la formation complète d'actuaire (27/12/2026)

**Demande de JG (27/12/2026)** : compléter le programme pour qu'il soit le plus complet possible, comme un cursus universitaire. **Statut : suite proposée par le fil « Présenter le programme de chaque parcours », à valider par JG.** Les vidéos 1 à 20 (produites) ne changent pas.

Références comparées le 27/12/2026 :
- Society of Actuaries (SOA), parcours ASA : P, FM ([programme de février 2027](https://www.soa.org/globalassets/assets/files/edu/2027/spring/syllabi/2027-02-exam-fm-syllabus.pdf)), FAM, SRM, ALTAM ou ASTAM, PA, ATPA, équivalences universitaires (VEE) ;
- Casualty Actuarial Society (CAS) : MAS-I, MAS-II, Exam 5, Exam 6, puis 7, 8 et 9 pour FCAS ;
- baccalauréat en actuariat de l'UQAM (programme 7359) : mathématiques financières, assurance de personnes I et II, distributions de sinistres, modèles de survie, crédibilité, finance actuarielle I et II, solvabilité, retraite, assurance collective, non-vie, économie, comptabilité, gestion financière, laboratoire et stages.

Ce qui manquait après la vidéo 20 : la fin de l'examen FM (duration, convexité, immunisation, swaps), toute la suite de FAM (primes, provisions, plusieurs têtes, plusieurs états, lois composées, crédibilité, tarification, provisionnement), ASTAM, ALTAM, la finance actuarielle (produits dérivés), la solvabilité et le cadre canadien, la retraite, l'assurance collective, l'économie et la comptabilité (VEE), la pratique sur données et le professionnalisme.

| N° | Vidéo | Examens et cours visés | Prérequis |
|---:|---|---|---|
| | **A1 fin · Terminer l'examen FM** | | |
| 21 | Duration de Macaulay et duration modifiée : mesurer la sensibilité aux taux | FM | 7, Mathématiques 5 |
| 22 | Convexité et approximation de la variation de valeur actuelle | FM | 21, Mathématiques 6 |
| 23 | Adossement des flux et immunisation : Redington et immunisation complète | FM | 22 |
| 24 | Swaps de taux d'intérêt : taux de swap et valeur de marché | cours universitaires (Laval ACT-1001, Montréal ACT 2243), FSA INV ; hors FM 2027 (section 10) | 7 |
| 25 | Les déterminants des taux d'intérêt : inflation, risque de défaut, liquidité et politique monétaire | cours universitaires (Laval ACT-1001, Montréal ACT 2243), FSA INV ; hors FM 2027, sauf taux réel et inflation en définition (section 10) | 4 |
| 26 | Problèmes de synthèse type examen FM | FM (sujets 1 à 5 ; 24 et 25 hors examen) | 2 à 7, 21 à 25 |
| | **A3 et A4 · Assurance vie (FAM, partie vie)** | | |
| 27 | Âges fractionnaires : répartition uniforme des décès et force constante | FAM | 18 |
| 28 | Tables sélectes et tables ultimes | FAM | 27 |
| 29 | Primes nettes : principe d'équivalence, primes annuelles et fractionnées | FAM | 19, 20 |
| 30 | Variable de perte, prime au percentile et primes brutes avec frais | FAM | 29 |
| 31 | Provisions mathématiques : méthodes prospective et rétrospective | FAM | 30 |
| 32 | Récurrence des provisions, profit annuel et équation de Thiele | FAM, ALTAM | 31, Mathématiques 17 |
| 33 | Contrats sur deux têtes : vie conjointe et dernier survivant | FAM, ALTAM | 20 |
| 34 | Modèles à plusieurs états et décréments multiples | FAM, ALTAM | 32, Mathématiques 18 |
| 35 | Problèmes de synthèse type FAM, partie vie | FAM (sujets 6 à 10) | 18 à 20, 27 à 34, 60 à 62, 99 à 103 |
| | **A5 à A7 · Assurance non-vie (FAM, partie non-vie, et Exam 5)** | | |
| 36 | Lois de sinistres de l'assureur : familles, queues, mélanges et transformations | FAM, MAS-I | 10, Probabilités 18, 22 |
| 37 | Par perte ou par paiement : effet d'une franchise sur la fréquence et la sévérité | FAM | 13, 36 |
| 38 | Lois de fréquence des classes (a, b, 0) et (a, b, 1) | FAM | 9 |
| 39 | Modèle collectif : loi composée, récurrence de Panjer et approximations | FAM | 12, 38, Probabilités 33 |
| 40 | Réassurance et prime stop-loss | FAM | 39 |
| 41 | Crédibilité de fluctuation limitée | FAM, MAS-II | 12, Probabilités 12 |
| 42 | Crédibilité bayésienne et crédibilité de Bühlmann | ASTAM, MAS-II, Exam 5 (pas FAM, section 10) | 41, Probabilités 13, 18 |
| 43 | Crédibilité de Bühlmann-Straub et estimation empirique | ASTAM, MAS-II, Exam 5 (pas FAM, section 10) | 42 |
| 44 | Tarification non-vie : exposition, tendance, développement et prime indiquée | FAM, Exam 5 | 13, 39 |
| 45 | Provisionnement : triangle de développement et Chain Ladder | FAM, Exam 5 | 44 |
| 46 | Bornhuetter-Ferguson et Cape Cod | FAM, Exam 5 | 45 |
| 47 | Estimer avec des données tronquées et censurées | FAM, ASTAM | 15, 37 |
| 48 | Problèmes de synthèse type FAM, partie non-vie | FAM (sujets 1 à 6) | 36 à 47, 60 à 62, 110 |
| | **Après FAM · ASTAM et ALTAM** | | |
| 49 | Mesures de risque : VaR, TVaR et valeurs extrêmes | ASTAM, Exam 9 | 36, Statistique 89 |
| 50 | Théorie de la ruine : modèle de Cramér-Lundberg et coefficient d'ajustement | ASTAM, MAS-I | 39, Probabilités 39 |
| 51 | Choisir un modèle de sinistres : vraisemblance, AIC, BIC et validation | ASTAM | 17, 47 |
| 52 | Tarifer avec des modèles linéaires généralisés | Exam 5, Exam 8, PA | 44, Statistique 58, 59 |
| 53 | Incertitude des provisions : modèle de Mack et bootstrap | Exam 7, ASTAM | 46, Statistique 61 |
| 54 | Tables prospectives et amélioration de la mortalité : le modèle de Lee-Carter | cours universitaires, master (Waterloo ACTSC 454) ; pas ALTAM (section 10) | 28, 118 |
| 55 | Profit testing : flux, marges et valeur actuelle des profits | ALTAM | 32 |
| 56 | Mathématiques des régimes de retraite : prestations définies, salaires et coût normal | ALTAM | 34 |
| 57 | Rentes variables et garanties : les options cachées dans les contrats | ALTAM | 55, 61 |
| 58 | Problèmes de synthèse type ALTAM | ALTAM | 32 à 34, 54 à 57 |
| 59 | Problèmes de synthèse type ASTAM | ASTAM | 41 à 43, 47, 49 à 53 |
| | **Finance actuarielle** | | |
| 60 | Produits dérivés : contrats à terme, options et parité call-put | FAM sujet 6, finance actuarielle I, métiers quantitatifs ; à regarder après 34 et avant 35 (section 10) | 7 |
| 61 | Évaluer une option : le modèle binomial | FAM sujet 6, finance actuarielle I ; avant 35 (section 10) | 60 |
| 62 | Le modèle de Black-Scholes et les grecques | FAM sujet 6, finance actuarielle II ; avant 35 (section 10) | 61 ; démonstration : Probabilités 46 |
| 63 | Couvrir un risque de marché : couverture delta et adossement dynamique | finance actuarielle II, ALTAM | 62 |
| | **Solvabilité, cadre canadien, retraite et assurance collective** | | |
| 64 | Capital et solvabilité : capital économique et agrégation des risques | mathématiques de la solvabilité, Exam 9 | 49, Statistique 76 |
| 65 | IFRS 17 : mesurer un contrat d'assurance et sa marge sur services contractuels | Exam 6C, pratique | 31, 45 |
| 66 | Le cadre canadien : TSAV, TCM et normes de l'Institut canadien des actuaires | Exam 6C, pratique | 64 |
| 67 | Gestion des risques d'entreprise et ORSA | pratique, ERM | 64 |
| 68 | Régimes de retraite au Canada : capitalisation, solvabilité et IAS 19 | retraite | 56 |
| 69 | Assurance collective : invalidité, santé et assurance vie de groupe | assurance collective | 34, 44 |
| | **Économie, comptabilité et finance (VEE)** | | |
| 70 | Microéconomie pour l'actuaire : offre, demande, assurance et sélection adverse | VEE Économie | 1 |
| 71 | Macroéconomie : inflation, croissance, taux directeurs et cycle | VEE Économie | 25 |
| 72 | Comptabilité : lire le bilan et le compte de résultat d'un assureur | VEE Comptabilité et finance | 1 |
| 73 | Finance d'entreprise : coût du capital, modèle d'évaluation des actifs financiers et choix d'investissement | VEE Comptabilité et finance | 6, 72 |
| | **Pratique et métier** | | |
| 74 | Projet de tarification sur données en Python ou en R | PA, ATPA | 52, Statistique 93, 94 |
| 75 | Professionnalisme, déontologie et communication de l'actuaire | APC, cours sur le professionnalisme | 1 |
| 76 | Projet de fin de parcours : le contrat d'épargne-pension de Marvette, de la tarification à la solvabilité | synthèse | 1 à 75 |

Total du parcours : **76 vidéos**. Avec les Parcours probabilités (examen P), statistique (SRM, MAS-I, MAS-II, VEE Statistique mathématique) et mathématiques, cela couvre les examens préliminaires de la SOA et de la CAS, les cours d'un baccalauréat en actuariat et une introduction à chaque spécialité. Ce qui reste hors du parcours : l'approfondissement complet des examens de fellowship (FSA, FCAS 7 à 9), qui dépend de la spécialité choisie et pourra faire l'objet d'un parcours par spécialité ; le diplôme et les stages eux-mêmes. Les blocs VEE (70 à 73) pourront devenir le futur Parcours finance (DEC-114).

## 8. Volet master : actuariat avancé (vidéos 77 à 94)

**Statut : volet master proposé le 27/12/2026 par le fil « Présenter le programme de chaque parcours », à la suite de la question de JG (« On pouvait même aller jusqu'au master universitaire non ? »), à valider par JG.** Ce volet est séparé du volet baccalauréat, qui n'est pas encore validé non plus ; il se regarde après lui.

Comparé au contenu habituel d'une maîtrise en actuariat (au Canada, par exemple à l'Université Laval, à l'UQAM ou à l'Université de Montréal ; en France, les masters d'actuariat comme ceux de l'ISFA ou de l'ENSAE) et aux examens de fellowship (FSA, FCAS) et au titre CERA : théorie du risque, dépendance, mortalité stochastique, évaluation cohérente avec le marché, Solvabilité II, modèles de taux, crédit, réassurance et catastrophes, apprentissage automatique, provisionnement stochastique, gestion des risques d'entreprise et mémoire.

| N° | Titre (FR) | Title (EN) | Prérequis |
|---:|---|---|---|
| 77 | Ordres stochastiques et comparaison des risques | Stochastic orders and comparing risks | 49, Probabilités 28 |
| 78 | Dépendance des risques en assurance : copules, agrégation et risque systémique | Dependence between insurance risks: copulas, aggregation and systemic risk | 64, Statistique 76 |
| 79 | Mortalité stochastique : modèle de Cairns-Blake-Dowd et risque de longévité | Stochastic mortality: the Cairns-Blake-Dowd model and longevity risk | 54, Statistique 137 |
| 80 | Évaluation cohérente avec le marché des passifs d'assurance et des options cachées | Market-consistent valuation of insurance liabilities and embedded options | 57, 62, Probabilités 54 |
| 81 | Solvabilité II : meilleure estimation, formule standard et modèle interne | Solvency II: best estimate, standard formula and internal models | 64, 80 |
| 82 | Générateurs de scénarios économiques et gestion actif-passif stochastique | Economic scenario generators and stochastic asset-liability management | 23, 83 |
| 83 | Modèles de taux d'intérêt : Vasicek, Cox-Ingersoll-Ross, Hull-White et modèle de marché | Interest rate models: Vasicek, Cox-Ingersoll-Ross, Hull-White and the market model | 62 ; théorie : Probabilités 55 |
| 84 | Risque de crédit et dérivés de crédit | Credit risk and credit derivatives | 83, Probabilités 52 |
| 85 | Réassurance avancée et transfert alternatif de risque : obligations catastrophe et titrisation | Advanced reinsurance and alternative risk transfer: catastrophe bonds and securitization | 40, 49 |
| 86 | Assurance des catastrophes naturelles et modélisation des événements extrêmes | Natural catastrophe insurance and extreme event modeling | 85, Statistique 89 |
| 87 | Tarification par apprentissage automatique : modèles de boosting, réseaux et équité | Machine learning pricing: boosting, neural networks and fairness | 52, Statistique 84, 140 |
| 88 | Provisionnement stochastique avancé : modèles bayésiens et modèles individuels de sinistres | Advanced stochastic reserving: Bayesian and individual claims models | 53, Statistique 132 |
| 89 | Crédibilité avancée : modèles hiérarchiques et lien avec les modèles mixtes | Advanced credibility: hierarchical models and the link with mixed models | 43, Statistique 134 |
| 90 | Santé et invalidité : modèles multi-états avancés | Health and disability: advanced multistate models | 34, Statistique 136 |
| 91 | Retraite : financement stochastique et gestion actif-passif d'un régime | Pensions: stochastic funding and plan asset-liability management | 68, 82 |
| 92 | Gestion des risques d'entreprise avancée : allocation du capital et appétit pour le risque | Advanced enterprise risk management: capital allocation and risk appetite | 67, 78 |
| 93 | Projet de science des données actuarielle sur un vrai jeu de données public | Actuarial data science project on a real public dataset | 87, 88 |
| 94 | Mémoire de master en actuariat | Master's thesis in actuarial science | 77 à 93 |

Total du volet : **18 vidéos**. Qui enseigne quoi : les copules sont présentées en Statistique (76) et appliquées ici (78) ; les modèles de taux reposent sur la théorie des Probabilités (55) ; les valeurs extrêmes viennent de la Statistique (89). Le volet baccalauréat traite le cadre canadien (64 à 66) ; ce volet ajoute Solvabilité II, le cadre européen.

## 9. Compléments issus du cours « Session 1 » de JG (vidéos 95 à 105, 27/12/2026)

**Demande de JG (27/12/2026)** : chaque notion du programme de première session qu'il a transmis doit être traitée dans l'un de nos parcours. Ce programme comprend les cours ACT-1000 « Introduction à l'actuariat I » (assurance de personnes et assurance de dommages) et ACT-1001 « Mathématiques financières ». **Statut : volet baccalauréat validé par JG le 27/12/2026 ; ces ajouts suivent la même règle.** Ces vidéos appartiennent au volet baccalauréat malgré leur numéro, et la colonne « Place » dit après quelle vidéo les regarder.

Comparaison notion par notion : `docs/parcours/couverture-cours-session-1.md`. Pour ACT-1001, le plan couvrait déjà les mesures d'intérêt, les rentes, les prêts, les obligations, la structure à terme, la duration, la convexité, l'immunisation et les positions sur produits dérivés (vidéos 2 à 7, 21 à 26 et 60). Il manquait les rendements pondérés, le refinancement d'un prêt, les obligations remboursables par anticipation ou en série et l'évaluation d'une action. Pour ACT-1000, seules la réassurance (40), l'assurance collective (69) et la retraite (68) étaient prévues. Il manquait les produits, le contrat, la souscription et l'assurance de dommages. La réassurance du chapitre 21 reste à la vidéo 40, qui commence par ses notions de base.

| N° | Vidéo | Notions détaillées | Place | Prérequis |
|---:|---|---|---|---|
| 95 | Mesurer le rendement d'un placement : TRI, VAN, taux pondéré en dollars et taux pondéré dans le temps | équation du taux de rendement interne, conditions d'unicité (une seule alternance de signe des flux, solde du projet) et cas de plusieurs solutions ; valeur actualisée nette ; comparer deux investissements selon le TRI puis selon la VAN, et pourquoi ils peuvent diverger ; taux de réinvestissement ; taux pondéré en dollars, exact puis approché (formule simple) ; taux pondéré dans le temps, sur base annuelle ; méthode du portefeuille et méthode de l'année d'investissement | après 6 | 3, 6 |
| 96 | Refinancer un prêt : pénalité, dernier versement réduit ou majoré et fonds d'amortissement | solde rétrospectif, prospectif et récursif ; décomposition d'un versement en capital et intérêts ; tableau d'amortissement à taux variable, à versements variables, à capital constant ou intérêts seuls ; révision du tableau si les termes changent ; dernier versement réduit (« drop ») ou majoré (« balloon ») ; renouvellement : comparer deux institutions avec pénalité financée (comparer les versements) ou non (comparer les taux annuels en pourcentage) ; fonds d'amortissement | après 6 | 6 |
| 97 | Obligations remboursables par anticipation, obligations en série et effet de l'impôt | prix, valeur comptable, valeur marchande ; prime et escompte, amortissement de la prime et accumulation de l'escompte, tableau d'amortissement d'une obligation ; prix entre deux coupons ; obligation remboursable par anticipation : prix et rendement selon la date de rachat, règle du pire cas pour l'investisseur ; obligations échéant en série (formule de Makeham) ; effet de l'impôt sur le rendement effectif | après 7 | 7 |
| 98 | Évaluer une action : modèles de dividendes de Gordon et de Walter et structure financière d'une entreprise | valeur d'une action par les dividendes prévus ; modèle de Gordon à croissance constante, à deux phases ; modèle de Walter (rendement interne contre coût du capital) ; dette et capitaux propres, effet de levier ; positions longues et courtes sur une action et sur un contrat à terme, profit à l'échéance | après 7 | 5, 7 |
| 99 | Les produits d'assurance vie : temporaire, vie entière, universelle, ajustable et mixte | raison d'être de l'assurance de personnes, rôle de la loi des grands nombres, risques couverts ; temporaire, vie entière, universelle, ajustable, mixte ; valeurs de rachat et leurs usages (avance, libération, prolongation) ; participation aux bénéfices ; garanties complémentaires : exonération de primes, rente d'invalidité, mort et mutilation accidentelles, garantie d'assurabilité, prestations anticipées, garantie pour autres assurés ; maladies graves | après 1 | 1 |
| 100 | Le contrat d'assurance de personnes : parties, bénéficiaires, prise d'effet, exclusions et indemnisation | notions légales d'un contrat ; titulaire, assuré, bénéficiaire, intérêt assurable ; bénéficiaire révocable ou irrévocable et conséquences ; proposition, entente conditionnelle, prise d'effet, délai de grâce, remise en vigueur, droit d'annulation ; exclusions, suicide, disparition, attentats, décès simultanés ; prestations, pièces requises, délais, options de règlement, traitement fiscal ; modes de paiement de la prime | après 99 | 99 |
| 101 | Souscription : sélection, classification des risques, tarification et antisélection | risque, aversion au risque et risque assurable ; assurabilité ; proposition et déclarations ; sélection et classification (standard, majoré, refusé) ; mortalité attendue d'une population et lien entre mortalité et prime ; antisélection et ses remèdes ; problématiques actuelles (génétique, données massives) | après 100 | 1, 99, 100 |
| 102 | Accident et maladie : invalidité, frais médicaux et maladies graves | types de contrats ; assurance invalidité (définition de l'invalidité, délai de carence, durée des prestations, coordination) ; frais médicaux, soins dentaires et voyage ; maladies graves ; différences entre individuel et collectif, transition vers la vidéo 69 | après 101 | 101 |
| 103 | Retraite et épargne au Canada : paliers, rentes assurées, REER, FERR et CELI | remplacement du revenu et paliers d'un système équilibré (régimes publics, régimes d'employeur, épargne personnelle) ; rentes assurées (viagère, certaine, réversible) ; régime enregistré d'épargne-retraite, fonds enregistré de revenu de retraite et compte d'épargne libre d'impôt : fonctionnement, plafonds, fiscalité ; les sigles restent à l'écran, la voix dit leur nom complet | après 102 | 3, 5, 99 |
| 104 | L'assurance de dommages et l'assurance automobile : régime public, régime privé et tarification | risques du secteur, historique, principes (indemnité, subrogation), assurance, garantie et contrat d'entretien, obligations d'assurance, organismes du secteur ; différences avec l'assurance de personnes ; assurance automobile : régime public des dommages corporels et régime privé des dommages matériels au Québec ; prime, équité, variables de tarification, relativités, enregistrement des taux | après 103 | 1, 13 |
| 105 | Assurance habitation et responsabilité civile | risques couverts, définition de la résidence, types de contrats (formules de base, étendue, tous risques) ; exclusions, limitations, franchises, avenants ; indemnisation (valeur à neuf, valeur dépréciée) ; variables de tarification en habitation ; responsabilité civile : définition, Code civil, preuves, intervenants, couverture, indemnités, contrat | après 104 | 104 |

**Exigence de qualité (DEC-133, JG, 27/12/2026)** : chaque notion est expliquée « à la perfection », pas à pas, avec une animation vectorielle de haut niveau. Toute région d'intégration ou de sommation, à deux ou trois variables, se construit à l'écran en vectoriel. Les bandes ou les tranches balaient la région au rythme de la voix, et une région à trois variables tourne en perspective. Chaque intégrale ou somme double est calculée dans les deux ordres (consigne de JG du 06/12/2026). Le domaine d'une fonction de deux ou trois variables est tracé, pas seulement décrit. Sur le site, chaque leçon de ce type a son animation interactive : un curseur déplace la bande et un bouton change l'ordre d'intégration.

## 10. Compléments du contrôle approfondi (vidéos 106 et suivantes, 27/12/2026)

**Demande de JG (27/12/2026)** : un Parcours actuariel « extrêmement complet ». **Statut : compléments proposés par le contrôle du 27/12/2026, à confirmer par JG.** Les vidéos 1 à 20 (produites) et 21 à 26 (en production) gardent leur numéro, leur titre et leur contenu ; seules les étiquettes d'examen fausses sont corrigées. Comme pour la section 9, les nouvelles vidéos gardent un numéro à la suite, et la colonne « Place » dit après quelle vidéo les regarder.

Le plan a été comparé objectif par objectif aux programmes de la Society of Actuaries (FM de février 2027, FAM de février 2027, ALTAM et ASTAM d'octobre 2026, SRM, PA, ATPA, VEE, FSA), de la Casualty Actuarial Society (MAS-I, MAS-II, Exam 5, Exam 6C, Exams 7 à 9, PCPA), de l'Institut canadien des actuaires (agrément universitaire, modules ACIA, examen Capstone) et aux baccalauréats et maîtrises en actuariat de Laval, de l'UQAM (programme 7359), de Montréal, de Concordia et de Waterloo. Sources, liens et constats détaillés : `docs/parcours/controle-programmes-2026-12-27.md`. Programme détaillé de chaque vidéo dans l'ordre de visionnage : `docs/parcours/programme-detaille-actuariat.md`.

### Étiquettes d'examen corrigées

Les programmes 2026-2027 ont bougé : une fiche mal étiquetée trompe un candidat. Les cellules « Examens et cours visés » du tableau de la section 7 sont corrigées en conséquence ; aucun numéro ne change.

| Vidéo | Étiquette d'avant | Constat | Étiquette corrigée | Ordre de visionnage |
|---|---|---|---|---|
| 24 (swaps) | FM | Les swaps ne figurent plus dans les objectifs de FM 2027 (cinq sujets seulement) | cours universitaires (Laval ACT-1001, Montréal ACT 2243), FSA INV ; hors FM 2027 | inchangé ; contenu universitaire gardé |
| 25 (déterminants des taux) | FM | FM 2027 ne garde le taux réel et l'inflation qu'en définition (sujet 1) | cours universitaires, FSA INV ; hors FM 2027 sauf la définition du taux réel | inchangé ; contenu universitaire gardé |
| 26 (synthèse FM) | FM | Doit suivre les cinq sujets de FM 2027 | FM, sujets 1 à 5 ; si un problème porte sur les swaps ou les déterminants des taux, il est marqué « hors FM 2027 » | inchangé |
| 42, 43 (Bühlmann, Bühlmann-Straub) | FAM, MAS-II, ASTAM | FAM 2027 ne retient que la crédibilité de fluctuation limitée (sujet 4) | ASTAM (sujet 5), MAS-II (A), Exam 5 (A) ; pas FAM | inchangé |
| 54 (Lee-Carter) | ALTAM | Absent des objectifs d'ALTAM d'octobre 2026 | cours universitaires, master (Waterloo ACTSC 454) | après 118 (mortalité d'expérience), qui devient un prérequis |
| 60, 61, 62 (options) | finance actuarielle I et II | Sujet 6 de FAM 2027 « Option Pricing Fundamentals » (2,5 à 7,5 %) : calls, puts, parité call-put, modèle binomial, Black-Scholes, couverture delta | FAM sujet 6, finance actuarielle I et II | **avancées : après 34 (et 108, 109), avant la synthèse FAM 35** ; 63 reste dans le bloc finance. Pour 62, la formule et la couverture delta suffisent à FAM ; la démonstration par Probabilités 46 se regarde plus tard si besoin |
| 35, 48 (synthèses FAM) | FAM | Il leur manquait les sujets 6 (options) et 7 (produits) | FAM, sujets 6 à 10 pour 35, sujets 1 à 6 pour 48 | prérequis complétés : 60 à 62 et 99 à 103 pour 35 ; 60 à 62 et 110 pour 48 |
| 95 (en partie) | (aucune) | La méthode de l'année d'investissement est exclue du manuel de FM 2027 | « Université (Laval ACT-1001), hors FM » pour ce chapitre ; le reste de 95 vise FM sujets 1 et 5 | inchangé |
| 97 (en partie) | (aucune) | Le prix d'une obligation entre deux coupons est exclu de FM 2027 ; l'effet de l'impôt n'y figure pas | « Université (Laval ACT-1001), hors FM » pour ces chapitres ; obligation remboursable par anticipation : FM sujet 4 | inchangé |

### Nouvelles vidéos (106 à 127)

| N° | Vidéo | Notions détaillées | Examens et cours visés | Place | Prérequis |
|---:|---|---|---|---|---|
| 106 | Rentes et assurances fractionnées : les approximations de Woolhouse | formule de Woolhouse à deux termes, puis à trois termes avec la force de mortalité ; rentes viagères, temporaires et différées payables m fois par an ; comparaison avec la répartition uniforme des décès (fonctions α(m) et β(m)) ; primes fractionnées ; précision mesurée sur une table | FAM 9, ALTAM 2b | après 29 | 20, 27, 29 |
| 107 | Risque aggravé et provisions nettes modifiées | surmortalité par majoration d'âge, par ajout constant à la force de mortalité, par multiple constant du taux de décès ; prime d'un risque aggravé ; provisions brutes, nettes et nettes modifiées ; prime nivelée modifiée, méthode de la prime temporaire d'un an (Full Preliminary Term), zillmérisation | FAM 10c, 10e | après 31 | 31, 101 |
| 108 | Estimer un modèle à plusieurs états : intensités de transition et tables à décréments associées | intensités constantes par morceaux ; vraisemblance à partir des temps d'exposition et des nombres de transitions ; estimateur du maximum de vraisemblance et intervalle de confiance asymptotique ; Chapman-Kolmogorov en temps discret ; construire et déconstruire une table à décréments multiples à partir des tables à décrément simple associées | ALTAM 1g, 1h, 1i | après 34 | 15, 34, Statistique 86, Mathématiques 18 |
| 109 | Soins de longue durée et résidences de soins continus (CCRC) | modèle de Markov (autonome, soins, décès) ; équations de Kolmogorov progressives résolues pas à pas ; primes et provisions d'états, équation de Thiele multi-états ; contrats de résidence de soins continus de types A, B et C ; hétérogénéité de la mortalité | ALTAM 1b, 2c, 2d | après 108 | 34, 108, Mathématiques 17 |
| 110 | Limites accrues, facteurs de franchise, ratio d'élimination des pertes et inflation | ratio d'élimination des pertes ; effet de l'inflation sur une franchise et une limite ; facteur de limites accrues ; facteur de franchise ; coassurance et perte maximale couverte, ordre d'application | FAM 1c, ASTAM 3b, 3c, Exam 5 A.4 | après 37 | 37 |
| 111 | Discrétiser une loi de sévérité avant la récurrence de Panjer | méthode d'arrondi ; appariement local des moments ; choix du pas ; erreur commise ; application à une loi composée | ASTAM 2b | après 39 | 39 |
| 112 | Simulation stochastique actuarielle : charge totale, réassurance et provisions par Monte-Carlo | simuler le nombre puis les montants ; estimer moyenne, quantiles et prime stop-loss ; erreur de Monte-Carlo et intervalle ; graine et reproductibilité ; réduction de variance ; comparaison avec Panjer et l'approximation normale | Laval ACT-2001, ASTAM 2, PA | après 111 | 39, 111, Statistique 61, 96, 97 |
| 113 | Préparer les données de tarification : années, mise au niveau des primes et indication de taux | années civile, de police, d'accident et de déclaration ; primes souscrites, acquises et en vigueur ; mise au niveau des taux actuels (méthode du parallélogramme, extension des primes) ; audit de prime ; frais fixes et variables, profit et aléas ; méthodes de la prime pure et du ratio de sinistres ; méthode du ratio de sinistres attendu ; quatre principes de tarification | FAM 5, Exam 5 A.1 à A.3 | après 44 | 44 |
| 114 | Différentiels de classification, relativités et rééquilibrage | relativités par classe et par territoire ; méthode de la prime pure et méthode du ratio de sinistres pour les relativités ; effet de compensation (off-balance) et rééquilibrage (balancing back) ; franchises et limites dans la grille ; lien avec les modèles linéaires généralisés (52) | ASTAM 6e, Exam 5 A.4 | après 113 | 110, 113 |
| 115 | Provisionnement : sinistres en suspens, Berquist-Sherman, Benktander et facteur de queue | facteur de queue ; diagnostics d'un triangle ; développement des sinistres en suspens ; ajustements de Berquist-Sherman (provisions dossier par dossier, vitesse de règlement) ; méthode de Benktander ; méthode fréquence-sévérité déterministe | Exam 5 B.1, B.2 | après 46 | 46 |
| 116 | Frais de règlement, sauvetage et subrogation, réassurance et contrôle réel contre attendu | frais de règlement imputables et non imputables (ALAE, ULAE ; les sigles restent à l'écran) ; méthode classique du ratio payé sur payé ; triangles de sauvetage et de subrogation ; provisions brutes, cédées et nettes ; contrôle réel contre attendu entre deux évaluations | Exam 5 B.3 | après 115 | 115 |
| 117 | Provisionnement statistique : Poisson, Poisson surdispersé, fréquence-sévérité et méthode bayésienne | modèle de Poisson des incréments et son lien avec Chain Ladder ; Poisson surdispersé et paramètre de dispersion ; erreur de prédiction ; modèle fréquence-sévérité stochastique ; méthode bayésienne et lien avec Bornhuetter-Ferguson | ASTAM 6a, 6b, Exam 7 | après 53 | 52, 53, Statistique 58, 70 |
| 118 | Mortalité d'expérience : exposition, Nelson-Aalen, graduation et rapport réel sur attendu | expositions initiale et centrale ; estimateurs bruts ; Kaplan-Meier (rappel) et Nelson-Aalen ; graduation (Whittaker-Henderson, ajustement de Gompertz-Makeham) ; tests de lissage ; rapport réel sur attendu ; hétérogénéité de la mortalité | Waterloo ACTSC 454, ALTAM 1a | après 117, avant 54 | 18, 28, 47, Statistique 80 |
| 119 | Gains par source et délai de récupération actualisé | profit attendu et profit réel ; décomposition du gain par source (intérêt, mortalité, frais, rachats) et effet de l'ordre ; délai de récupération actualisé ; rappel de la signature de profit, de la VAN et du TRI ; provisions fixées par profit testing | ALTAM 4b, 4c | après 55 | 32, 55 |
| 120 | Assurance vie universelle : valeur de compte, types A et B et garanties de non-déchéance | prime souple, intérêt crédité, coût de l'assurance sur le montant net au risque, frais ; récurrence de la valeur de compte ; type A (capital constant) et type B (capital plus valeur de compte) ; valeur et frais de rachat ; garantie de non-déchéance et sa provision ; profit testing sous meilleure estimation et sous stress | ALTAM 6, Laval ACT-1000 | après 119 | 55, 99, 119 |
| 121 | Laboratoire 1 en tableur et en R : mathématiques financières | tableau d'amortissement, prix et valeur comptable d'une obligation, taux de rendement interne par valeur cible, duration, convexité et immunisation d'un portefeuille, construits en Excel puis en R ; vérification d'un calcul à la main ; fichiers rendus comme au Capstone | UQAM ACT2035, Montréal ACT 3282, Capstone ICA | après 26 | 26, 95 à 97, Statistique 93, Parcours Excel |
| 122 | Laboratoire 2 en tableur et en R : vie et non-vie | table de mortalité, primes et provisions récursives, profit test complet ; triangle, Chain Ladder et Bornhuetter-Ferguson ; simulation d'une charge totale ; documentation et contrôle des fichiers | UQAM ACT3035, Montréal ACT 3282, Capstone ICA, PCPA | après 120 | 46, 55, 112, 120, Statistique 93, 94 |
| 123 | Théorie du portefeuille et investissements : Markowitz, frontière efficiente et couverture | rendement et risque d'un portefeuille ; variance à deux actifs et diversification ; frontière efficiente, portefeuille de variance minimale, droite de marché des capitaux, ratio de Sharpe ; lien avec le modèle d'évaluation des actifs financiers (73) ; efficience des marchés ; couverture par contrats à terme ; risque de change | Laval ACT-1006, ACT-2011, Montréal ACT 2243, ACT 3253, Waterloo ACTSC 372, FSA INV 101 | après 73 | 60, 73 |
| 124 | Communication actuarielle : note technique, rapport et présentation à un non-spécialiste | public et objectif ; structure d'un rapport (résumé, données, hypothèses, méthodes, résultats, limites, sensibilités) ; note de tarification ; lettre d'opinion ; présenter un chiffre, un graphique et son incertitude ; normes de pratique sur les communications | Module ACIA 1, FSA DMAC, FAP, Exam 5 B.3, SFU ACMA 360W | après 75 | 74, 75 |
| 125 | Préparer le Capstone de l'ICA et le PCPA de la CAS : projet long terme et méthode de l'examen ouvert | format du Capstone (section commune de 4 h, section spécialisée de 2 h, court terme ou long terme, réponses en texte, en R ou en Excel) ; format du PCPA (examen de 2 h et projet de deux semaines) ; projet long terme sur un contrat d'Actu-Basics Assurance (entreprise fictive) ; gestion du temps, documentation, justification des hypothèses | Capstone ICA, CAS PCPA | après 124 | 74, 122, 124 |
| 126 | Changement climatique et risques émergents | risques physiques et de transition ; scénarios climatiques ; non-stationnarité des valeurs extrêmes ; tests de résistance climatiques ; risques émergents (cyber, pandémie) ; effets sur la tarification, les provisions et le capital | maîtrise UQAM, ICA, CAS Exam 9 A | volet master, après 86 | 86, Statistique 89 |
| 127 | Tarification par expérience et tarification individuelle | crédibilité de l'expérience d'un assuré ; facteur d'expérience ; plans rétrospectifs (prime de base, facteurs, minimum et maximum) ; franchises de grands comptes ; tarification en excédent ; classification avancée | CAS Exam 8 | volet master, après 89 | 43, 89, 110 |

### Notions ajoutées à des vidéos prévues

Ces notions n'ont pas besoin d'une vidéo à elles : elles sont nommées, définies et exercées dans une vidéo déjà prévue (titre inchangé). Les vidéos produites (1 à 20) ne sont pas refaites ; ce qui leur manque est repris dans une vidéo suivante.

- **27** : approximations d'accélération des sinistres (FAM 9), par exemple $\bar A_x \approx (1+i)^{1/2} \times A_x$ et $A^{(m)}_x \approx (1+i)^{(m-1)/(2m)} \times A_x$ (les vidéos 19 et 20 sont produites).
- **30** : covariance de deux variables de valeur actuelle, par exemple entre une temporaire et un capital différé (FAM 9 ; 19 et 20 sont produites).
- **33** : les deux formulations de la vie conjointe, par variable du statut et par modèle à plusieurs états, et la dépendance des durées de vie (ALTAM 3).
- **35 et 48** : problèmes sur les options (sujet 6 de FAM) et sur les produits (sujet 7, vidéos 99 à 103).
- **37** : ratio d'élimination des pertes et inflation, introduits ici puis développés en 110 (FAM 1c).
- **39** : modèle individuel à côté du modèle collectif, méthode de convolution, approximations normale et log-normale (FAM 2).
- **40** : commencer par le but de la réassurance et ses types de contrats (ACT-1000), puis réassurance proportionnelle et en excédent de sinistre, partage entre assureur et réassureur (FAM 1).
- **43** : Bayes empirique semi-paramétrique (ASTAM 5).
- **44 et 45** : méthode du ratio de sinistres attendu et méthodes de la prime pure et du ratio de sinistres nommées dès 44 (FAM 5), détaillées en 113.
- **47** : données groupées dans la vraisemblance (FAM 3).
- **49** : propriétés d'une mesure de risque cohérente (FAM 2, ASTAM 1).
- **55** : vecteur de profit, marge de profit et provisions par profit testing, puis renvoi à 119 pour les gains par source.
- **56** : méthodes des unités de crédit projetées et des unités de crédit traditionnelles (PUC, TUC), régimes salaire final, moyenne de carrière et moyenne de carrière revalorisée, taux de remplacement, taux de cotisation d'un régime à cotisations définies pour un taux cible (ALTAM 5).
- **57 et 63** : coût du rééquilibrage en temps discret d'une couverture delta des garanties de rentes variables (ALTAM 7).
- **58 et 59** : synthèses ALTAM et ASTAM élargies aux vidéos 106, 108, 109, 118 à 120 (ALTAM) et 110, 111, 114, 117 (ASTAM).
- **66** : examen de la santé financière (FCT), opinion de l'actuaire désigné, réserves pour tremblement de terre, Facility Association et régimes de répartition des risques, régimes publics d'indemnisation automobile, Loi sur les sociétés d'assurances (Exam 6C A, B, C).
- **70 à 73** : les deux VEE (Économie, Comptabilité et finance) correspondent chacune à un cours universitaire d'un trimestre ; ces vidéos sont à faire plus longues, ou dédoublées si JG le souhaite (point ouvert).
- **74** : rendu en R et en Excel avec rapport écrit, comme au Capstone (section court terme) et au projet du PCPA.
- **99** : renvoi à 120 pour la mécanique de la vie universelle ; **101** : renvoi à 107 pour la tarification du risque aggravé ; **104** : renvoi à 114 pour les relativités.

### Ordre : une remarque sur 103 à 105

La colonne « Place » de la section 9 met 99 à 105 juste après la vidéo 1, mais 103 suppose les vidéos 3 et 5 (rentes) et 104 la vidéo 13 (prime pure, franchise). Le programme détaillé suit la colonne « Place » ; chaque vidéo concernée donne le rappel nécessaire. Proposition à confirmer par JG : regarder 103 après 5, et 104 et 105 après 13.

### Hors programme volontaire (et pourquoi)

Règle : ni examen visé par le parcours, ni cours d'un baccalauréat ou d'une maîtrise en actuariat agréés.

- **Réglementation américaine détaillée** (FSA GH 201-U et ILA 201-U, CAS Exam 6US, certificats de l'association des commissaires aux assurances des États-Unis) : juridiction étrangère au public francophone et canadien, et règles qui changent chaque année.
- **Réassurance vie avancée** (FSA CP 341) : cours de fellowship très spécialisé ; la réassurance de base (40) et avancée (85) suffit au baccalauréat et à la maîtrise.
- **Stratégie d'entreprise** (FSA CP 311) : discipline de gestion, pas d'actuariat ; l'ERM (67, 92) couvre la part actuarielle.
- **Lectures des Exams 7 et 8 de la CAS** (articles de recherche datés, révisés à chaque session) : les techniques elles-mêmes sont enseignées (53, 88, 115 à 117, 127), pas les articles.
- **SP9 de l'IFoA** (titre CERA par la CAS) : programme britannique propre ; l'ERM est traité en 67 et 92.
- **Exam 6 Taipei et International de la CAS** : réglementations locales, hors du public visé.
- **Fiscalité et planification successorale** (options de l'UQAM) : discipline voisine ; seuls les régimes enregistrés (103) et l'effet de l'impôt sur un rendement (97) restent.
- **Fellowships complets par domaine** (cours FSA, FCAS 7 à 9) : déjà hors parcours (section 7), révisés chaque année ; ils pourront faire l'objet de parcours par spécialité.

Ces choix sont des jugements, aucune source officielle ne fixe ce qui doit rester hors d'un tel parcours : à confirmer par JG.

Total du parcours : **127 vidéos**, dont 107 au volet baccalauréat (1 à 76, 95 à 125) et 20 au volet master (77 à 94, 126, 127).
