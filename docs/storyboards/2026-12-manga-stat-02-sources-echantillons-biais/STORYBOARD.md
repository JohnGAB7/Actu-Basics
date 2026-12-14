# D'où viennent les données : sources, échantillons et biais de sélection (Lina, Cubo et John)

**Statut : BROUILLON de conception, non validé par JG.**
Playlist « Parcours statistique », vidéo 2. Titre EN : « Where data come from: sources, samples and selection bias ». Plan : `docs/parcours/parcours-statistique.md`, refait par le fil « Concevoir les leçons » le 12/12/2026.

**Refonte complète**, selon la consigne de JG du 12/12/2026. Rien n'est repris des anciennes vidéos, et tous les exemples sont nouveaux.

## Périmètre

- **Compétences** : S1.04 (distinguer recensement, enquête, données administratives et données de transaction) et S1.05 (échantillon aléatoire simple, échantillon de convenance ou de volontaires, biais de sélection).
- **Programme B** : la partie de B10-T03 qui ne demande pas de probabilités.
- **Ce qui n'est pas dans cette vidéo** :
  - probabilité d'inclusion, poids 1/π et strates : niveau 3, vidéos 35 et 36 ;
  - non-réponse, erreurs de fichier, instrument biaisé, observer ou expérimenter : vidéo 3 ;
  - population cible et couverte, erreur de couverture, granularité : vidéo 1, citées comme prérequis.

## L'idée : une enquête suivie, et un tableau des pièges

Actu-Basics Assurance, une entreprise fictive, veut savoir quelle part de ses 10 000 clients habitation ont un détecteur de fumée. Lina mène l'enquête. John connaît la vraie réponse, 40 %, et la garde dans une enveloppe scellée.

Chaque méthode que Lina essaie donne une estimation, inscrite au « tableau des pièges ». À la fin, John ouvre l'enveloppe : l'élève voit l'erreur de chaque méthode, mesurée contre la vérité.

- **Public** : niveau baccalauréat, jusqu'aux bases des examens nord-américains.
- **Prérequis** : la vidéo 1, « Décrire une étude : population, échantillon, variables et échelles de mesure » (population, unité, échantillon, variable, taux de sondage, population cible et couverte). Du lycée : proportion, pourcentage, moyenne.
- **Aucune probabilité formelle.** Le tirage au sort est défini par « chaque groupe de n clients a la même chance d'être choisi ». La démonstration liste les 6 échantillons possibles un par un.
- **Durée visée** : environ 15 minutes, 2 chapitres, 27 pages.
- **Personnages** : Lina, Cubo, John. Entreprise fictive : **Actu-Basics Assurance** (FR), **Actu-Basics Insurance** (EN), toujours annoncée comme fictive.
- **Décors existants** : `bureau-assurance`, `marche`. **Objets existants** : `contrat`, `dossier`, `maison`, `smartphone`, `urne`, `calculatrice`.
- **Chaque nombre** est recalculé par `verifier_calculs.py`, dans ce dossier.
- **Voix** (DEC-043, DEC-044) : chaque phrase commence par une majuscule et fait au moins quatre mots. Coupure seulement après « . ! ? … ». Aucun sigle prononcé. Nombres en lettres. Clôture au tutoiement.

## Types de page

Types existants du moteur manga : `question`, `definition`, `calcul`, `erreur`, `exercice`, `retenir`.

Types **à ajouter**, à signaler au fil manga. Aucun ne doit être remplacé par un écran de texte. Les quatre premiers sont déjà demandés par la vidéo 1.

| Type | Animation demandée | Pages |
|---|---|---|
| `sommaire` | les compétences qui s'allument l'une après l'autre (vidéo 1) | 3 |
| `ensembles` | disque de points ; les points tirés s'allument (vidéo 1) | 11 |
| `tableau` | table qui se construit ligne par ligne, avec surlignage (vidéo 1) | 6 |
| `qcm` | 5 réponses A à E ; pause ; mauvaises réponses barrées une à une (vidéo 1 ; existe dans le moteur classique) | 23 |
| `tableau-pieges` | **nouveau, fil rouge** : deux colonnes (« méthode », « estimation ») et une jauge de 0 à 100 % ; chaque estimation glisse sur la jauge ; la vraie valeur (40 %) reste sous un cadenas jusqu'à la page 25, puis tombe comme un trait vertical | 2, 12, 17, 25 |
| `echantillons` | **nouveau** : 4 pions (A et B équipés, C et D non) ; les 6 paires défilent avec leur proportion ; la moyenne s'affiche ; variante où D est grisé (« jamais à l'agence ») | 15 |
| `cible` | **nouveau** : deux cibles côte à côte ; des fléchettes (les estimations) tombent ; à gauche, autour du centre (le hasard) ; à droite, groupées mais décalées (le biais) | 14, 16 |

---

## Ouverture

### Page 1 · `question` (décor `bureau-assurance`, objets nouveaux `detecteur-fumee` et `enveloppe-scellee`)
John pose une enveloppe scellée sur la table. Lina tient un détecteur de fumée. Onomatopée « BIP ! », EN « BEEP! ».
- **Cartouche** FR : « Combien de clients ont un détecteur ? » EN : « How many customers have a detector? »
- **Voix FR**
  0. Salutations : « Bonjour et bienvenue dans le parcours statistique d'Actu-Basics ! Dans cette deuxième vidéo, on découvre d'où viennent les données et comment choisir qui interroger. » EN : « Hello and welcome to the Actu-Basics statistics path! In this second video, we find out where data come from and how to choose whom to ask. »
  1. Actu-Basics Assurance, une entreprise fictive, assure dix mille logements.
  2. Elle veut savoir quelle part de ses clients a un détecteur de fumée, pour mieux les protéger et mieux fixer ses prix.
  3. John connaît la vraie réponse. Il l'a mise dans cette enveloppe, et il confie l'enquête à Lina.
  4. Deux questions l'attendent. Où trouver l'information ? Et qui interroger ?
- **Voix EN**
  1. Actu-Basics Insurance, a fictional company, insures ten thousand homes.
  2. It wants to know what share of its customers have a smoke detector, to protect them better and to set better prices.
  3. John knows the true answer. He has put it in this envelope, and he hands the investigation to Lina.
  4. Two questions lie ahead. Where to find the information? And whom to ask?

### Page 2 · `tableau-pieges` (vide) · la règle du jeu
- **Bulle Cubo** : « Chaque piège laisse sa trace ici ! » / « Every trap leaves its mark here! »
- **Voix FR**
  1. Voici le tableau des pièges. Chaque fois que Lina obtient une estimation, elle s'inscrit ici.
  2. À la fin, on ouvrira l'enveloppe et on mesurera l'erreur de chaque méthode.
  3. Prérequis : la vidéo un du parcours, où tu as appris ce que sont une population, un échantillon et une variable.
- **Voix EN**
  1. Here is the trap board. Every time Lina gets an estimate, it goes up here.
  2. At the end, we will open the envelope and measure the error of each method.
  3. Prerequisite: video one of the path, where you learned what a population, a sample and a variable are.

### Page 3 · `sommaire`
1. Reconnaître la source d'un chiffre · 2. Tirer un échantillon au hasard et repérer un biais de sélection.
- **Voix FR**
  1. À la fin de cet épisode, tu sauras faire deux choses.
  2. Reconnaître d'où vient un chiffre, avec la force et le point faible de chaque source.
  3. Et tirer un échantillon au hasard, puis repérer un biais de sélection, même caché derrière un très grand nombre de réponses.
- **Voix EN**
  1. By the end of this episode, you will be able to do two things.
  2. Recognise where a number comes from, with the strength and the weak spot of each source.
  3. And draw a random sample, then spot a selection bias, even one hidden behind a huge number of answers.

---

## Chapitre 1 · Reconnaître la source d'un chiffre (S1.04)

### Page 4 · `question` (objets `contrat`, `smartphone`, `urne`)
Lina hésite devant quatre portes : « Tout le monde », « Quelques-uns », « Le fichier des contrats », « Les ventes de détecteurs ».
- **Voix FR**
  1. Chapitre un. Où Lina va-t-elle chercher l'information ?
  2. Elle peut appeler tous les clients, en appeler quelques-uns, fouiller le fichier des contrats, ou compter les détecteurs vendus aux clients par les magasins partenaires.
  3. Ces quatre portes ont un nom en statistique.
- **Voix EN**
  1. Chapter one. Where will Lina look for the information?
  2. She can call every customer, call a few of them, dig into the policy file, or count the detectors sold to customers by partner shops.
  3. These four doors each have a name in statistics.

### Page 5 · `definition` · les quatre sources
- **Textes** (FR | EN) :
  - **Recensement** (census) : on observe **toutes** les unités de la population.
  - **Enquête par sondage** (sample survey) : on interroge un **échantillon**, choisi selon une règle écrite à l'avance.
  - **Données administratives** (administrative data) : enregistrements produits **pour gérer** (contrats, sinistres, inscriptions), réutilisés pour compter.
  - **Données de transaction** (transaction data) : traces laissées **automatiquement** par des achats, des paiements ou des usages.
- **Voix FR**
  1. Définitions. Un recensement observe toutes les unités de la population.
  2. Une enquête par sondage interroge un échantillon, choisi selon une règle écrite à l'avance.
  3. Les données administratives sont des enregistrements produits pour gérer, comme des contrats, et réutilisés pour compter.
  4. Les données de transaction sont des traces laissées automatiquement par des achats, des paiements ou des usages.
- **Voix EN**
  1. Definitions. A census observes every unit of the population.
  2. A sample survey asks a sample, chosen by a rule written in advance.
  3. Administrative data are records produced to run something, such as policies, and reused for counting.
  4. Transaction data are traces left automatically by purchases, payments or usage.

### Page 6 · `tableau` · Exemple 1.1 (les quatre portes de Lina)
Quatre lignes qui se construisent ; colonnes « force » (vert) et « point faible » (orange).
- **Lignes** :
  - Recensement : `10\,000\times5\ \text{€}=50\,000\ \text{€}` | complet ; cher et lent.
  - Sondage de 400 clients : `400\times5\ \text{€}=2\,000\ \text{€}`, soit `4\,\%` du coût | rapide ; dépend de qui est interrogé.
  - Fichier des contrats : gratuit | la case « détecteur » n'existe que pour les contrats signés depuis 2024.
  - Ventes des magasins partenaires : gratuites, très nombreuses | elles comptent des **achats**, pas des **logements**.
- **Voix FR**
  1. Exemple résolu. Appeler les dix mille clients, à cinq euros l'appel, coûte cinquante mille euros. C'est le recensement.
  2. En appeler quatre cents coûte deux mille euros, soit quatre pour cent du prix. C'est le sondage.
  3. Le fichier des contrats est gratuit. Mais la case « détecteur » n'existe que pour les contrats signés depuis deux mille vingt-quatre.
  4. Reste la quatrième porte, les ventes des magasins partenaires. Regardons-la de plus près.
- **Voix EN**
  1. Worked example. Calling all ten thousand customers, at five euros a call, costs fifty thousand euros. That is the census.
  2. Calling four hundred costs two thousand euros, which is four percent of the price. That is the survey.
  3. The policy file is free. But the detector box only exists for policies signed since twenty twenty-four.
  4. That leaves the fourth door, the partner shops' sales. Let us look at it closely.
- **Vérifier** : 50 000 € ; 2 000 € ; 4 %.

### Page 7 · `calcul` · Exemple 1.2 (les données de transaction)
- **Lignes** : `12\,000` détecteurs vendus aux clients ; `\dfrac{12\,000}{10\,000}=1{,}2` détecteur par client ; « 120 % de clients équipés ? » barré ; un client a acheté trois détecteurs ; un autre en a offert un ; un troisième a acheté ailleurs, en ligne.
- **Bulle Cubo** : « On compte des achats, pas des maisons ! » / « We count purchases, not homes! »
- **Voix FR**
  1. Exemple résolu. Les magasins partenaires ont vendu douze mille détecteurs aux clients de l'assureur.
  2. Douze mille divisé par dix mille, cela fait un virgule deux détecteur par client. Cent vingt pour cent de clients équipés ? C'est impossible.
  3. Une transaction compte des achats, pas des logements. Un client en a acheté trois, un autre en a offert un, un troisième a acheté ailleurs.
  4. Ce qui n'est pas collecté n'existe pas dans les données, et ce qui est collecté n'est pas toujours ce que l'on cherche. Lina choisit le sondage.
- **Voix EN**
  1. Worked example. Partner shops sold twelve thousand detectors to the insurer's customers.
  2. Twelve thousand divided by ten thousand makes one point two detectors per customer. One hundred and twenty percent of customers equipped? That is impossible.
  3. A transaction counts purchases, not homes. One customer bought three, another gave one away, a third bought elsewhere.
  4. What is not collected does not exist in the data, and what is collected is not always what we are looking for. Lina chooses the survey.
- **Vérifier** : 12 000/10 000 = 1,2.

### Page 8 · `erreur` · Erreur fréquente 1.1
- **Faux** : « Deux chiffres officiels différents pour la même chose : l'un des deux est faux. »
- **Correction** : « Le chômage mesuré par une enquête et le nombre d'inscrits à l'agence pour l'emploi n'ont ni la même source ni la même définition. On compare les définitions avant les chiffres. »
- **Voix FR**
  1. Erreur fréquente : croire que deux chiffres officiels différents se contredisent forcément.
  2. Le chômage mesuré par une enquête et le nombre d'inscrits à l'agence pour l'emploi n'ont ni la même source ni la même définition.
  3. Avant de comparer deux chiffres, compare leurs sources et leurs définitions.
- **Voix EN**
  1. Common mistake: believing that two different official figures must contradict each other.
  2. Unemployment measured by a survey and the number of people registered at the employment agency have neither the same source nor the same definition.
  3. Before comparing two figures, compare their sources and their definitions.

### Page 9 · `exercice` · Exercice 1.1 (application directe)
- **Énoncé** : Type de source et un point faible : (a) le nombre de sinistres déclarés à Actu-Basics Assurance (fictive) ; (b) la population d'un pays, comptée tous les dix ans ; (c) le nombre de paiements par carte dans les stations-service.
- **Pause** : 8 s.
- **Correction** : (a) administratif : seulement les sinistres **déclarés** ; (b) recensement : vite daté ; (c) transaction : compte des paiements, pas des personnes, et oublie ceux qui paient en espèces.
- **Voix FR**
  1. À toi. Donne le type de source et un point faible.
  2. Le nombre de sinistres déclarés à notre assureur fictif. La population d'un pays, comptée tous les dix ans. Le nombre de paiements par carte dans les stations-service.
  3. Correction. Le premier est administratif : il ne contient que les sinistres déclarés.
  4. Le deuxième est un recensement : complet, mais vite daté.
  5. Le troisième est une donnée de transaction : il compte des paiements, pas des personnes, et oublie ceux qui paient en espèces.
- **Voix EN**
  1. Your turn. Give the type of source and one weak spot.
  2. The number of claims reported to our fictional insurer. A country's population, counted every ten years. The number of card payments at petrol stations.
  3. Answer. The first is administrative: it only holds the claims that were reported.
  4. The second is a census: complete, but quickly out of date.
  5. The third is transaction data: it counts payments, not people, and misses those who pay in cash.

### Page 10 · `exercice` · Exercice 1.2 (type examen, en plusieurs questions)
- **Énoncé** : Une ville veut connaître la part de ses habitants qui prennent le bus chaque semaine. Elle a : (1) les validations de tickets ; (2) le fichier des abonnés ; (3) le budget pour interroger 800 habitants. (a) Type de chaque source. (b) Pourquoi (1) et (2) ne donnent pas directement la part cherchée ? (c) Quelle source choisir ?
- **Pause** : 12 s.
- **Correction** : (a) transaction ; administratif ; enquête par sondage. (b) Les validations comptent des trajets, pas des personnes, et une personne valide plusieurs fois ; les abonnés oublient ceux qui achètent des tickets à l'unité. (c) L'enquête, car elle interroge directement des habitants, à condition de bien les choisir : c'est le chapitre deux.
- **Voix FR**
  1. Exercice de type examen. Une ville veut connaître la part de ses habitants qui prennent le bus chaque semaine.
  2. Elle dispose des validations de tickets, du fichier des abonnés, et d'un budget pour interroger huit cents habitants.
  3. Donne le type de chaque source, explique pourquoi les deux premières ne suffisent pas, puis choisis.
  4. Correction. Les validations sont des données de transaction, le fichier des abonnés est administratif, et interroger huit cents habitants est une enquête par sondage.
  5. Les validations comptent des trajets, pas des personnes : un même habitant valide plusieurs fois. Le fichier des abonnés oublie ceux qui achètent des tickets à l'unité.
  6. Il faut donc l'enquête, qui interroge directement des habitants. À une condition : bien les choisir. C'est tout l'objet du chapitre deux.
- **Voix EN**
  1. Exam-style exercise. A town wants to know the share of its residents who take the bus every week.
  2. It has the ticket validations, the subscribers' file, and a budget to survey eight hundred residents.
  3. Give the type of each source, explain why the first two are not enough, then choose.
  4. Answer. Validations are transaction data, the subscribers' file is administrative, and surveying eight hundred residents is a sample survey.
  5. Validations count trips, not people: the same resident validates several times. The subscribers' file misses those who buy single tickets.
  6. So the survey is needed, because it asks residents directly. On one condition: choosing them well. That is what chapter two is all about.

---

## Chapitre 2 · Tirer au hasard et repérer un biais de sélection (S1.05)

### Page 11 · `ensembles` · Exemple 2.1, le premier réflexe de Lina (décor `marche`, agence en arrière-plan)
Disque « 10 000 clients » : 6 000 points « ville », 4 000 « campagne ». Lina interroge les 100 premiers clients qui passent à l'agence du centre-ville : 90 points ville s'allument, 10 campagne.
- **Lignes** : `\dfrac{90\times50\,\%+10\times25\,\%}{100}=\dfrac{45+2{,}5}{100}=47{,}5\,\%`.
- **Voix FR**
  1. Chapitre deux. Pour aller vite, Lina interroge les cent premiers clients qui passent à l'agence du centre-ville.
  2. Quatre-vingt-dix habitent en ville, dix à la campagne. En ville, la moitié des logements sont équipés, contre un quart à la campagne.
  3. Elle compte quatre-vingt-dix fois cinquante pour cent, soit quarante-cinq, plus dix fois vingt-cinq pour cent, soit deux virgule cinq.
  4. Quarante-sept virgule cinq sur cent : elle annonce quarante-sept virgule cinq pour cent.
- **Voix EN**
  1. Chapter two. To save time, Lina asks the first hundred customers who walk into the downtown agency.
  2. Ninety live in the city, ten in the countryside. In the city, half of homes are equipped, against a quarter in the countryside.
  3. She counts ninety times fifty percent, which is forty-five, plus ten times twenty-five percent, which is two point five.
  4. Forty-seven point five out of a hundred: she announces forty-seven point five percent.
- **Vérifier** : 47,5 %.

### Page 12 · `tableau-pieges` · première ligne
« Clients de l'agence (100) : 47,5 % » glisse sur la jauge. John : « Et avec mille ? » La ligne « Clients de l'agence (1 000) : 47,5 % » se pose exactement au même endroit.
- **Voix FR**
  1. Première ligne au tableau. John demande ce qui se passerait avec mille clients de l'agence au lieu de cent.
  2. Même mélange : neuf cents en ville, cent à la campagne. Le calcul redonne exactement quarante-sept virgule cinq pour cent.
  3. Interroger plus de monde de la même façon ne change rien. Le problème n'est pas la taille. C'est la façon de choisir.
- **Voix EN**
  1. First line on the board. John asks what would happen with a thousand agency customers instead of a hundred.
  2. Same mix: nine hundred in the city, a hundred in the countryside. The calculation gives exactly forty-seven point five percent again.
  3. Asking more people in the same way changes nothing. The problem is not the size. It is the way of choosing.
- **Vérifier** : (900 × 50 % + 100 × 25 %)/1 000 = 47,5 %.

### Page 13 · `definition` · trois façons de choisir, et le biais
- **Textes** :
  - **Échantillon aléatoire simple** (simple random sample) : on tire au sort n unités dans la liste de toute la population, de sorte que **chaque groupe de n unités a la même chance** d'être choisi.
  - **Échantillon de convenance** (convenience sample) : on interroge **ceux qu'on atteint facilement**.
  - **Échantillon de volontaires** (volunteer sample) : ce sont **les gens qui décident** de répondre.
  - **Biais d'une méthode** (bias) : la moyenne de ses estimations sur tous les échantillons qu'elle peut donner, moins la vraie valeur.
  - **Biais de sélection** (selection bias) : biais dû à la façon de choisir l'échantillon.
- **Formule** : `\text{biais}=\text{moyenne des estimations}-\text{vraie valeur}` (EN `\text{bias}=\text{average estimate}-\text{true value}`).
- **Voix FR**
  1. Définitions. Un échantillon aléatoire simple de n unités se tire au sort dans la liste de toute la population, de sorte que chaque groupe de n unités a la même chance d'être choisi.
  2. Un échantillon de convenance réunit ceux qu'on atteint facilement. Un échantillon de volontaires réunit les gens qui décident eux-mêmes de répondre.
  3. Le biais d'une méthode est la moyenne de ses estimations, sur tous les échantillons qu'elle peut donner, moins la vraie valeur.
  4. Quand ce biais vient de la façon de choisir l'échantillon, on parle de biais de sélection.
- **Voix EN**
  1. Definitions. A simple random sample of n units is drawn by lot from the list of the whole population, so that every group of n units has the same chance of being chosen.
  2. A convenience sample gathers the people who are easy to reach. A volunteer sample gathers the people who decide for themselves to answer.
  3. The bias of a method is the average of its estimates, over all the samples it can give, minus the true value.
  4. When that bias comes from the way the sample is chosen, it is called a selection bias.

### Page 14 · `cible` · explication simple : hasard ou biais
Deux cibles, centre = la vraie valeur. À gauche, les fléchettes tombent tout autour du centre (tirage au sort). À droite, elles se groupent toutes au même endroit, à côté du centre (agence).
- **Bulle Cubo** : « Le hasard disperse, le biais décale ! » / « Chance scatters, bias shifts! »
- **Voix FR**
  1. En clair, chaque fléchette est une estimation. Le centre de la cible est la vraie valeur.
  2. Avec un tirage au sort, les fléchettes tombent tantôt un peu à gauche, tantôt un peu à droite. En moyenne, elles visent le centre. C'est le hasard.
  3. Avec la méthode de l'agence, elles tombent toutes au même endroit, à côté du centre. C'est le biais.
- **Voix EN**
  1. Put simply, each dart is an estimate. The centre of the target is the true value.
  2. With a random draw, the darts land sometimes a little left, sometimes a little right. On average, they aim at the centre. That is chance.
  3. With the agency method, they all land in the same place, next to the centre. That is bias.

### Page 15 · `echantillons` · démonstration (quatre clients, tous les échantillons)
Quatre pions : A et B équipés, C et D non. Vraie part : 50 %. Les 6 paires défilent : AB 100 %, AC 50 %, AD 50 %, BC 50 %, BD 50 %, CD 0 %. Variante « agence » : D est grisé, il reste AB, AC, BC.
- **Lignes** : `\dfrac{100+50+50+50+50+0}{6}=\dfrac{300}{6}=50\,\%` ; `\dfrac{100+50+50}{3}=\dfrac{200}{3}\approx66{,}7\,\%` ; `\text{biais}\approx66{,}7-50=16{,}7\ \text{points}`.
- **Voix FR**
  1. Démonstration, sur une population minuscule. Quatre clients : A et B ont un détecteur, C et D n'en ont pas. La vraie part est de cinquante pour cent.
  2. Tirons deux clients au sort. Il y a six paires possibles : A B, A C, A D, B C, B D et C D. Chacune a la même chance.
  3. Leurs proportions sont cent, cinquante, cinquante, cinquante, cinquante et zéro pour cent. La somme fait trois cents, la moyenne cinquante.
  4. En moyenne, le tirage au sort tombe pile sur la vraie valeur : son biais est nul. Et chaque client figure dans trois paires sur six, personne n'est oublié.
  5. Maintenant, la méthode de l'agence : D n'y vient jamais. Il reste A B, A C et B C, soit cent, cinquante et cinquante pour cent.
  6. Deux cents divisé par trois, environ soixante-six virgule sept pour cent. Le biais vaut seize virgule sept points. Et aucune taille d'échantillon ne le fera disparaître, car D ne sera jamais interrogé.
- **Voix EN**
  1. Proof, on a tiny population. Four customers: A and B have a detector, C and D do not. The true share is fifty percent.
  2. Let us draw two customers by lot. There are six possible pairs: A B, A C, A D, B C, B D and C D. Each one has the same chance.
  3. Their proportions are one hundred, fifty, fifty, fifty, fifty and zero percent. The total is three hundred, the average fifty.
  4. On average, drawing by lot lands exactly on the true value: its bias is zero. And each customer is in three pairs out of six, nobody is left out.
  5. Now, the agency method: D never comes in. What is left is A B, A C and B C, which gives one hundred, fifty and fifty percent.
  6. Two hundred divided by three, about sixty-six point seven percent. The bias is sixteen point seven points. And no sample size will make it disappear, because D will never be asked.
- **Vérifier** : 6 paires ; somme 300 ; moyenne 50 % ; 3 paires sur 6 ; agence 66,7 %, biais 16,7.

### Page 16 · `calcul` + `cible` · Exemple 2.2 (le bon tirage, objet `urne`)
Lina tire au sort 400 clients dans le fichier complet. Trois tirages successifs (pour la démonstration) : 158, 164 et 161 logements équipés.
- **Lignes** : `\dfrac{158}{400}=39{,}5\,\%` ; `\dfrac{164}{400}=41\,\%` ; `\dfrac{161}{400}=40{,}25\,\%` ; « Les fléchettes entourent le centre. »
- **Voix FR**
  1. Exemple résolu. Lina tire cette fois quatre cents clients au sort dans le fichier complet, ville et campagne confondues.
  2. Elle trouve cent cinquante-huit logements équipés. Cent cinquante-huit sur quatre cents, cela fait trente-neuf virgule cinq pour cent.
  3. Pour voir le hasard à l'œuvre, John lui fait refaire deux tirages. Cent soixante-quatre sur quatre cents, soit quarante et un pour cent. Puis cent soixante et un, soit quarante virgule vingt-cinq pour cent.
  4. Les estimations bougent un peu d'un tirage à l'autre, mais elles entourent toutes la même valeur. C'est le hasard, pas le biais.
- **Voix EN**
  1. Worked example. This time Lina draws four hundred customers by lot from the full file, city and countryside together.
  2. She finds one hundred and fifty-eight equipped homes. One hundred and fifty-eight over four hundred makes thirty-nine point five percent.
  3. To see chance at work, John has her do two more draws. One hundred and sixty-four over four hundred, which is forty-one percent. Then one hundred and sixty-one, which is forty point two five percent.
  4. The estimates move a little from one draw to the next, but they all surround the same value. That is chance, not bias.
- **Vérifier** : 39,5 % ; 41 % ; 40,25 %.

### Page 17 · `tableau-pieges` · Exemple 2.3 (les volontaires, objet `smartphone`)
Le service marketing a mis un formulaire sur le site : « Avez-vous un détecteur ? ». 500 clients le remplissent, dont 300 équipés. Nouvelles lignes au tableau : « Volontaires du site (500) : 60 % » ; « Tirage au sort (400) : 39,5 % ».
- **Lignes** : `\dfrac{300}{500}=60\,\%`.
- **Voix FR**
  1. Exemple résolu. De son côté, le service marketing a mis un formulaire sur le site. Cinq cents clients l'ont rempli, dont trois cents équipés.
  2. Trois cents sur cinq cents, cela fait soixante pour cent. Mais qui prend le temps de remplir un formulaire sur la sécurité incendie ? Surtout ceux qui s'en préoccupent déjà.
  3. Les volontaires se sont choisis eux-mêmes. Au tableau, trois lignes désormais : l'agence, les volontaires, et le tirage au sort.
- **Voix EN**
  1. Worked example. Meanwhile, the marketing team put a form on the website. Five hundred customers filled it in, three hundred of them equipped.
  2. Three hundred over five hundred makes sixty percent. But who takes the time to fill in a form about fire safety? Mostly people who already care about it.
  3. The volunteers chose themselves. On the board, there are now three lines: the agency, the volunteers, and the random draw.
- **Vérifier** : 300/500 = 60 %.

### Page 18 · `erreur` · Erreur fréquente 2.1
- **Faux** : « 1 000 clients de l'agence, c'est plus fiable que 400 tirés au sort. »
- **Correction** : « La taille réduit le hasard, pas le biais. On juge d'abord la méthode, ensuite la taille. »
- **Voix FR**
  1. Erreur fréquente : croire que plus c'est grand, plus c'est fiable.
  2. La taille réduit l'effet du hasard, jamais le biais. On juge d'abord la méthode, ensuite la taille.
- **Voix EN**
  1. Common mistake: believing that bigger always means more reliable.
  2. Size reduces the effect of chance, never the bias. Judge the method first, then the size.

### Page 19 · `erreur` · Erreur fréquente 2.2
- **Faux** : « Tout le monde pouvait remplir le formulaire, donc c'est un échantillon au hasard. »
- **Correction** : « Au hasard veut dire **tiré au sort** par l'enquêteur. Si chacun décide de répondre ou non, c'est un échantillon de volontaires. »
- **Voix FR**
  1. Erreur fréquente : croire qu'un formulaire ouvert à tous donne un échantillon au hasard.
  2. Au hasard veut dire tiré au sort par l'enquêteur. Si chacun décide lui-même de répondre, c'est un échantillon de volontaires.
- **Voix EN**
  1. Common mistake: believing that a form open to everyone gives a random sample.
  2. Random means drawn by lot by the surveyor. If everyone decides for themselves whether to answer, it is a volunteer sample.

### Page 20 · `exercice` · Exercice 2.1 (application directe)
- **Énoncé** : Qui ne peut jamais être interrogé ? (a) Un sondage par courriel. (b) Un questionnaire sur le sport, posé à la sortie d'une salle de sport. (c) Un sondage réalisé un mardi à dix heures dans un centre commercial.
- **Pause** : 7 s.
- **Correction** : (a) ceux qui n'ont pas d'adresse électronique enregistrée ; (b) ceux qui ne vont jamais à la salle ; (c) ceux qui travaillent le mardi matin.
- **Voix FR**
  1. À toi. Dans chaque enquête, qui ne peut jamais être interrogé ?
  2. Un sondage par courriel. Un questionnaire sur le sport, posé à la sortie d'une salle de sport. Un sondage fait un mardi à dix heures dans un centre commercial.
  3. Correction. Par courriel, ceux qui n'ont pas d'adresse enregistrée.
  4. À la sortie de la salle, ceux qui n'y vont jamais. Et au centre commercial le mardi matin, tous ceux qui sont au travail à cette heure-là.
- **Voix EN**
  1. Your turn. In each survey, who can never be asked?
  2. An e-mail survey. A questionnaire about sport, asked at the exit of a gym. A poll taken on a Tuesday at ten in the morning in a shopping centre.
  3. Answer. By e-mail, people with no address on file.
  4. At the gym exit, those who never go there. And at the shopping centre on Tuesday morning, everyone who is at work at that time.

### Page 21 · `exercice` · Exercice 2.2 (intermédiaire)
- **Énoncé** : Aléatoire simple, convenance ou volontaires ? (a) Un logiciel tire 300 numéros de contrats au sort dans le fichier complet. (b) Une radio demande à ses auditeurs d'appeler pour donner leur avis. (c) Un enquêteur interroge les clients d'une seule agence. (d) Une appli affiche « Notez-nous ! ».
- **Pause** : 8 s.
- **Correction** : (a) aléatoire simple ; (b) volontaires ; (c) convenance ; (d) volontaires.
- **Voix FR**
  1. À toi. Aléatoire simple, convenance ou volontaires ?
  2. Un logiciel tire trois cents numéros de contrats au sort dans le fichier complet. Une radio demande à ses auditeurs d'appeler pour donner leur avis.
  3. Un enquêteur interroge les clients d'une seule agence. Une application affiche : notez-nous !
  4. Correction. Le tirage par logiciel dans le fichier complet est un échantillon aléatoire simple.
  5. Les appels à la radio et les notes dans l'application viennent de volontaires. Les clients d'une seule agence forment un échantillon de convenance.
- **Voix EN**
  1. Your turn. Simple random, convenience or volunteer?
  2. Software draws three hundred policy numbers by lot from the full file. A radio station asks its listeners to call in with their opinion.
  3. A surveyor asks the customers of a single agency. An app shows: rate us!
  4. Answer. The software draw from the full file is a simple random sample.
  5. The radio calls and the app ratings come from volunteers. The customers of a single agency form a convenience sample.

### Page 22 · `exercice` · Exercice 2.3 (type examen, en plusieurs questions)
- **Énoncé** : Une entreprise fictive compte 1 000 salariés, dont 300 viennent à vélo (30 %). Un enquêteur se poste à 8 h devant l'abri à vélos et devant le parking : il interroge 200 salariés, dont 120 cyclistes. (a) Estimation et biais. (b) Même méthode avec 400 salariés, dont 240 cyclistes ? (c) Un tirage au sort de 100 salariés donne 28 cyclistes : biais ou hasard ?
- **Pause** : 15 s.
- **Lignes** : (a) `\dfrac{120}{200}=60\,\%` ; `60-30=30\ \text{points}` ; (b) `\dfrac{240}{400}=60\,\%`, même biais ; (c) `\dfrac{28}{100}=28\,\%`, écart de `-2` points : le hasard, car la méthode vise juste en moyenne.
- **Voix FR**
  1. Exercice de type examen. Une entreprise fictive compte mille salariés, dont trois cents viennent à vélo, soit trente pour cent.
  2. Un enquêteur se poste à huit heures devant l'abri à vélos et devant le parking. Il interroge deux cents salariés, dont cent vingt cyclistes.
  3. Calcule son estimation et son biais. Que se passe-t-il avec la même méthode et quatre cents salariés, dont deux cent quarante cyclistes ? Enfin, un tirage au sort de cent salariés donne vingt-huit cyclistes : biais ou hasard ?
  4. Correction. Cent vingt sur deux cents, cela fait soixante pour cent. Le biais vaut soixante moins trente, soit trente points.
  5. Avec quatre cents salariés, deux cent quarante sur quatre cents donne encore soixante pour cent. Le biais n'a pas bougé : l'abri à vélos attire les cyclistes.
  6. Le tirage au sort donne vingt-huit pour cent, deux points de moins que la vérité. C'est le hasard : refait plusieurs fois, ce tirage viserait juste en moyenne.
- **Voix EN**
  1. Exam-style exercise. A fictional company has one thousand employees, three hundred of whom cycle to work, which is thirty percent.
  2. A surveyor stands at eight in the morning by the bike shed and by the car park. He asks two hundred employees, one hundred and twenty of them cyclists.
  3. Find his estimate and its bias. What happens with the same method and four hundred employees, two hundred and forty of them cyclists? Finally, a random draw of one hundred employees gives twenty-eight cyclists: bias or chance?
  4. Answer. One hundred and twenty over two hundred makes sixty percent. The bias is sixty minus thirty, which is thirty points.
  5. With four hundred employees, two hundred and forty over four hundred still gives sixty percent. The bias has not moved: the bike shed attracts cyclists.
  6. The random draw gives twenty-eight percent, two points below the truth. That is chance: repeated many times, this draw would hit the mark on average.
- **Vérifier** : 60 % ; 30 points ; 60 % ; 28 % ; −2 points.

---

## Synthèse et clôture

### Page 23 · `qcm` · Exercice de synthèse (type examen, style des examens nord-américains, écrit de zéro)
- **Énoncé** : Actu-Basics Assurance (fictive) publie un formulaire de satisfaction sur son site. 3 000 de ses 50 000 clients le remplissent (6 %) ; 85 % se disent satisfaits. Quelle affirmation est correcte ?
  - A. Avec 3 000 réponses, 85 % est un résultat fiable.
  - B. Tous les clients pouvaient répondre, donc c'est un échantillon aléatoire simple.
  - **C. Les répondants se sont choisis eux-mêmes : le résultat peut être biaisé, et plus de réponses ne corrigerait pas ce biais.**
  - D. Le biais vaut 85 − 6 = 79 points.
  - E. Laisser le formulaire en ligne deux fois plus longtemps supprimerait le biais.
- **Pause** : 15 s, puis A, B, D, E barrées une à une.
- **Voix FR**
  1. Exercice de synthèse, au style des examens nord-américains. Notre assureur fictif publie un formulaire de satisfaction sur son site.
  2. Trois mille de ses cinquante mille clients le remplissent, soit six pour cent, et quatre-vingt-cinq pour cent se disent satisfaits. Quelle affirmation est correcte ?
  3. Correction. A est fausse : la taille ne dit rien de la méthode. B est fausse : pouvoir répondre n'est pas être tiré au sort.
  4. D est fausse : le biais se mesure contre la vraie satisfaction, que personne ne connaît ici, et non contre le taux de réponse.
  5. E est fausse : plus de temps donne plus de volontaires, avec le même biais. La bonne réponse est C.
- **Voix EN**
  1. Summary exercise, in the style of North American exams. Our fictional insurer posts a satisfaction form on its website.
  2. Three thousand of its fifty thousand customers fill it in, which is six percent, and eighty-five percent say they are satisfied. Which statement is correct?
  3. Answer. A is false: size says nothing about the method. B is false: being able to answer is not being drawn by lot.
  4. D is false: bias is measured against the true satisfaction, which nobody knows here, not against the response rate.
  5. E is false: more time brings more volunteers, with the same bias. The right answer is C.
- **Vérifier** : 3 000/50 000 = 6 %.

### Page 24 · `calcul` · « EN RÉSUMÉ » / "IN SHORT" (lignes qui s'allument)
- **Lignes** : 1. Quatre sources : recensement, sondage, administratif, transaction ; chacune a sa force et son point faible. 2. Une transaction compte des actes, pas des personnes. 3. Aléatoire simple : chaque groupe de n a la même chance. 4. Convenance et volontaires : biais de sélection possible. 5. `\text{biais}=\text{moyenne des estimations}-\text{vraie valeur}` ; la taille ne le corrige pas.
- **Voix FR**
  1. En résumé. Un chiffre vient d'un recensement, d'une enquête, d'un fichier administratif ou de transactions, et chaque source a son point faible.
  2. Une transaction compte des achats ou des trajets, pas des personnes.
  3. Un échantillon aléatoire simple donne la même chance à chaque groupe. Les échantillons de convenance et de volontaires peuvent cacher un biais de sélection.
  4. Et la taille réduit le hasard, mais ne corrige jamais un biais.
- **Voix EN**
  1. In short. A number comes from a census, a survey, an administrative file or transactions, and each source has its weak spot.
  2. A transaction counts purchases or trips, not people.
  3. A simple random sample gives the same chance to every group. Convenience and volunteer samples can hide a selection bias.
  4. And size reduces chance, but never fixes a bias.

### Page 25 · `tableau-pieges` · John ouvre l'enveloppe
La vraie valeur, 40 %, tombe comme un trait vertical. Le tableau se lit d'un coup : ventes 120 % (impossible) ; agence (100) 47,5 % (+ 7,5) ; agence (1 000) 47,5 % (+ 7,5) ; volontaires (500) 60 % (+ 20) ; tirage au sort (400) 39,5 % (− 0,5).
- **Voix FR**
  1. John ouvre enfin l'enveloppe. La vraie part est de quarante pour cent.
  2. Les ventes donnaient un chiffre impossible. L'agence se trompait de sept virgule cinq points, et dix fois plus de clients n'y changeaient rien.
  3. Les volontaires se trompaient de vingt points. Le plus petit échantillon, quatre cents clients tirés au sort, ne se trompait que d'un demi-point.
- **Voix EN**
  1. John finally opens the envelope. The true share is forty percent.
  2. The sales gave an impossible number. The agency was off by seven point five points, and ten times more customers changed nothing.
  3. The volunteers were off by twenty points. The smallest sample, four hundred customers drawn by lot, was off by only half a point.
- **Vérifier** : écarts + 7,5 ; + 20 ; − 0,5.

### Page 26 · `retenir` · la phrase à retenir et la question au public
- **Formule** : `\text{biais}=\text{moyenne des estimations}-\text{vraie valeur}` ; phrase : « La taille réduit le hasard, jamais le biais. »
- **Réplique 0 (Lina)** FR : « Un grand échantillon mal choisi reste mal choisi. » EN : « A big sample badly chosen stays badly chosen. »
- **Réplique 1 (John), question et appel à l'action**
  - **Voix FR**
    1. À toi de jouer. Raconte-moi un sondage que tu as vu passer. Comment ses répondants avaient-ils été choisis ?
    2. Dis-le-moi en commentaire. Si la vidéo t'a aidé, clique sur j'aime, partage-la et abonne-toi.
    3. Dans la prochaine vidéo, « Observer ou expérimenter, mesurer juste et repérer les erreurs de données », on verra qu'un chiffre peut tromper même quand l'échantillon est bien choisi.
    4. Mot de fin : « Merci de m'avoir suivi, et à très bientôt ! »
  - **Voix EN**
    1. Your turn. Tell me about a poll you have come across. How were its respondents chosen?
    2. Tell me in the comments. If this video helped, like it, share it and subscribe.
    3. In the next video, “Observing or experimenting, measuring well and spotting data errors”, we will see that a figure can mislead even when the sample is well chosen.
    4. Closing words: “Thank you for watching, and see you very soon!”

### Page 27 · clôture (écran de fin du moteur : logo officiel, variante réglée par `logo.sur_fond_clair`)
Écran de fin standard du moteur. Le logo n'est jamais dessiné ni recoloré.

---

## Fiche-résumé (une page, FR et EN, livrée avec la vidéo)

1. Les quatre sources, avec une force et un point faible chacune ; l'exemple des ventes de détecteurs (1,2 par client).
2. Aléatoire simple, convenance, volontaires : définitions et exemples.
3. Biais = moyenne des estimations − vraie valeur ; la démonstration des 6 paires (50 % contre 66,7 %).
4. Hasard ou biais : la cible ; la taille réduit le hasard, jamais le biais (agence 47,5 % avec 100 ou 1 000 clients).
5. Le tableau des pièges final.

## Illustrations à demander à JG (DEC-048, DEC-052, gabarit de `docs/technique/style-manga.md`)

Objets nouveaux, sans chiffre ni texte sur l'image. Les nombres restent dessinés par le moteur.

1. **Détecteur de fumée** rond, fixé au plafond (page 1).
2. **Grande enveloppe scellée** à la cire (page 1).

La cible et les fléchettes sont dessinées par le moteur, comme les nombres. L’abri à vélos n’est plus illustré : l’exercice type examen tient dans son énoncé.

Prompt prêt à coller (une image par objet, format carré) :

```text
Dans le style exact de la fiche de référence Lina et Cubo (jointe) : [un détecteur de fumée rond fixé au plafond, vu de trois quarts | une grande enveloppe fermée par un cachet de cire, vue de face].
Fond blanc cassé parfaitement uni #F5F3EE, aucun texte, aucun logo, trait d'encre net, couleurs plates, une ombre douce.
Palette : bleu nuit #0B1526, bleu #3E7CB1, jaune #F2B134, orange #E66000. Format carré 1024 x 1024.
```

Les décors existent déjà : `bureau-assurance`, `marche`.

## Contrôles faits

- `python verifier_calculs.py` : tous les nombres recalculés, aucune erreur, y compris les 6 paires de la démonstration.
- Périmètre du plan refait :
  - S1.04 et S1.05 seulement ;
  - aucune probabilité formelle, ni π, ni poids, ni strates ;
  - rien de la vidéo 3 (non-réponse, erreurs de fichier, mesure, observer ou expérimenter) ;
  - vidéo 1 seulement rappelée, page 2.
- Format étudiant :
  - définition formelle d'abord, puis explication simple ;
  - démonstration page 15 ;
  - exemples résolus pas à pas : 1.1, 1.2, 2.1, 2.2, 2.3 ;
  - deux erreurs fréquentes par chapitre au plus ;
  - exercices gradués jusqu'au type examen (pages 10, 22, 23) ;
  - résumé avant la clôture ;
  - question au public et appel à l'action au tutoiement.
- Voix : chaque morceau commence par une majuscule et compte au moins quatre mots. Aucun sigle prononcé.
- Aucun exemple repris des anciennes vidéos.
