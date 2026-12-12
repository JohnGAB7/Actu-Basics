# Pourquoi un échantillon peut mentir (Lina, Cubo et John)

**Statut : BROUILLON de conception, non validé par JG.**
Playlist « Parcours statistique », vidéo 2 (DEC-045, DEC-053 ; plan : `docs/parcours/parcours-statistique.md`). Titre EN : « Why a sample can lie ». Catalogue : S1.04 en ouverture, puis S1.05, S1.06, S1.07, S1.12. Programme B : bloc B10, unités T02 (qualité des données) et T03 (plans d'échantillonnage). Point de départ : l'épisode classique « 2,4 millions de réponses, et faux » (EP-S1B, validé par JG le 02/12/2026, rendu, jamais publié) ; ses exemples et ses chiffres sont repris, remis au format étudiant (`00_STRATEGY/FORMAT_ETUDIANT.md`) et en manga.

- **Public** : niveau baccalauréat, jusqu'aux bases des examens nord-américains (le poids de sondage 1/π sert directement en actuariat et en économétrie).
- **Prérequis** (vidéo 1, « D'où vient un chiffre ? Données, populations et variables », citée et non refaite) : population, unité statistique, échantillon, variable, observation, taux de sondage, population cible et population couverte, erreur de couverture, types de variables, granularité, exposition. Du lycée : moyenne, proportion, pourcentage.
- **Rien d'autre n'est supposé.** Les combinaisons ne sont enseignées qu'à la vidéo 10 : le déséquilibre fortuit du chapitre 3 est montré par simulation, le calcul exact reste dans `verifier_calculs.py`. La racine carrée de n n'est enseignée qu'à la vidéo 6 : la baisse du bruit est montrée par une courbe, sans formule.
- **Durée visée** : environ 23 minutes, 5 chapitres, 47 pages.
- **Personnages** : Lina (étudiante), Cubo (mascotte), John (mentor actuaire). Entreprise fictive : **Actu-Basics Assurance** (FR) / **Actu-Basics Insurance** (EN), toujours annoncée comme fictive.
- **Décors existants** : `bureau-assurance`, `salle-de-classe`, `bibliotheque`, `marche`. **Objets existants** : `dossier`, `contrat`, `smartphone`, `tablette-graphique`, `calculatrice`, `urne`, `de`, `centre-sante`, `voiture`, `test-medical`.
- **Chaque nombre** est recalculé par `verifier_calculs.py` (dans ce dossier) ; le bloc `verifier` de la fiche YAML reprendra les mêmes lignes.
- **Voix** (DEC-043, DEC-044) : chaque phrase commence par une majuscule, fait au moins quatre mots, coupure seulement après « . ! ? … ». Aucun sigle prononcé (« le Bureau international du Travail », jamais le sigle). Nombres écrits en lettres dans la voix. Clôture au tutoiement.
- **Sources** (reprises de l'épisode validé) : D. Lusinchi, *Social Science History*, 2012 ; S. Lohr et J. M. Brick, *Statistics, Politics and Policy*, 2017 ; P. Squire, *Public Opinion Quarterly*, 1988 ; D. Lazer et coll., « The Parable of Google Flu », *Science*, 2014. Tout le reste est fictif et annoncé comme tel.

## Compétences de l'épisode

1. Reconnaître **le type d'une source** (recensement, enquête par sondage, données administratives, capteurs et plateformes) et citer une force et une limite de chacune.
2. Définir **échantillon aléatoire, probabilité d'inclusion et biais de sélection** ; montrer pourquoi la taille ne corrige pas un biais ; **pondérer** un échantillon stratifié par 1/π.
3. Distinguer **étude observationnelle et expérience randomisée**, et dire ce que chacune permet de conclure.
4. Repérer **une rupture de série, une non-réponse qui biaise, une erreur de saisie ou un doublon**, et recalculer le bon chiffre.
5. Distinguer **bruit et biais, fiable et valide** ; montrer que plus de données réduit le bruit mais pas le biais.

## Types de page

Types existants du moteur manga : `question`, `definition`, `calcul`, `erreur`, `exercice`, `retenir`.
Types **à ajouter**, à signaler au fil manga (aucun ne doit être remplacé par un écran de texte). Les quatre premiers sont déjà demandés par la vidéo 1 : un seul développement sert les deux vidéos.

| Type | Animation demandée | Pages |
|---|---|---|
| `sommaire` | les compétences qui s'allument l'une après l'autre (déjà demandé, vidéo 1) | 3 |
| `ensembles` | disques emboîtés qui se dessinent, points qui tombent dedans, points qui s'éteignent quand ils sortent d'un filtre (déjà demandé, vidéo 1) | 2, 10, 13 |
| `tableau` | table qui se construit ligne par ligne ; surlignage d'une ligne, d'une cellule ; ligne barrée ; colonne qui s'additionne (déjà demandé, vidéo 1) | 7, 18, 19, 37, 39 |
| `qcm` | 5 réponses A à E, pause, mauvaises réponses barrées une à une, bonne réponse entourée (déjà demandé, vidéo 1 ; existe dans le moteur classique, PR #79) | 44 |
| `pastilles` | une pastille par individu, placée sur un axe (minutes) ; les non-répondants pâlissent ; la moyenne et la part sous un seuil se recalculent à l'écran | 14, 15 |
| `barres` | deux ou trois barres qui montent l'une après l'autre jusqu'à leur valeur, étiquette chiffrée au sommet | 9, 35 |
| `tirage` | 20 jetons (7 marqués « fumeur ») qui tombent au hasard dans deux boîtes de 10 ; compteur de tirages qui défile ; histogramme des partages qui se remplit | 27, 28 |
| `courbe` | série qui se trace point par point ; repère vertical annoté (rupture) ; ligne horizontale de référence (vraie valeur) | 32, 41 |

---

## Ouverture

### Page 1 · `question` (décor `bibliotheque`, objet nouveau `sac-postal`)
Lina feuillette un vieux journal ; un sac postal déborde d'enveloppes. Onomatopée « FLOUF ! » (les enveloppes se répandent), EN « WHOOSH! ».
- **Cartouche** FR : « 2,4 millions de réponses… et faux ? » EN : « 2.4 million answers… and wrong? »
- **Voix FR**
  1. En mille neuf cent trente-six, un magazine américain reçoit deux virgule quatre millions de réponses à son sondage.
  2. Il annonce que le candidat Landon gagnera l'élection présidentielle avec cinquante-quatre pour cent des voix.
  3. Le jour du vote, c'est Roosevelt qui gagne, avec soixante et un pour cent.
  4. Comment le plus grand sondage de son époque a-t-il pu se tromper de vainqueur ?
- **Voix EN**
  1. In nineteen thirty-six, an American magazine receives two point four million answers to its poll.
  2. It announces that the candidate Landon will win the presidential election with fifty-four percent of the vote.
  3. On election day, Roosevelt wins, with sixty-one percent.
  4. How could the biggest poll of its time pick the wrong winner?
- **Vérifier** : 54 et 61 (Lusinchi, 2012).

### Page 2 · accueil et prérequis (`ensembles`, Cubo au premier plan)
Rappel visuel de la vidéo 1 : grand disque « population cible », disque intérieur « population couverte », points jaunes « échantillon ».
- **Bulle Cubo** : « Prérequis : la vidéo 1 ! » / « Prerequisite: video 1! »
- **Voix FR**
  1. Bienvenue dans le deuxième épisode du parcours statistique.
  2. Dans la vidéo un, tu as appris ce que sont une population, un échantillon, une variable et une population couverte.
  3. Si ces mots ne te disent rien, regarde-la d'abord. Le lien est dans la description.
  4. Aujourd'hui, on cherche comment un échantillon peut mentir, et comment le démasquer.
- **Voix EN**
  1. Welcome to the second episode of the statistics path.
  2. In video one, you learned what a population, a sample, a variable and a covered population are.
  3. If these words are new to you, watch it first. The link is in the description.
  4. Today, we find out how a sample can lie, and how to catch it.

### Page 3 · `sommaire`
Cinq compétences : 1. D'où viennent les données · 2. Échantillon, biais et poids · 3. Observer ou expérimenter · 4. Trous, ruptures et erreurs · 5. Bruit et biais.
- **Voix FR**
  1. À la fin de cet épisode, tu sauras faire cinq choses.
  2. Reconnaître d'où vient un chiffre. Repérer un biais de sélection et corriger un échantillon par des poids.
  3. Dire si une étude observe ou expérimente. Débusquer les trous et les erreurs d'un fichier.
  4. Et distinguer le bruit du biais dans une mesure.
- **Voix EN**
  1. By the end of this episode, you will be able to do five things.
  2. Recognise where a number comes from. Spot a selection bias and correct a sample with weights.
  3. Tell whether a study observes or experiments. Track down the gaps and errors in a file.
  4. And tell noise from bias in a measurement.

---

## Chapitre 1 · D'où viennent les données ? (S1.04)

### Page 4 · `question` (décor `bureau-assurance`, objets `dossier`, `smartphone`)
Compétence affichée : « Reconnaître le type d'une source ». Lina tient trois chiffres sur des post-it : « chômeurs », « sinistres », « pas par jour ».
- **Voix FR**
  1. Chapitre un. Lina a trouvé trois chiffres et ne sait pas lesquels comparer.
  2. Un nombre de chômeurs, le nombre de sinistres d'Actu-Basics Assurance, une entreprise fictive, et un nombre de pas par jour.
  3. John lui répond qu'avant de lire un chiffre, il faut savoir comment il a été collecté.
- **Voix EN**
  1. Chapter one. Lina has found three numbers and does not know which ones to compare.
  2. A number of unemployed people, the number of claims at Actu-Basics Insurance, a fictional company, and a number of steps per day.
  3. John tells her that before reading a number, you must know how it was collected.

### Page 5 · `definition` (quatre sources)
- **Textes à l'écran** (FR | EN) :
  - **Recensement** (census) : on observe **toutes** les unités de la population.
  - **Enquête par sondage** (sample survey) : on observe un **échantillon** choisi selon une méthode écrite à l'avance.
  - **Données administratives** (administrative data) : enregistrements produits **pour gérer** (contrats, sinistres, inscriptions), réutilisés pour compter.
  - **Capteurs et plateformes** (sensor and platform data) : traces **produites automatiquement** par des appareils ou des applications.
- **Voix FR**
  1. Définitions. Un recensement observe toutes les unités de la population.
  2. Une enquête par sondage observe seulement un échantillon, choisi selon une méthode écrite à l'avance.
  3. Les données administratives sont des enregistrements produits pour gérer, comme des contrats ou des sinistres, et réutilisés pour compter.
  4. Enfin, les données de capteurs et de plateformes sont des traces produites automatiquement par des appareils ou des applications.
- **Voix EN**
  1. Definitions. A census observes every unit of the population.
  2. A sample survey observes only a sample, chosen by a method written in advance.
  3. Administrative data are records produced to run something, such as policies or claims, and reused for counting.
  4. Finally, sensor and platform data are traces produced automatically by devices or apps.

### Page 6 · explication simple (`calcul`, quatre cartouches côte à côte, objets `urne`, `dossier`, `smartphone`)
Chaque source avec sa force (vert) et sa limite (orange).
- **Lignes** : Recensement : complet | coûteux, rare. Sondage : rapide, peu coûteux | hasard et non-réponse. Administratif : gratuit, exhaustif sur son champ | définitions de l'administration. Capteurs : énorme, continu | seulement ceux qui ont l'appareil.
- **Bulle Cubo** : « Ce qui n'est pas collecté n'existe pas ! » / « What isn't collected doesn't exist! »
- **Voix FR**
  1. En clair, chaque façon de collecter laisse sa trace dans le chiffre.
  2. Le recensement est complet, mais il coûte cher et n'a lieu que rarement. Le sondage est rapide, mais il dépend du hasard et de ceux qui acceptent de répondre.
  3. Le fichier administratif est gratuit, mais il compte selon les règles de l'administration. Les capteurs donnent des masses de données, mais seulement sur ceux qui portent l'appareil.
- **Voix EN**
  1. Put simply, every way of collecting leaves its mark on the number.
  2. A census is complete, but it is expensive and happens rarely. A survey is fast, but it depends on chance and on who agrees to answer.
  3. An administrative file is free, but it counts according to the administration's rules. Sensors give masses of data, but only on the people who carry the device.

### Page 7 · `tableau` · Exemple 1.1 (deux chiffres du chômage)
Deux colonnes : « Enquête auprès des ménages » | « Fichier de l'agence pour l'emploi ». Lignes : qui est compté, définition, ce qui fait varier le chiffre. Une personne qui a travaillé une heure la semaine passée : comptée chômeuse ? Non dans l'enquête ; peut rester inscrite à l'agence.
- **Voix FR**
  1. Exemple résolu. Un pays publie deux chiffres du chômage, qui ne sont pas égaux.
  2. Le premier vient d'une enquête auprès des ménages, avec la définition du Bureau international du Travail : sans emploi, disponible et en recherche active.
  3. Le second vient du fichier de l'agence pour l'emploi : il compte les personnes inscrites.
  4. Une personne qui a travaillé une heure la semaine passée n'est pas chômeuse dans l'enquête, mais elle peut rester inscrite à l'agence.
  5. Les deux chiffres sont justes. Ils ne mesurent simplement pas la même chose.
- **Voix EN**
  1. Worked example. A country publishes two unemployment figures, and they are not equal.
  2. The first comes from a household survey, with the International Labour Organization definition: jobless, available and actively looking.
  3. The second comes from the employment agency's file: it counts the people who are registered.
  4. Someone who worked one hour last week is not unemployed in the survey, but may stay registered at the agency.
  5. Both figures are right. They simply do not measure the same thing.

### Page 8 · `erreur` · Erreur fréquente 1.1
- **Faux** : « Deux chiffres officiels du chômage différents : l'un des deux est faux. »
- **Correction** : « Même mot, deux définitions, deux sources : on compare la définition avant le chiffre. »
- **Voix FR**
  1. Erreur fréquente : croire qu'un chiffre d'enquête et un chiffre administratif mesurent forcément la même chose.
  2. Avant de comparer deux chiffres, compare leurs définitions et leurs sources.
- **Voix EN**
  1. Common mistake: believing that a survey figure and an administrative figure always measure the same thing.
  2. Before comparing two figures, compare their definitions and their sources.

### Page 9 · `exercice` · Exercice 1.1 (application directe)
- **Énoncé** : Pour chaque chiffre, donne le type de source et une limite. (a) La population d'un pays, comptée tous les dix ans. (b) Le nombre de sinistres déclarés à Actu-Basics Assurance (fictive). (c) Le nombre moyen de pas par jour des utilisateurs d'une application.
- **Pause** : 8 s.
- **Correction** : (a) recensement : rare, vite daté. (b) administratif : seulement les sinistres déclarés, pas ceux que les clients gardent pour eux. (c) plateforme : seulement ceux qui ont l'appli, souvent plus jeunes et plus sportifs.
- **Voix FR**
  1. À toi. Pour chaque chiffre, donne le type de source et une limite.
  2. La population d'un pays, comptée tous les dix ans. Le nombre de sinistres déclarés à notre assureur fictif. Le nombre moyen de pas des utilisateurs d'une application.
  3. Correction. Le premier est un recensement : complet, mais vite daté.
  4. Le deuxième est un fichier administratif : il ne contient que les sinistres déclarés.
  5. Le troisième vient d'une plateforme : il ne parle que de ceux qui ont l'application, souvent plus jeunes et plus sportifs que les autres.
- **Voix EN**
  1. Your turn. For each figure, give the type of source and one limit.
  2. A country's population, counted every ten years. The number of claims reported to our fictional insurer. The average number of steps of an app's users.
  3. Answer. The first is a census: complete, but quickly out of date.
  4. The second is an administrative file: it only holds the claims that were reported.
  5. The third comes from a platform: it only speaks about people who have the app, often younger and sportier than the rest.

---

## Chapitre 2 · Échantillon, biais de sélection et poids (S1.05, B10-T03)

### Page 10 · `ensembles` · le sondage de 1936 (objet nouveau `annuaire-telephone`, objet `voiture`)
Disque « tous les électeurs » ; filtre 1 « la liste : annuaires et propriétaires de voitures » (des points s'éteignent) ; filtre 2 « ceux qui renvoient le bulletin » (d'autres s'éteignent) ; reste « 2,4 millions ». Compteurs : 10 millions envoyés, 2,4 millions revenus, 24 %.
- **Voix FR**
  1. Chapitre deux. Revenons en mille neuf cent trente-six.
  2. Le magazine envoie environ dix millions de bulletins. Les adresses viennent surtout d'annuaires téléphoniques et de listes de propriétaires de voitures.
  3. À l'époque, ces listes ne représentent pas tous les électeurs. C'est un premier filtre.
  4. Puis seulement deux virgule quatre millions de bulletins reviennent, soit vingt-quatre pour cent. Ceux qui répondent penchent davantage pour Landon. C'est un second filtre.
  5. Les chercheurs discutent encore de la part de chaque filtre, mais les deux ont joué.
- **Voix EN**
  1. Chapter two. Back to nineteen thirty-six.
  2. The magazine mails about ten million ballots. The addresses come mostly from telephone directories and lists of car owners.
  3. At the time, those lists do not represent all voters. That is a first filter.
  4. Then only two point four million ballots come back, which is twenty-four percent. Those who answer lean more towards Landon. That is a second filter.
  5. Researchers still debate how much each filter weighed, but both played a part.
- **Vérifier** : 2,4 / 10 = 24 %.

### Page 11 · `definition` (échantillon aléatoire, probabilité d'inclusion, poids)
- **Textes** : **Plan de sondage** (sampling design) : la règle qui dit comment les unités sont tirées. **Probabilité d'inclusion** (inclusion probability) πᵢ : probabilité que l'unité i soit dans l'échantillon. **Échantillon aléatoire** (probability sample) : tout πᵢ est connu et strictement positif. **Échantillon aléatoire simple** de taille n parmi N : πᵢ = n/N pour tous. **Poids de sondage** (design weight) dᵢ = 1/πᵢ.
- **Formule** : `\pi_i=P(i\ \text{tiré}),\qquad d_i=\dfrac{1}{\pi_i}` (EN `\pi_i=P(i\ \text{selected})`).
- **Voix FR**
  1. Définitions. Un plan de sondage est la règle qui dit comment on tire les unités.
  2. La probabilité d'inclusion d'une unité, notée pi indice i, est la probabilité qu'elle soit dans l'échantillon.
  3. Un échantillon est aléatoire quand chaque probabilité d'inclusion est connue et strictement positive.
  4. Dans un échantillon aléatoire simple de n unités parmi N, chacune a la même probabilité, n sur N.
  5. Enfin, le poids de sondage d'une unité est l'inverse de sa probabilité d'inclusion : un sur pi indice i.
- **Voix EN**
  1. Definitions. A sampling design is the rule that says how units are drawn.
  2. The inclusion probability of a unit, written pi sub i, is the probability that it ends up in the sample.
  3. A sample is a probability sample when every inclusion probability is known and strictly positive.
  4. In a simple random sample of n units out of N, each one has the same probability, n over N.
  5. Finally, the design weight of a unit is the inverse of its inclusion probability: one over pi sub i.

### Page 12 · explication simple (`calcul`, objet `urne`)
Reprise de la vidéo 1 : 200 clients tirés parmi 5 000.
- **Lignes** : `\pi_i=\dfrac{200}{5\,000}=0{,}04` · `d_i=\dfrac{1}{0{,}04}=25` · « chaque client interrogé parle pour 25 clients ».
- **Bulle Cubo** : « Un interrogé = 25 clients ! » / « One respondent = 25 customers! »
- **Voix FR**
  1. En clair, le poids dit combien de personnes de la population chaque interrogé représente.
  2. Dans la vidéo un, Actu-Basics Assurance tirait deux cents clients parmi cinq mille. Chacun avait une probabilité de deux cents sur cinq mille, soit zéro virgule zéro quatre.
  3. Son poids vaut un divisé par zéro virgule zéro quatre, soit vingt-cinq. Chaque client interrogé parle pour vingt-cinq clients.
  4. Et le volontaire qui répond de lui-même ? Personne ne connaît sa probabilité d'être là. Son poids est inconnu.
- **Voix EN**
  1. Put simply, the weight tells how many people in the population each respondent stands for.
  2. In video one, Actu-Basics Insurance drew two hundred customers out of five thousand. Each had a probability of two hundred over five thousand, which is zero point zero four.
  3. Its weight is one divided by zero point zero four, which is twenty-five. Each customer surveyed speaks for twenty-five customers.
  4. And the volunteer who answers on their own? Nobody knows their probability of being there. Their weight is unknown.
- **Vérifier** : 200/5000 = 0,04 ; 1/0,04 = 25.

### Page 13 · `definition` (représentatif, biais de sélection)
- **Textes** : **Échantillon représentatif** : sa composition reproduit celle de la population pour ce que l'on mesure. **Biais de sélection** (selection bias) : écart **systématique** entre le résultat de l'échantillon et celui de la population, dû à la façon de choisir ou de recueillir l'échantillon. **Échantillon de convenance** (convenience sample) : ceux qu'on atteint facilement, ou les volontaires.
- **Formule** : `\text{biais}=\text{valeur moyenne de l'estimation}-\text{vraie valeur}` (EN `\text{bias}=\text{average estimate}-\text{true value}`).
- **Voix FR**
  1. Définition. Un échantillon est représentatif quand sa composition reproduit celle de la population, pour ce que l'on mesure.
  2. Un biais de sélection est un écart systématique entre le résultat de l'échantillon et celui de la population, dû à la façon de choisir ou de recueillir l'échantillon.
  3. Autrement dit, ce n'est pas le hasard. C'est la méthode qui a écarté certaines personnes.
- **Voix EN**
  1. Definition. A sample is representative when its make-up matches the population's, for what we are measuring.
  2. A selection bias is a systematic gap between the sample's result and the population's, caused by the way the sample was chosen or gathered.
  3. In other words, it is not chance. It is the method that left some people out.

### Page 14 · `pastilles` · Exemple 2.1, laboratoire (décor `bureau-assurance`)
Les 20 salariés d'Actu-Basics Assurance (fictive) et leurs temps de trajet : 4, 7, 9, 11, 12, 14, 15, 16, 18, 19, 21, 23, 25, 26, 27, 29, 32, 35, 38, 44 minutes. Seuil 20 min.
- **Lignes de calcul** : `\bar x=\dfrac{425}{20}=21{,}25\ \text{min}` ; `\dfrac{10}{20}=50\,\%` sous 20 minutes.
- **Voix FR**
  1. Laboratoire. Voici les vingt salariés de notre assureur fictif, chacun avec son temps de trajet.
  2. On additionne les vingt temps : quatre cent vingt-cinq minutes. On divise par vingt : vingt et une minutes et quart de moyenne.
  3. Dix salariés sur vingt mettent moins de vingt minutes, soit cinquante pour cent. C'est la vraie réponse.
- **Voix EN**
  1. Laboratory. Here are the twenty employees of our fictional insurer, each with their commuting time.
  2. We add the twenty times: four hundred and twenty-five minutes. Divided by twenty: an average of twenty-one and a quarter minutes.
  3. Ten employees out of twenty take less than twenty minutes, which is fifty percent. That is the true answer.
- **Vérifier** : somme 425, moyenne 21,25, 50 %.

### Page 15 · `pastilles` + `calcul` · le questionnaire facultatif
Dix pastilles restent allumées (9, 16, 25, 26, 27, 29, 32, 35, 38, 44), les autres pâlissent.
- **Lignes** : `\bar x_R=\dfrac{281}{10}=28{,}1\ \text{min}` ; `\dfrac{2}{10}=20\,\%` ; `\text{biais}=28{,}1-21{,}25=6{,}85\ \text{min}` ; `20\,\%-50\,\%=-30\ \text{points}`.
- **Voix FR**
  1. L'assureur envoie un questionnaire facultatif. Ceux qui ont un long trajet ont plus envie d'en parler : dix répondent.
  2. Leur somme fait deux cent quatre-vingt-un. Divisée par dix, la moyenne monte à vingt-huit virgule un minutes.
  3. Seuls deux répondants sur dix mettent moins de vingt minutes, soit vingt pour cent.
  4. Le biais sur la moyenne vaut vingt-huit virgule un moins vingt et un virgule vingt-cinq, soit six virgule quatre-vingt-cinq minutes. Sur la part, il manque trente points.
- **Voix EN**
  1. The insurer sends an optional questionnaire. People with a long commute are keener to talk about it: ten reply.
  2. Their total is two hundred and eighty-one. Divided by ten, the mean rises to twenty-eight point one minutes.
  3. Only two respondents out of ten take less than twenty minutes, which is twenty percent.
  4. The bias on the mean is twenty-eight point one minus twenty-one point two five, which is six point eight five minutes. On the share, thirty points are missing.
- **Vérifier** : 281/10 = 28,1 ; 28,1 − 21,25 = 6,85 ; 20 − 50 = −30.

### Page 16 · `calcul` · démonstration : la taille ne corrige pas le biais
Cubo photocopie l'entreprise : × 100.
- **Lignes** : `2\,000\ \text{salariés},\ 1\,000\ \text{répondants},\ 200\ \text{sous 20 min}` ; `\dfrac{200}{1\,000}=20\,\%` ; « Quand n grandit, l'estimation se rapproche de la moyenne **des répondants**, pas de celle de la population. » ; `\text{biais}=\bar x_{\text{répondants}}-\bar x_{\text{population}}\ \text{ne dépend pas de } n`.
- **Voix FR**
  1. Démonstration. Imaginons une entreprise cent fois plus grande, où les gens répondent exactement de la même façon.
  2. Deux mille salariés, mille répondants, et deux cents d'entre eux sous vingt minutes. Deux cents divisé par mille : toujours vingt pour cent.
  3. Plus on interroge de monde par la même méthode, plus on mesure précisément les répondants. Mais les répondants ne sont pas la population.
  4. L'écart entre les deux ne dépend pas de la taille de l'échantillon. Le Literary Digest a mesuré très précisément la mauvaise population.
- **Voix EN**
  1. Proof. Imagine a company a hundred times bigger, where people reply in exactly the same way.
  2. Two thousand employees, one thousand respondents, and two hundred of them under twenty minutes. Two hundred divided by one thousand: still twenty percent.
  3. The more people we ask with the same method, the more precisely we measure the respondents. But the respondents are not the population.
  4. The gap between the two does not depend on the sample size. The Literary Digest measured the wrong population very precisely.
- **Vérifier** : 1 000 répondants, 20 %.

### Page 17 · `erreur` · Erreur fréquente 2.1
- **Faux** : « 2,4 millions de réponses : c'est forcément fiable. »
- **Correction** : « Plus de réponses réduit le hasard, pas le biais. On juge d'abord la méthode, ensuite la taille. »
- **Voix FR**
  1. Erreur fréquente : croire que plus c'est grand, plus c'est fiable.
  2. Un grand échantillon mal choisi reste mal choisi. On juge d'abord la méthode, ensuite la taille.
- **Voix EN**
  1. Common mistake: believing that bigger always means more reliable.
  2. A big sample that is badly chosen stays badly chosen. Judge the method first, then the size.

### Page 18 · `tableau` + `calcul` · Exemple 2.2 (stratifier et pondérer)
Actu-Basics Assurance (fictive) : 800 voitures courantes, 200 véhicules rares. Pour avoir assez de véhicules rares, on en tire autant que de courants : 50 et 50. Coût moyen d'un sinistre dans l'échantillon : 1 000 € (courants), 4 000 € (rares).
- **Lignes** :
  - `\pi_1=\dfrac{50}{800}=0{,}0625,\quad d_1=16` ; `\pi_2=\dfrac{50}{200}=0{,}25,\quad d_2=4`
  - Moyenne brute : `\dfrac{50\times1\,000+50\times4\,000}{100}=2\,500\ \text{€}`
  - Moyenne pondérée : `\dfrac{16\times50\times1\,000+4\times50\times4\,000}{16\times50+4\times50}=\dfrac{1\,600\,000}{1\,000}=1\,600\ \text{€}`
  - Contrôle : `0{,}8\times1\,000+0{,}2\times4\,000=1\,600\ \text{€}`
- **Voix FR**
  1. Exemple résolu. Notre assureur fictif couvre huit cents voitures courantes et deux cents véhicules rares.
  2. Pour bien étudier les véhicules rares, il tire cinquante contrats dans chaque groupe. On appelle ces groupes des strates.
  3. Une voiture courante a une probabilité de cinquante sur huit cents, soit zéro virgule zéro six deux cinq. Son poids vaut seize.
  4. Un véhicule rare a une probabilité de cinquante sur deux cents, soit zéro virgule vingt-cinq. Son poids vaut quatre.
  5. La moyenne brute des cent sinistres donne deux mille cinq cents euros. Mais les véhicules rares y pèsent la moitié, alors qu'ils ne sont qu'un cinquième du portefeuille.
  6. Avec les poids, le numérateur vaut seize fois cinquante fois mille, plus quatre fois cinquante fois quatre mille, soit un million six cent mille.
  7. La somme des poids vaut seize fois cinquante plus quatre fois cinquante, soit mille, exactement la taille du portefeuille.
  8. La moyenne pondérée vaut donc mille six cents euros. On le vérifie : zéro virgule huit fois mille, plus zéro virgule deux fois quatre mille.
- **Voix EN**
  1. Worked example. Our fictional insurer covers eight hundred ordinary cars and two hundred rare vehicles.
  2. To study the rare vehicles properly, it draws fifty policies in each group. These groups are called strata.
  3. An ordinary car has a probability of fifty over eight hundred, which is zero point zero six two five. Its weight is sixteen.
  4. A rare vehicle has a probability of fifty over two hundred, which is zero point two five. Its weight is four.
  5. The raw mean of the hundred claims gives two thousand five hundred euros. But rare vehicles make up half of it, while they are only one fifth of the portfolio.
  6. With the weights, the numerator is sixteen times fifty times one thousand, plus four times fifty times four thousand, which is one million six hundred thousand.
  7. The sum of the weights is sixteen times fifty plus four times fifty, which is one thousand, exactly the size of the portfolio.
  8. So the weighted mean is one thousand six hundred euros. Check: zero point eight times one thousand, plus zero point two times four thousand.
- **Vérifier** : π₁ = 0,0625, d₁ = 16, π₂ = 0,25, d₂ = 4, brute 2 500, pondérée 1 600.

### Page 19 · `erreur` · Erreur fréquente 2.2
- **Faux** : « Coût moyen d'un sinistre : 2 500 € (moyenne brute d'un échantillon suréchantillonné). »
- **Correction** : « Dès que les probabilités d'inclusion diffèrent, on pondère par 1/π : 1 600 €. La moyenne brute surestime de 56 %. »
- **Voix FR**
  1. Erreur fréquente : faire la moyenne brute d'un échantillon où certains groupes ont été tirés plus souvent.
  2. Dès que les probabilités d'inclusion diffèrent, il faut pondérer. Ici, la moyenne brute surestimait le coût de cinquante-six pour cent.
- **Voix EN**
  1. Common mistake: taking the raw mean of a sample where some groups were drawn more often.
  2. As soon as inclusion probabilities differ, you must weight. Here, the raw mean overstated the cost by fifty-six percent.
- **Vérifier** : (2 500 − 1 600)/1 600 = 56,25 %.

### Page 20 · `exercice` · Exercice 2.1 (application directe, objet nouveau `telephone-fixe`)
- **Énoncé** : Qui manque ? (a) Avis laissés en ligne sur un restaurant. (b) Sondage uniquement par téléphone fixe. (c) Questionnaire sur le sport distribué à la sortie d'une salle de sport.
- **Pause** : 6 s.
- **Correction** : (a) les clients ni très contents ni très déçus écrivent peu. (b) ceux qui n'ont pas de fixe, souvent les plus jeunes. (c) précisément ceux qui ne vont pas à la salle.
- **Voix FR**
  1. À toi. Dans chaque enquête, qui risque de manquer ?
  2. Des avis laissés en ligne sur un restaurant. Un sondage réalisé uniquement par téléphone fixe. Un questionnaire sur le sport distribué à la sortie d'une salle de sport.
  3. Correction. En ligne, écrivent surtout les très contents et les très déçus.
  4. Par téléphone fixe, il manque ceux qui n'en ont pas, souvent les plus jeunes. Et à la sortie de la salle, il manque précisément ceux qui n'y vont pas.
- **Voix EN**
  1. Your turn. In each survey, who is likely to be missing?
  2. Online reviews of a restaurant. A poll run only by landline. A questionnaire about sport handed out at the exit of a gym.
  3. Answer. Online, it is mostly the very happy and the very disappointed who write.
  4. By landline, people without one are missing, often the youngest. And at the gym exit, the very people who never go are missing.

### Page 21 · `exercice` · Exercice 2.2 (intermédiaire)
- **Énoncé** : Actu-Basics Assurance (fictive) tire au hasard 60 contrats parmi 1 200. Probabilité d'inclusion et poids de chaque contrat ?
- **Pause** : 6 s.
- **Lignes** : `\pi=\dfrac{60}{1\,200}=0{,}05` ; `d=\dfrac{1}{0{,}05}=20`.
- **Voix FR**
  1. Exercice. Notre assureur fictif tire au hasard soixante contrats parmi mille deux cents. Quelle est la probabilité d'inclusion, et quel est le poids ?
  2. Correction. La probabilité vaut soixante sur mille deux cents, soit zéro virgule zéro cinq.
  3. Le poids vaut un divisé par zéro virgule zéro cinq, soit vingt. Chaque contrat tiré représente vingt contrats.
- **Voix EN**
  1. Exercise. Our fictional insurer randomly draws sixty policies out of one thousand two hundred. What is the inclusion probability, and what is the weight?
  2. Answer. The probability is sixty over one thousand two hundred, which is zero point zero five.
  3. The weight is one divided by zero point zero five, which is twenty. Each policy drawn stands for twenty policies.
- **Vérifier** : 0,05 ; 20.

### Page 22 · `exercice` · Exercice 2.3 (type examen, en plusieurs questions)
- **Énoncé** : Portefeuille fictif : 900 contrats « ville », 300 contrats « campagne ». On tire 30 contrats dans chaque strate. Sinistrés : 6 sur 30 en ville, 15 sur 30 à la campagne. (a) Poids de chaque strate. (b) Part brute de contrats sinistrés. (c) Part pondérée. (d) Laquelle estime la part du portefeuille ?
- **Pause** : 12 s.
- **Lignes** : (a) `d_1=\dfrac{900}{30}=30,\quad d_2=\dfrac{300}{30}=10` ; (b) `\dfrac{6+15}{60}=35\,\%` ; (c) `\dfrac{30\times6+10\times15}{30\times30+10\times30}=\dfrac{330}{1\,200}=27{,}5\,\%` ; contrôle `0{,}75\times20\,\%+0{,}25\times50\,\%=27{,}5\,\%` ; (d) la part pondérée.
- **Voix FR**
  1. Exercice de type examen. Un portefeuille fictif compte neuf cents contrats en ville et trois cents à la campagne.
  2. On tire trente contrats dans chaque strate. Six sur trente ont un sinistre en ville, quinze sur trente à la campagne.
  3. Calcule les poids, la part brute de contrats sinistrés, la part pondérée, et dis laquelle estime le portefeuille.
  4. Correction. Le poids vaut neuf cents sur trente, soit trente, en ville, et trois cents sur trente, soit dix, à la campagne.
  5. La part brute vaut six plus quinze, soit vingt et un, sur soixante : trente-cinq pour cent.
  6. Pondérée, le numérateur vaut trente fois six plus dix fois quinze, soit trois cent trente. Le dénominateur vaut mille deux cents.
  7. Trois cent trente sur mille deux cents donne vingt-sept virgule cinq pour cent. C'est elle qui estime le portefeuille, car la campagne y a été surreprésentée.
- **Voix EN**
  1. Exam-style exercise. A fictional portfolio has nine hundred city policies and three hundred rural ones.
  2. We draw thirty policies in each stratum. Six out of thirty have a claim in the city, fifteen out of thirty in the countryside.
  3. Find the weights, the raw share of policies with a claim, the weighted share, and say which one estimates the portfolio.
  4. Answer. The weight is nine hundred over thirty, which is thirty, in the city, and three hundred over thirty, which is ten, in the countryside.
  5. The raw share is six plus fifteen, which is twenty-one, over sixty: thirty-five percent.
  6. Weighted, the numerator is thirty times six plus ten times fifteen, which is three hundred and thirty. The denominator is one thousand two hundred.
  7. Three hundred and thirty over one thousand two hundred gives twenty-seven point five percent. That is the one that estimates the portfolio, because the countryside was over-represented.
- **Vérifier** : 30, 10, 35 %, 27,5 %.

---

## Chapitre 3 · Observer ou expérimenter ? (S1.06)

### Page 23 · `question` (décor `salle-de-classe`, objet nouveau `tasse-cafe`)
Lina brandit un article : « Les buveurs de café vivent plus longtemps ! » Cubo, une tasse à la main, fait « SLURP ! ».
- **Voix FR**
  1. Chapitre trois. Lina a lu que les buveurs de café vivent plus longtemps.
  2. Faut-il en conclure que le café protège ? Pour répondre, il faut savoir comment l'étude a été faite.
- **Voix EN**
  1. Chapter three. Lina has read that coffee drinkers live longer.
  2. Should we conclude that coffee protects you? To answer, we need to know how the study was done.

### Page 24 · `definition`
- **Textes** : **Étude observationnelle** (observational study) : on mesure **sans intervenir** sur ce que les individus reçoivent ou choisissent. **Expérience randomisée** (randomised experiment) : le chercheur **attribue le traitement par tirage au sort**. **Groupe témoin** (control group) : ne reçoit pas le traitement étudié et sert de comparaison. **Facteur de confusion** (confounder) : une différence entre les groupes, autre que le traitement, qui peut expliquer l'écart.
- **Voix FR**
  1. Définitions. Une étude observationnelle mesure sans intervenir sur ce que les individus reçoivent ou choisissent.
  2. Dans une expérience randomisée, c'est le chercheur qui attribue le traitement, par tirage au sort.
  3. Le groupe témoin ne reçoit pas le traitement étudié. Il sert de comparaison.
  4. Un facteur de confusion est une différence entre les groupes, autre que le traitement, qui peut expliquer l'écart observé.
- **Voix EN**
  1. Definitions. An observational study measures without stepping in on what people receive or choose.
  2. In a randomised experiment, the researcher assigns the treatment, by drawing lots.
  3. The control group does not receive the treatment being studied. It is there for comparison.
  4. A confounder is a difference between the groups, other than the treatment, that can explain the gap we see.

### Page 25 · explication simple (`calcul`, deux colonnes, objet `tasse-cafe`)
- **Lignes** : « Buveurs de café : ont choisi eux-mêmes » | « Revenus, tabac, santé au départ… différents » ; « Observer montre un **lien**, pas une **cause**. »
- **Bulle Cubo** : « Qui a choisi ? » / « Who chose? »
- **Voix FR**
  1. En clair, dans l'étude sur le café, chacun a choisi lui-même de boire du café ou non.
  2. Les deux groupes peuvent donc différer par leurs revenus, le tabac ou leur santé au départ. Quelqu'un de malade boit parfois moins de café.
  3. Chacune de ces différences peut expliquer l'écart. Observer montre un lien, pas une cause.
- **Voix EN**
  1. Put simply, in the coffee study, everyone chose for themselves whether to drink coffee.
  2. So the two groups may differ in income, smoking or health at the start. Someone who is ill sometimes drinks less coffee.
  3. Each of these differences can explain the gap. Observing shows a link, not a cause.

### Page 26 · `calcul` · Exemple 3.1 (la lettre de prévention, objet nouveau `lettre-prevention`)
- **Lignes** : Méthode A : comparer ceux qui ont **lu** la lettre aux autres → on **observe** (les lecteurs sont peut-être déjà prudents). Méthode B : **tirer au sort** qui la reçoit → on **expérimente** (les prudents sont répartis des deux côtés).
- **Voix FR**
  1. Exemple résolu. Actu-Basics Assurance, notre assureur fictif, envoie une lettre de conseils de prévention.
  2. Méthode A : comparer les clients qui l'ont lue aux autres. On observe, et ceux qui lisent ce genre de lettre sont peut-être déjà plus prudents.
  3. Méthode B : tirer au sort les clients qui la reçoivent. On expérimente. Le hasard répartit les prudents des deux côtés.
  4. Seule la méthode B permet d'attribuer à la lettre l'écart de sinistres, en tenant compte de la marge du hasard.
- **Voix EN**
  1. Worked example. Actu-Basics Insurance, our fictional insurer, sends a letter of prevention tips.
  2. Method A: compare the customers who read it with the others. That is observing, and people who read such letters may already be more careful.
  3. Method B: draw lots for who receives it. That is experimenting. Chance spreads the careful customers over both sides.
  4. Only method B lets us attribute the gap in claims to the letter, allowing for the margin of chance.

### Page 27 · `tirage` · démonstration par simulation
Vingt jetons, dont sept « fumeur », tombent au hasard dans deux boîtes de dix. Le plus souvent : 4 contre 3.
- **Voix FR**
  1. Démonstration. Pourquoi le tirage au sort fonctionne-t-il ?
  2. Parce que rien, ni l'âge, ni le tabac, ni un facteur auquel personne n'a pensé, ne peut pousser systématiquement les uns vers le traitement.
  3. Simulons un petit essai : vingt volontaires, dont sept fumeurs, répartis au hasard en deux groupes de dix.
  4. Le plus souvent, les fumeurs se partagent presque également : quatre d'un côté, trois de l'autre. Cela arrive dans environ deux tirages sur trois.
- **Voix EN**
  1. Proof. Why does drawing lots work?
  2. Because nothing, not age, not smoking, not a factor nobody thought of, can systematically push some people towards the treatment.
  3. Let us simulate a small trial: twenty volunteers, seven of them smokers, split at random into two groups of ten.
  4. Most often, the smokers split almost evenly: four on one side, three on the other. That happens in about two draws out of three.
- **Vérifier** : P(4-3 ou 3-4) ≈ 65 %.

### Page 28 · `tirage` (histogramme) · le hasard n'est pas une garantie
Le compteur file jusqu'à 10 000 tirages ; l'histogramme des partages se remplit ; la zone « 6 contre 1 ou pire » s'allume en orange : environ 570 tirages.
- **Voix FR**
  1. Mais en moyenne ne veut pas dire à chaque fois. Lançons dix mille tirages.
  2. Dans environ cinq virgule sept pour cent des tirages, à peu près un sur dix-sept, on obtient six fumeurs contre un, ou même sept contre zéro.
  3. C'est pourquoi chaque essai publie un tableau qui compare les groupes au départ. Et plus l'essai est grand, plus ces écarts fortuits deviennent rares.
- **Voix EN**
  1. But on average does not mean every time. Let us run ten thousand draws.
  2. In about five point seven percent of the draws, roughly one in seventeen, we get six smokers against one, or even seven against none.
  3. That is why every trial publishes a table comparing the groups at the start. And the bigger the trial, the rarer these chance gaps become.
- **Vérifier** : 5,7 % (calcul exact et simulation de 10 000 tirages) ; 1/0,057 ≈ 17.

### Page 29 · `erreur` · Erreur fréquente 3.1
- **Faux** : « Les buveurs de café vivent plus longtemps, donc le café protège. »
- **Correction** : « Groupes qui se sont choisis eux-mêmes : un lien, pas une cause. Pour une cause, il faut tirer au sort, ou une méthode qui s'en approche. »
- **Voix FR**
  1. Erreur fréquente : conclure à une cause en comparant des groupes qui se sont choisis eux-mêmes.
  2. Une étude observationnelle peut tenir compte des différences qu'elle a mesurées, mais jamais de celles qu'elle n'a pas mesurées.
- **Voix EN**
  1. Common mistake: concluding there is a cause by comparing groups that chose themselves.
  2. An observational study can allow for the differences it measured, but never for the ones it did not measure.

### Page 30 · `exercice` · Exercice 3.1 (application directe)
- **Énoncé** : Lesquelles sont des expériences ? A : on compare la santé des enfants qui font du sport et des autres. B : on tire au sort 200 volontaires, la moitié reçoit un vaccin, l'autre un placebo. C : on interroge des retraités sur leur alimentation passée. D : une école tire au sort les classes qui testent une méthode de lecture.
- **Pause** : 8 s.
- **Correction** : B et D (tirage au sort). A et C observent des choix déjà faits.
- **Voix FR**
  1. À toi. Quatre études. A, on compare la santé des enfants qui font du sport et des autres.
  2. B, on tire au sort deux cents volontaires : la moitié reçoit un vaccin, l'autre un placebo.
  3. C, on interroge des retraités sur leur alimentation passée. D, une école tire au sort les classes qui testent une méthode de lecture.
  4. Correction. B et D sont des expériences, car la répartition est tirée au sort. A et C observent des choix déjà faits.
- **Voix EN**
  1. Your turn. Four studies. A, we compare the health of children who play sport and of the others.
  2. B, we draw lots among two hundred volunteers: half get a vaccine, the other half a placebo.
  3. C, we ask retired people about their past diet. D, a school draws lots for the classes that test a reading method.
  4. Answer. B and D are experiments, because the split is drawn by lot. A and C observe choices already made.

---

## Chapitre 4 · Trous, ruptures et erreurs dans les données (S1.07, B10-T02)

### Page 31 · `question` (décor `marche`, objet nouveau `velo-cadenas`)
Un vélo au cadenas coupé. Onomatopée « CLAC ! » / « SNAP! ». Cartouche : « + 51 % de vols de vélo ? »
- **Voix FR**
  1. Chapitre quatre. Dans une ville fictive, les plaintes pour vol de vélo bondissent de cinquante et un pour cent en un an.
  2. Les vols ont-ils vraiment augmenté ? Avant de répondre, demandons-nous ce qui a changé dans la façon de compter.
- **Voix EN**
  1. Chapter four. In a fictional town, complaints of bicycle theft jump by fifty-one percent in a year.
  2. Have thefts really gone up? Before answering, let us ask what changed in the way things are counted.

### Page 32 · `courbe` · Exemple 4.1 (rupture de série)
Points 2019 à 2023 : 390, 405, 400, 410, 620. Repère 2023 « plainte en ligne ».
- **Lignes** : `\dfrac{620-410}{410}\approx+51\,\%`.
- **Voix FR**
  1. Pendant quatre ans, environ quatre cents plaintes par an. Puis six cent vingt en deux mille vingt-trois.
  2. Le calcul : six cent vingt moins quatre cent dix, soit deux cent dix, divisé par quatre cent dix. Cela fait environ cinquante et un pour cent.
  3. Or cette année-là, la ville a ouvert le dépôt de plainte en ligne. Et une enquête auprès des habitants ne montre aucune hausse du nombre de victimes.
  4. Ce qui a augmenté, c'est la part des victimes qui portent plainte.
- **Voix EN**
  1. For four years, about four hundred complaints a year. Then six hundred and twenty in twenty twenty-three.
  2. The calculation: six hundred and twenty minus four hundred and ten, which is two hundred and ten, divided by four hundred and ten. That is about fifty-one percent.
  3. But that year, the town opened online complaints. And a survey of residents shows no rise in the number of victims.
  4. What went up is the share of victims who file a complaint.
- **Vérifier** : (620 − 410)/410 ≈ 51 %.

### Page 33 · `definition` (rupture, non-réponse, qualité)
- **Textes** : **Rupture de série** (series break) : changement de définition ou de méthode qui rend l'avant et l'après non directement comparables. **Non-réponse** (non-response) : un individu de l'échantillon ne répond pas, à toute l'enquête ou à une question. **Biais de non-réponse** : quand la réponse dépend de ce que l'on mesure. **Qualité d'une donnée** : exactitude, complétude, cohérence, validité, unicité.
- **Voix FR**
  1. Définitions. Une rupture de série est un changement de définition ou de méthode qui rend l'avant et l'après non directement comparables.
  2. Il y a non-réponse quand un individu de l'échantillon ne répond pas, à toute l'enquête ou à une question.
  3. Elle crée un biais quand le fait de répondre dépend de ce que l'on mesure.
  4. Enfin, on juge une donnée sur cinq critères : exacte, complète, cohérente, valide, et sans doublon.
- **Voix EN**
  1. Definitions. A series break is a change of definition or method that makes before and after not directly comparable.
  2. Non-response happens when someone in the sample does not answer, either the whole survey or one question.
  3. It creates a bias when whether people answer depends on what is being measured.
  4. Finally, data are judged on five criteria: accurate, complete, consistent, valid, and free of duplicates.

### Page 34 · `calcul` · Exemple 4.2 (la non-réponse sur les revenus)
Enquête fictive : 100 ménages, 80 répondent (moyenne 2 500 €), les 20 autres sont surtout aisés (5 000 €).
- **Lignes** : `\dfrac{80\times2\,500+20\times5\,000}{100}=\dfrac{200\,000+100\,000}{100}=3\,000\ \text{€}` ; `3\,000-2\,500=500\ \text{€}` ; `\dfrac{500}{3\,000}\approx16{,}7\,\%`.
- **Voix FR**
  1. Exemple résolu. Une enquête fictive interroge cent ménages sur leurs revenus. Quatre-vingts répondent, avec deux mille cinq cents euros en moyenne.
  2. Les vingt qui ne répondent pas sont surtout les plus aisés, avec cinq mille euros en moyenne.
  3. La vraie moyenne : quatre-vingts fois deux mille cinq cents, soit deux cent mille, plus vingt fois cinq mille, soit cent mille.
  4. Trois cent mille divisé par cent, cela fait trois mille euros.
  5. En ne gardant que les répondants, on sous-estime de cinq cents euros, soit environ seize virgule sept pour cent.
- **Voix EN**
  1. Worked example. A fictional survey asks a hundred households about their income. Eighty answer, with two thousand five hundred euros on average.
  2. The twenty who do not answer are mostly the better-off, with five thousand euros on average.
  3. The true mean: eighty times two thousand five hundred, which is two hundred thousand, plus twenty times five thousand, which is one hundred thousand.
  4. Three hundred thousand divided by a hundred makes three thousand euros.
  5. Keeping only the respondents, we underestimate by five hundred euros, which is about sixteen point seven percent.
- **Vérifier** : 3 000 ; 500 ; 16,7 %.

### Page 35 · `barres` · l'écart en image
Barres : « 80 répondants : 2 500 € » puis « les 100 ménages : 3 000 € ».
- **Bulle Cubo** : « Qui n'a pas répondu, et pourquoi ? » / « Who didn't answer, and why? »
- **Voix FR**
  1. Voici l'écart en image. Un trou dans les données n'est pas toujours un accident.
  2. Avant d'utiliser un chiffre, demande-toi toujours qui n'a pas répondu, et pourquoi.
- **Voix EN**
  1. Here is the gap as a picture. A hole in the data is not always an accident.
  2. Before using a number, always ask who did not answer, and why.

### Page 36 · `erreur` · Erreur fréquente 4.1
- **Faux** : « Valeurs manquantes : on les remplace par zéro. » / « Valeur extrême : on la supprime. »
- **Correction** : « Zéro est une valeur, pas une absence. Une valeur extrême peut être vraie (un grand risque à 120 000 €) : vérifier unité, source et contexte avant de toucher, et garder la donnée brute. »
- **Voix FR**
  1. Erreur fréquente : remplacer les valeurs manquantes par zéro, ou supprimer d'office une valeur extrême.
  2. Zéro est une valeur, pas une absence. Et une prime de cent vingt mille euros peut être tout à fait vraie pour un grand risque.
  3. On vérifie l'unité, la source et le contexte avant de corriger, et on garde toujours une copie brute du fichier.
- **Voix EN**
  1. Common mistake: replacing missing values with zero, or deleting an extreme value straight away.
  2. Zero is a value, not an absence. And a premium of one hundred and twenty thousand euros can be perfectly real for a large risk.
  3. Check the unit, the source and the context before correcting, and always keep a raw copy of the file.

### Page 37 · `tableau` · Exemple 4.3 (l'erreur d'unité)
Fichier des sinistres d'Actu-Basics Assurance (fictive) : 2 500, 2 500, 2 500, « 2,5 » (saisi en milliers). La cellule « 2,5 » clignote.
- **Lignes** : `\dfrac{3\times2\,500+2{,}5}{4}=\dfrac{7\,502{,}5}{4}\approx1\,876\ \text{€}` au lieu de `2\,500\ \text{€}`.
- **Voix FR**
  1. Exemple résolu. Dans le fichier de notre assureur fictif, quatre sinistres de deux mille cinq cents euros.
  2. Mais l'un d'eux a été saisi deux virgule cinq, en milliers d'euros, dans une colonne en euros.
  3. Trois fois deux mille cinq cents plus deux virgule cinq, divisé par quatre : environ mille huit cent soixante-seize euros.
  4. Une seule saisie a fait baisser la moyenne d'un quart.
- **Voix EN**
  1. Worked example. In our fictional insurer's file, four claims of two thousand five hundred euros.
  2. But one of them was entered as two point five, in thousands of euros, in a column in euros.
  3. Three times two thousand five hundred plus two point five, divided by four: about one thousand eight hundred and seventy-six euros.
  4. A single entry pulled the mean down by a quarter.
- **Vérifier** : 1 875,625 ; baisse ≈ 25 %.

### Page 38 · `exercice` · Exercice 4.1 (application directe)
- **Énoncé** : Un taux de chômage fictif passe de 7,1 % à 8,4 % l'année où l'institut change de questionnaire. Que vérifier avant de conclure ?
- **Pause** : 7 s.
- **Correction** : la note de méthode (la définition a-t-elle changé ?) ; une série recalculée avec la nouvelle méthode. Les 1,3 point peuvent venir en partie du questionnaire.
- **Voix FR**
  1. À toi. Un taux de chômage fictif passe de sept virgule un à huit virgule quatre pour cent, l'année même où l'institut change de questionnaire.
  2. Que faut-il vérifier avant de conclure que le chômage augmente ?
  3. Correction. D'abord la note de méthode : la définition ou les questions ont-elles changé ?
  4. Puis chercher une série recalculée avec la nouvelle méthode. Une partie du point virgule trois de hausse peut venir du questionnaire.
- **Voix EN**
  1. Your turn. A fictional unemployment rate goes from seven point one to eight point four percent, the very year the institute changes its questionnaire.
  2. What must you check before concluding that unemployment is rising?
  3. Answer. First the methodology note: did the definition or the questions change?
  4. Then look for a series recalculated with the new method. Part of the one point three rise may come from the questionnaire.
- **Vérifier** : 8,4 − 7,1 = 1,3 point.

### Page 39 · `exercice` + `tableau` · Exercice 4.2 (type examen)
- **Énoncé** : Extrait fictif du fichier des sinistres : A 1 200 € ; B 1 500 € ; C 900 € ; B 1 500 € ; D « 1,8 » ; E 2 100 €. (a) Moyenne affichée. (b) Deux anomalies. (c) Moyenne corrigée.
- **Pause** : 12 s.
- **Lignes** : (a) `\dfrac{7\,201{,}8}{6}=1\,200{,}3\ \text{€}` ; (b) B compté deux fois (même identifiant) ; D saisi en milliers ; (c) `\dfrac{1\,200+1\,500+900+1\,800+2\,100}{5}=\dfrac{7\,500}{5}=1\,500\ \text{€}`.
- **Voix FR**
  1. Exercice de type examen. Voici six lignes du fichier des sinistres d'Actu-Basics Assurance, notre assureur fictif.
  2. Calcule la moyenne affichée, trouve les deux anomalies, puis calcule la moyenne corrigée.
  3. Correction. La somme affichée vaut sept mille deux cent un virgule huit. Divisée par six, la moyenne affichée vaut mille deux cents virgule trois euros.
  4. Première anomalie : le sinistre B apparaît deux fois avec le même identifiant. C'est un doublon.
  5. Seconde anomalie : le sinistre D vaut un virgule huit, en milliers d'euros. Il faut lire mille huit cents euros.
  6. Après correction, il reste cinq sinistres, pour une somme de sept mille cinq cents euros. La moyenne corrigée vaut mille cinq cents euros.
- **Voix EN**
  1. Exam-style exercise. Here are six rows from the claims file of Actu-Basics Insurance, our fictional insurer.
  2. Find the displayed mean, spot the two anomalies, then compute the corrected mean.
  3. Answer. The displayed total is seven thousand two hundred and one point eight. Divided by six, the displayed mean is one thousand two hundred point three euros.
  4. First anomaly: claim B appears twice with the same identifier. It is a duplicate.
  5. Second anomaly: claim D reads one point eight, in thousands of euros. It should read one thousand eight hundred euros.
  6. After correction, five claims remain, with a total of seven thousand five hundred euros. The corrected mean is one thousand five hundred euros.
- **Vérifier** : 7 201,8 ; 1 200,3 ; 7 500 ; 1 500.

---

## Chapitre 5 · Mesurer juste : bruit et biais (S1.12)

### Page 40 · `definition` (objet nouveau `pese-personne`)
Une balance qui ajoute toujours 2 kg.
- **Textes** : **Bruit** (random error, noise) : écart qui change **au hasard** d'une mesure à l'autre. **Biais** (systematic error, bias) : écart qui va **toujours dans le même sens**. **Fiable** (reliable) : donne la même mesure quand on mesure deux fois la même chose. **Valide** (valid) : mesure vraiment ce qu'il prétend mesurer.
- **Formule** : `\text{mesure}=\text{vraie valeur}+\text{biais}+\text{bruit}` ; `72=70+2+0` (EN `\text{reading}=\text{true value}+\text{bias}+\text{noise}`).
- **Voix FR**
  1. Chapitre cinq. Définitions. Le bruit, ou erreur aléatoire, est un écart qui change au hasard d'une mesure à l'autre.
  2. Le biais, ou erreur systématique, est un écart qui va toujours dans le même sens.
  3. Un instrument est fiable s'il donne la même mesure quand on mesure deux fois la même chose. Il est valide s'il mesure vraiment ce qu'il prétend mesurer.
  4. Ce qu'on lit est la vraie valeur, plus le biais, plus le bruit. Une personne de soixante-dix kilos lit soixante-douze sur notre balance : fiable, mais pas valide.
- **Voix EN**
  1. Chapter five. Definitions. Noise, or random error, is a gap that changes at random from one reading to the next.
  2. Bias, or systematic error, is a gap that always goes in the same direction.
  3. An instrument is reliable if it gives the same reading when you measure the same thing twice. It is valid if it really measures what it claims to measure.
  4. What we read is the true value, plus the bias, plus the noise. A person weighing seventy kilos reads seventy-two on our scale: reliable, but not valid.
- **Vérifier** : 70 + 2 + 0 = 72.

### Page 41 · `calcul` + `courbe` · démonstration : la moyenne garde le biais
- **Lignes** : quatre pesées `73,\ 70,\ 72{,}5,\ 72{,}5` ; `\bar x=\dfrac{288}{4}=72` ; `\bar x=70+2+\dfrac{1-2+0{,}5+0{,}5}{4}=70+2+0`. Courbe des 30 pesées simulées (classique, validé) : la moyenne se stabilise sur 72, ligne de référence 70.
- **Voix FR**
  1. Démonstration. Pesons quatre fois la même personne. Le bruit vaut plus un, moins deux, plus zéro virgule cinq et plus zéro virgule cinq.
  2. On lit soixante-treize, soixante-dix, soixante-douze virgule cinq et soixante-douze virgule cinq. La somme fait deux cent quatre-vingt-huit, la moyenne soixante-douze.
  3. Dans la moyenne, chaque terme se moyenne séparément : soixante-dix, plus le biais de deux, plus la moyenne des bruits, qui vaut zéro.
  4. Les bruits vers le haut et vers le bas se compensent. Le biais, lui, est le même à chaque pesée : il reste entier.
  5. La courbe le montre sur trente pesées : la moyenne se stabilise, mais sur soixante-douze, pas sur soixante-dix.
- **Voix EN**
  1. Proof. Let us weigh the same person four times. The noise is plus one, minus two, plus zero point five and plus zero point five.
  2. We read seventy-three, seventy, seventy-two point five and seventy-two point five. The total is two hundred and eighty-eight, the mean seventy-two.
  3. In the mean, each term is averaged on its own: seventy, plus the bias of two, plus the mean of the noise, which is zero.
  4. Noise up and noise down cancel out. The bias is the same at every reading: it stays whole.
  5. The curve shows it over thirty readings: the mean settles, but at seventy-two, not at seventy.
- **Vérifier** : 288/4 = 72 ; moyenne des bruits = 0.

### Page 42 · `calcul` · Exemple 5.1 (un cas réel : la grippe et les recherches en ligne, objet `smartphone`)
- **Lignes** : Google Flu Trends estimait la grippe à partir des recherches en ligne ; février 2013 : **plus du double** de la part de consultations pour grippe mesurée par les autorités sanitaires américaines. Des données énormes, une mesure **indirecte** : un biais.
- **Voix FR**
  1. Exemple réel. Un outil de Google estimait la grippe à partir des recherches faites en ligne.
  2. En février deux mille treize, il annonçait plus du double de la part des consultations pour grippe mesurée par les autorités sanitaires américaines.
  3. Les données étaient énormes, mais elles mesuraient des recherches, pas des malades. Beaucoup de données, et pourtant un biais.
- **Voix EN**
  1. A real example. A Google tool estimated flu from online searches.
  2. In February twenty thirteen, it reported more than double the share of flu consultations measured by the United States health authorities.
  3. The data were huge, but they measured searches, not sick people. Lots of data, and yet a bias.
- **Source** : D. Lazer et coll., Science, 2014.

### Page 43 · `exercice` · Exercice 5.1 (intermédiaire)
- **Énoncé** : Une enquête en ligne reçoit 2 millions de réponses et annonce une marge d'erreur de 0,1 point. Pourquoi ce chiffre peut-il être trompeur ?
- **Pause** : 8 s.
- **Correction** : la marge d'erreur ne mesure que le bruit d'un tirage aléatoire. Les répondants en ligne se sont choisis eux-mêmes : le biais reste entier, quelle que soit la taille.
- **Voix FR**
  1. À toi. Une enquête en ligne reçoit deux millions de réponses et annonce une marge d'erreur de zéro virgule un point. Pourquoi ce chiffre peut-il tromper ?
  2. Correction. La marge d'erreur ne mesure que le bruit d'un tirage au hasard.
  3. Ici, les répondants se sont choisis eux-mêmes. Le biais de sélection reste entier, et la marge d'erreur n'en dit rien.
- **Voix EN**
  1. Your turn. An online survey gets two million answers and announces a margin of error of zero point one point. Why can that figure mislead?
  2. Answer. The margin of error only measures the noise of a random draw.
  3. Here, the respondents chose themselves. The selection bias stays whole, and the margin of error says nothing about it.

---

## Synthèse et clôture

### Page 44 · `qcm` · Exercice de synthèse (type examen, style des examens nord-américains, écrit de zéro)
- **Énoncé** : Actu-Basics Assurance (fictive) envoie un questionnaire de satisfaction par courriel à ses 40 000 clients. 6 000 répondent (15 %) et 92 % se disent satisfaits. Quelle affirmation est correcte ?
  - A. Avec 6 000 réponses, la marge d'erreur est faible, donc 92 % est fiable.
  - B. Le questionnaire est parti à tous les clients, donc les répondants forment un échantillon aléatoire.
  - **C. Le résultat peut être biaisé par la non-réponse, et la taille ne corrige pas ce biais.**
  - D. Pondérer chaque répondant par 1/π, avec π = 6 000/40 000, supprime le biais.
  - E. Envoyer deux fois plus de courriels corrigerait le biais.
- **Pause** : 12 s, puis A, B, D, E barrées une à une.
- **Voix FR**
  1. Exercice de synthèse, au style des examens nord-américains. Notre assureur fictif envoie un questionnaire par courriel à ses quarante mille clients.
  2. Six mille répondent, soit quinze pour cent, et quatre-vingt-douze pour cent se disent satisfaits. Quelle affirmation est correcte ?
  3. Correction. A est fausse : la marge d'erreur ne mesure pas le biais. B est fausse : personne n'a tiré les répondants, ils se sont choisis eux-mêmes.
  4. D est fausse : quinze pour cent est un taux de réponse, pas une probabilité d'inclusion connue. Le même poids pour tous ne change rien à la moyenne.
  5. E est fausse : plus de courriels donne plus de réponses, avec le même biais. La bonne réponse est C.
- **Voix EN**
  1. Summary exercise, in the style of North American exams. Our fictional insurer e-mails a questionnaire to its forty thousand customers.
  2. Six thousand reply, which is fifteen percent, and ninety-two percent say they are satisfied. Which statement is correct?
  3. Answer. A is false: the margin of error does not measure bias. B is false: nobody drew the respondents, they chose themselves.
  4. D is false: fifteen percent is a response rate, not a known inclusion probability. Giving everyone the same weight does not change the mean.
  5. E is false: more e-mails bring more answers, with the same bias. The right answer is C.
- **Vérifier** : 6 000/40 000 = 15 %.

### Page 45 · `calcul` · « EN RÉSUMÉ » / "IN SHORT" (cinq lignes qui s'allument)
- **Lignes** : 1. Chaque source a sa définition et ses trous. 2. Biais de sélection : la taille ne le corrige pas ; tirage connu → poids `d_i=1/\pi_i`. 3. Observer montre un lien, tirer au sort permet une cause. 4. Rupture, non-réponse, saisie, doublon : vérifier avant de calculer. 5. Mesure = vraie valeur + biais + bruit : plus de données réduit le bruit, pas le biais.
- **Voix FR**
  1. En résumé. Chaque source de données a sa définition et ses trous.
  2. Un biais de sélection ne se corrige pas par la taille. Quand le tirage est connu, on pondère chaque unité par un sur pi.
  3. Observer montre un lien. Tirer au sort permet de conclure à une cause.
  4. Avant de calculer, on cherche les ruptures, les non-réponses, les erreurs de saisie et les doublons.
  5. Enfin, plus de données réduit le bruit, mais jamais le biais.
- **Voix EN**
  1. In short. Every data source has its definition and its gaps.
  2. A selection bias is not fixed by size. When the draw is known, each unit is weighted by one over pi.
  3. Observing shows a link. Drawing lots lets us conclude there is a cause.
  4. Before calculating, look for breaks, non-response, entry errors and duplicates.
  5. Finally, more data reduces noise, but never bias.

### Page 46 · `retenir` · la formule à retenir et la question au public
- **Formule** : `\text{mesure}=\text{vraie valeur}+\text{biais}+\text{bruit}` ; phrase : « Un grand échantillon mal choisi reste mal choisi. »
- **Réplique 0 (Lina)** FR : « Plus de données réduit le bruit, jamais le biais. » EN : « More data reduces noise, never bias. »
- **Réplique 1 (John), question et appel à l'action**
  - **Voix FR**
    1. À toi de jouer. Quel sondage douteux as-tu vu passer récemment ? Qui y manquait, d'après toi ?
    2. Dis-le-moi en commentaire. Si la vidéo t'a aidé, clique sur j'aime, partage-la et abonne-toi.
    3. Dans le prochain épisode, on apprend à résumer des données : tableaux, histogrammes, moyenne et médiane.
  - **Voix EN**
    1. Your turn. What dubious poll have you seen recently? Who was missing from it, in your view?
    2. Tell me in the comments. If this video helped, like it, share it and subscribe.
    3. In the next episode, we learn to summarise data: tables, histograms, mean and median.

### Page 47 · clôture (`retenir` final du moteur : logo officiel, variante réglée par `logo.sur_fond_clair`)
Écran de fin standard du moteur (le logo n'est jamais dessiné ni recoloré).

---

## Fiche-résumé (une page, FR et EN, à produire avec la vidéo)

1. Sources : recensement, sondage, administratif, capteurs ; une force et une limite chacune.
2. πᵢ, échantillon aléatoire, poids dᵢ = 1/πᵢ ; moyenne pondérée Σdᵢyᵢ / Σdᵢ ; exemple 1 600 € contre 2 500 €.
3. Biais de sélection : la taille ne le corrige pas (démonstration de l'entreprise × 100).
4. Observer ou expérimenter ; facteur de confusion ; le tirage au sort équilibre en moyenne, pas à chaque fois (5,7 %).
5. Rupture de série, non-réponse (3 000 € contre 2 500 €), erreur d'unité, doublon (1 500 € contre 1 200,3 €).
6. Mesure = vraie valeur + biais + bruit ; fiable ou valide.

## Illustrations à demander à JG (DEC-048, DEC-052, gabarit de `docs/technique/style-manga.md`)

Objets nouveaux (aucun chiffre, aucun texte sur l'image ; les nombres restent dessinés par le moteur) :

1. **Sac postal en toile débordant d'enveloppes**, style années 1930 (pages 1, 10).
2. **Gros annuaire téléphonique fermé**, sans texte (page 10).
3. **Téléphone fixe ancien à cadran** (pages 10, 20).
4. **Tasse de café fumante** (pages 23, 25).
5. **Enveloppe ouverte avec une lettre**, la feuille couverte de lignes grises illisibles (page 26).
6. **Vélo avec un cadenas coupé** (page 31).
7. **Pèse-personne à aiguille**, cadran sans chiffres (pages 40, 41).
8. **Deux boîtes en carton ouvertes**, vues de trois quarts, vides, pour recevoir les jetons du tirage (pages 27, 28).

Prompt prêt à coller (une image par objet, format carré) :

```text
Dans le style exact de la fiche de référence Lina et Cubo (jointe) : [un sac postal en toile des années 1930 qui déborde d'enveloppes | un gros annuaire téléphonique fermé, sans aucun texte | un téléphone fixe ancien à cadran rotatif | une tasse de café fumante sur sa soucoupe | une enveloppe ouverte d'où sort une lettre couverte de lignes grises illisibles | un vélo de ville avec un cadenas coupé pendu au cadre | un pèse-personne à aiguille vu de dessus, cadran sans aucun chiffre | deux boîtes en carton ouvertes et vides, vues de trois quarts].
Fond blanc cassé parfaitement uni #F5F3EE, aucun texte, aucun logo, trait d'encre net, couleurs plates, une ombre douce.
Palette : bleu nuit #0B1526, bleu #3E7CB1, jaune #F2B134, orange #E66000. Format carré 1024 x 1024.
```

Décors : les décors existants suffisent (`bibliotheque`, `bureau-assurance`, `salle-de-classe`, `marche`).

## Contrôles faits

- `python verifier_calculs.py` : tous les nombres de l'épisode recalculés, aucune erreur (y compris la simulation de 10 000 tirages du chapitre 3).
- Rien n'est utilisé avant d'être enseigné : combinaisons (vidéo 10) et racine de n (vidéo 6) évitées ; probabilité d'inclusion définie page 11 avant son usage page 12 ; moyenne pondérée calculée pas à pas page 18.
- Définition formelle d'abord, puis explication simple (règle du 29/11) ; démonstrations pages 16, 27–28 et 41 ; résumé avant la clôture ; question au public et appel à l'action au tutoiement.
- Voix : chaque phrase commence par une majuscule et compte au moins quatre mots ; aucun sigle prononcé.
- Pas de doublon avec la vidéo 1 : population, couverture et taux de sondage y sont seulement rappelés (pages 2 et 12).
