# Décrire une étude : population, échantillon, variables et échelles de mesure (Lina, Cubo et John)

**Statut : BROUILLON de conception, non validé par JG.**
Playlist « Parcours statistique », vidéo 1 (DEC-045, DEC-053 ; plan : `docs/parcours/parcours-statistique.md`). Titre EN : « Describing a study: population, sample, variables and measurement scales ». Source de cours : Programme B, bloc B10, unité T01 (`actu-basics-programme-b/src/content/bloc-10/T01.md`), enrichie au format étudiant (`00_STRATEGY/FORMAT_ETUDIANT.md`).

- **Public** : niveau baccalauréat. Rien n'est utilisé qui n'ait été vu au lycée ou enseigné plus tôt dans l'épisode (moyenne et médiane : rappel du lycée, redéfinies à l'écran ; fonction affine : lycée).
- **Durée visée** : environ 18 minutes, 3 chapitres, 41 pages.
- **Personnages** : Lina (étudiante), Cubo (mascotte), John (mentor actuaire). Entreprise fictive : **Actu-Basics Assurance** (FR) / **Actu-Basics Insurance** (EN), annoncée comme fictive.
- **Décors** existants : `bureau-assurance`, `marche`, `arret-bus`, `salle-de-classe`. Objets existants : `moto-taxi`, `contrat`, `dossier`, `smartphone`, `tablette-graphique`, `calculatrice`.
- **Chaque nombre** est recalculé par `verifier_calculs.py` (dans ce dossier) ; le bloc `verifier` de la fiche YAML reprendra les mêmes lignes.
- **Voix** (DEC-043, DEC-044) : chaque phrase commence par une majuscule, fait au moins quatre mots, coupure seulement après « . ! ? … ». Aucun sigle prononcé (« francs » pour FCFA, « degrés Celsius » pour °C). Clôture au tutoiement.

## Compétences de l'épisode

1. Pour une étude donnée, nommer **la population, l'unité statistique, l'échantillon, la variable et l'observation**.
2. Classer une variable (**nominale, ordinale, discrète, continue**) et son **échelle de mesure** (nominale, ordinale, intervalle, rapport), puis choisir un résumé permis.
3. Lire la **granularité** d'une table et calculer une **fréquence de sinistres** avec le bon dénominateur (l'exposition).

## Types de page

Types existants du moteur manga : `question`, `definition`, `calcul`, `erreur`, `exercice`, `retenir`.
Types **à ajouter** (à signaler au fil manga ; aucun ne doit être remplacé par un écran de texte) :

| Type | Animation demandée | Pages |
|---|---|---|
| `sommaire` (fil « état des lieux ») | les 3 compétences qui s'allument l'une après l'autre (peut-être déjà prévu par le fil « Pourcentages, graphiques et hasard ») | 3 |
| `ensembles` | disques emboîtés qui se dessinent : population cible, population couverte, échantillon ; points-unités qui tombent dedans | 6, 7, 9 |
| `tableau` | table de données qui se construit ligne par ligne ; surlignage d'une ligne (unité), d'une colonne (variable), d'une cellule (observation) ; colonne qui s'additionne | 5, 30, 31, 33, 34 |
| `tri` | cartes-variables qui volent vers 4 cases (nominale, ordinale, discrète, continue) | 14, 15, 19 |
| `escalier` | 4 marches qui montent ; à chaque marche, l'opération permise s'ajoute (=, <, −, ÷) et le résumé permis apparaît | 17, 27 |
| `regles` | trois règles graduées alignées (°C, K, °F) ; flèches de 10 à 20 ; les rapports s'affichent | 21, 22 |
| `codage` | deux colonnes de codes 1 à 5 ; le second codage étire l'axe ; les moyennes glissent et se croisent, les médianes restent dans le même ordre | 24 |
| `qcm` | 5 réponses A à E, pause, mauvaises réponses barrées une à une, bonne réponse entourée (existe dans le moteur classique, PR #79) | 28, 39 |

---

## Ouverture

### Page 1 · `question` (décor `bureau-assurance`)
Lina entre, un dossier à la main. John est à son bureau. Onomatopée « BOUM ! » (le dossier tombe), EN « THUD! ».
- **Cartouche** FR : « Fréquence de sinistres : 1 ou 0,89 ? » EN : « Claim frequency: 1 or 0.89? »
- **Voix FR**
  1. Lina arrive chez Actu-Basics Assurance, une entreprise fictive, avec un fichier de sinistres.
  2. Elle a divisé le nombre de sinistres par le nombre de lignes, et elle trouve un sinistre par contrat.
  3. John fronce les sourcils et répond que la bonne réponse est zéro virgule quatre-vingt-neuf.
  4. Qui a raison ? Pour le savoir, il faut d'abord savoir ce que représente une ligne.
- **Voix EN**
  1. Lina walks into Actu-Basics Insurance, a fictional company, with a file of claims.
  2. She divided the number of claims by the number of rows, and she gets one claim per policy.
  3. John frowns and says that the right answer is zero point eight nine.
  4. Who is right? To find out, we first need to know what a row stands for.

### Page 2 · accueil et prérequis (`question`, Cubo au premier plan)
- **Bulle Cubo** : « Prérequis : le niveau bac ! » / « Prerequisite: high school! »
- **Voix FR** : Bienvenue dans le premier épisode du parcours statistique. Ici, aucun prérequis au-delà du baccalauréat. On utilisera seulement la moyenne, la médiane et les fonctions affines vues au lycée, et on les rappellera.
- **Voix EN** : Welcome to the first episode of the statistics path. No prerequisite here beyond high school. We will only use the mean, the median and linear functions from high school, and we will recall them.

### Page 3 · `sommaire`
Trois compétences : 1. Population, unité, variable · 2. Types de variables et échelles de mesure · 3. Granularité et fréquence de sinistres.
- **Voix FR** : À la fin de cet épisode, tu sauras faire trois choses. Nommer la population, l'unité et la variable d'une étude. Classer une variable et choisir le bon résumé. Et calculer une fréquence de sinistres avec le bon dénominateur.
- **Voix EN** : By the end of this episode, you will be able to do three things. Name the population, the unit and the variable of a study. Classify a variable and choose the right summary. And compute a claim frequency with the right denominator.

---

## Chapitre 1 · Population, unité statistique, échantillon, variable

### Page 4 · `question` (décor `arret-bus`, objet `moto-taxi`)
Compétence affichée : « Nommer population, unité, échantillon, variable, observation ».
- **Voix FR**
  1. Chapitre un. Actu-Basics Assurance assure cinq mille conducteurs de moto-taxi à Lomé.
  2. Elle veut connaître leur satisfaction, mais elle ne peut pas appeler tout le monde.
  3. Elle interroge donc deux cents clients. Avant tout calcul, il faut nommer chaque objet de l'étude.
- **Voix EN**
  1. Chapter one. Actu-Basics Insurance covers five thousand motorcycle taxi drivers in Lomé.
  2. It wants to know how satisfied they are, but it cannot call everyone.
  3. So it surveys two hundred customers. Before any calculation, we must name every object of the study.

### Page 5 · `definition` + `tableau` (définitions formelles)
Cinq définitions qui s'empilent, chacune pointant un élément d'une petite table (3 lignes : client, ville, satisfaction).
- **Formules / textes à l'écran** (FR | EN entre parenthèses) :
  - **Population** (population) : ensemble de toutes les unités visées par l'étude.
  - **Unité statistique** (statistical unit) : un élément de la population, sur lequel on observe.
  - **Échantillon** (sample) : sous-ensemble de la population effectivement observé.
  - **Variable** (variable) : application qui associe à chaque unité une valeur ou une catégorie.
  - **Observation** (observation) : la valeur prise par la variable pour une unité donnée.
  - Formule : `X : \Omega \to E,\quad \omega \mapsto X(\omega)` avec la lecture « à chaque unité ω, la variable X associe une valeur X(ω) ».
- **Voix FR**
  1. Définitions. La population est l'ensemble de toutes les unités visées par l'étude.
  2. Une unité statistique est un élément de la population, celui sur lequel on fait l'observation.
  3. L'échantillon est la partie de la population que l'on observe vraiment.
  4. Une variable associe à chaque unité une valeur ou une catégorie. On la note grand X.
  5. Enfin, une observation est la valeur prise par la variable pour une unité précise.
- **Voix EN**
  1. Definitions. The population is the set of all the units targeted by the study.
  2. A statistical unit is one element of the population, the one we actually observe.
  3. The sample is the part of the population that we really observe.
  4. A variable assigns a value or a category to each unit. We write it capital X.
  5. Finally, an observation is the value taken by the variable for one specific unit.

### Page 6 · explication simple (`ensembles`)
Grand disque « 5 000 clients » rempli de points ; 200 points s'allument en jaune ; zoom sur un point = un client ; une étiquette « satisfaction = 4 » sort de ce point.
- **Bulle Cubo** : « Une ligne = une unité ! » / « One row = one unit! »
- **Voix FR**
  1. En clair, l'unité, c'est qui ou quoi on regarde. La variable, c'est ce qu'on lui demande.
  2. L'observation, c'est sa réponse. Dans une table, chaque ligne est une unité et chaque colonne est une variable.
- **Voix EN**
  1. Put simply, the unit is who or what we look at. The variable is what we ask about it.
  2. The observation is its answer. In a table, each row is a unit and each column is a variable.

### Page 7 · `calcul` · Exemple 1.1 (le sondage de satisfaction)
- **Lignes**
  - Population : les 5 000 clients moto-taxi de Lomé
  - Unité : un client
  - Échantillon : les 200 clients interrogés
  - Variable : la satisfaction, notée de 1 à 5
  - Observation : « 4 » pour le client Koffi
  - `\text{taux de sondage}=\dfrac{n}{N}=\dfrac{200}{5\,000}=0{,}04=4\,\%` (EN `\text{sampling fraction}=\dfrac{n}{N}=\dfrac{200}{5{,}000}=0.04=4\%`)
- **Voix FR**
  1. Exemple résolu. La population, ce sont les cinq mille clients moto-taxi de Lomé.
  2. L'unité est un client. L'échantillon, ce sont les deux cents clients interrogés.
  3. La variable est la satisfaction, notée de un à cinq. Si le client Koffi répond quatre, quatre est une observation.
  4. On appelle taux de sondage la taille de l'échantillon divisée par la taille de la population.
  5. Ici, deux cents divisé par cinq mille. On simplifie par cent, cela fait deux sur cinquante.
  6. Puis deux sur cinquante égale quatre sur cent, soit zéro virgule zéro quatre, donc quatre pour cent.
- **Voix EN**
  1. Worked example. The population is the five thousand motorcycle taxi customers in Lomé.
  2. The unit is one customer. The sample is the two hundred customers surveyed.
  3. The variable is satisfaction, rated from one to five. If customer Koffi answers four, four is an observation.
  4. The sampling fraction is the size of the sample divided by the size of the population.
  5. Here, two hundred divided by five thousand. Dividing both by one hundred gives two over fifty.
  6. And two over fifty equals four over one hundred, which is zero point zero four, so four percent.
- **Vérifier** : 200/5000 = 0,04.

### Page 8 · `definition` (population cible et couverture)
- **Textes** : **Population cible** (target population) : celle que l'on veut décrire. **Population couverte** ou base de sondage (sampling frame) : celle que l'on peut réellement atteindre. **Erreur de couverture** (coverage error) : écart dû à la différence entre les deux.
- **Voix FR**
  1. Attention, il y a souvent deux populations différentes.
  2. La population cible est celle que l'on veut décrire. La population couverte est celle que l'on peut vraiment atteindre, par exemple la liste des clients qui ont un téléphone.
  3. Si les deux diffèrent, les conclusions peuvent être faussées. On parle d'erreur de couverture.
- **Voix EN**
  1. Careful, there are often two different populations.
  2. The target population is the one we want to describe. The covered population, or sampling frame, is the one we can really reach, for example the list of customers who have a phone.
  3. If the two differ, the conclusions can be distorted. This is called coverage error.

### Page 9 · `calcul` · Exemple 1.2 (couverture, `ensembles`)
Trois disques emboîtés : « tous les conducteurs de moto-taxi de Lomé » ⊃ « clients d'Actu-Basics Assurance » ⊃ « clients joignables par téléphone » ; une zone hachurée = conducteurs non assurés.
- **Voix FR**
  1. Deuxième exemple. On veut décrire tous les conducteurs de moto-taxi de Lomé, assurés ou non.
  2. Mais la liste ne contient que les clients d'Actu-Basics Assurance qui ont un téléphone.
  3. Les conducteurs non assurés sont dans la cible, mais jamais dans la liste. C'est une erreur de couverture.
  4. Aucun calcul fait sur l'échantillon ne peut corriger ce défaut. Il faut le dire dans le rapport.
- **Voix EN**
  1. Second example. We want to describe all motorcycle taxi drivers in Lomé, insured or not.
  2. But the list only contains Actu-Basics Insurance customers who have a phone.
  3. Uninsured drivers are in the target, but never in the list. This is coverage error.
  4. No calculation on the sample can fix this flaw. It must be stated in the report.

### Page 10 · `erreur` · Erreur fréquente 1.1
- **Faux** : « La population, ce sont les 200 personnes interrogées. » / « The population is the 200 people surveyed. »
- **Correction** : 200 = échantillon ; population = 5 000.
- **Voix FR**
  1. Erreur fréquente, confondre la population et l'échantillon.
  2. Les deux cents personnes interrogées forment l'échantillon. La population, ce sont les cinq mille clients que l'on veut décrire.
- **Voix EN**
  1. A common mistake is mixing up the population and the sample.
  2. The two hundred people surveyed form the sample. The population is the five thousand customers we want to describe.

### Page 11 · `erreur` · Erreur fréquente 1.2
- **Faux** : « L'unité, c'est la satisfaction. » **Correction** : unité = le client ; satisfaction = variable.
- **Voix FR**
  1. Autre piège, prendre la variable pour l'unité.
  2. On n'observe pas une satisfaction, on observe un client. La satisfaction est ce que l'on mesure sur lui.
- **Voix EN**
  1. Another trap is taking the variable for the unit.
  2. We don't observe a satisfaction, we observe a customer. Satisfaction is what we measure on that customer.

### Page 12 · `exercice` · Exercice 1.1 (application directe)
- **Énoncé** : « Au marché de Cotonou, on pèse 30 paniers de mangues parmi les 600 arrivés ce matin. Nomme la population, l'unité, l'échantillon et la variable. » (décor `marche`, objet `panier-mangues`)
- **Correction** : population = les 600 paniers ; unité = un panier ; échantillon = les 30 paniers pesés ; variable = la masse du panier ; taux de sondage 30/600 = 0,05.
- **Voix FR**
  1. À toi de jouer ! Au marché de Cotonou, on pèse trente paniers de mangues parmi les six cents arrivés ce matin. Nomme la population, l'unité, l'échantillon et la variable. Mets sur pause.
  2. La population, ce sont les six cents paniers. L'unité est un panier.
  3. L'échantillon, ce sont les trente paniers pesés. La variable est la masse d'un panier.
  4. Bonus, le taux de sondage vaut trente sur six cents, soit un sur vingt, donc cinq pour cent.
- **Voix EN**
  1. Your turn! At the Cotonou market, thirty baskets of mangoes are weighed out of the six hundred that arrived this morning. Name the population, the unit, the sample and the variable. Pause the video.
  2. The population is the six hundred baskets. The unit is one basket.
  3. The sample is the thirty baskets weighed. The variable is the mass of a basket.
  4. Bonus, the sampling fraction is thirty over six hundred, one over twenty, so five percent.
- **Vérifier** : 30/600 = 0,05. *(ligne à ajouter à `verifier_calculs.py` dans la fiche : déjà couverte ci-dessous)*

### Page 13 · `exercice` · Exercice 1.2 (intermédiaire, couverture)
- **Énoncé** : « Actu-Basics Assurance veut connaître l'avis des habitants de Douala sur l'assurance santé. Elle publie un questionnaire sur son application mobile. Quelle est la population cible ? La population couverte ? Quel risque ? »
- **Correction** : cible = habitants de Douala ; couverte = utilisateurs de l'application ; risque = erreur de couverture (personnes sans smartphone ou non clientes absentes), et en plus des réponses volontaires.
- **Voix FR**
  1. Exercice intermédiaire. Actu-Basics Assurance veut l'avis des habitants de Douala sur l'assurance santé, et publie un questionnaire sur son application. Cherche la population cible, la population couverte et le risque. Pause !
  2. La cible, ce sont tous les habitants de Douala. Mais seuls les utilisateurs de l'application peuvent répondre.
  3. Les personnes sans smartphone ou non clientes sont exclues. C'est une erreur de couverture.
  4. En plus, seuls les volontaires répondent, ce qui peut encore déformer le résultat.
- **Voix EN**
  1. Intermediate exercise. Actu-Basics Insurance wants the opinion of Douala residents on health insurance, and posts a survey in its app. Find the target population, the covered population and the risk. Pause!
  2. The target is all residents of Douala. But only the app's users can answer.
  3. People without a smartphone, or who are not customers, are left out. This is coverage error.
  4. On top of that, only volunteers answer, which can distort the result even more.

---

## Chapitre 2 · Types de variables et échelles de mesure

### Page 14 · `definition` + `tri` (les quatre types)
Compétence affichée : « Classer une variable et choisir un résumé permis ».
- **Textes** :
  - **Qualitative nominale** (nominal) : catégories sans ordre. Ex. ville, branche d'assurance.
  - **Qualitative ordinale** (ordinal) : catégories ordonnées. Ex. satisfaction de 1 à 5.
  - **Quantitative discrète** (discrete) : valeurs que l'on peut compter une à une. Ex. nombre de sinistres.
  - **Quantitative continue** (continuous) : mesure sur un continuum. Ex. montant, durée, masse.
- **Voix FR**
  1. Chapitre deux. Une variable est qualitative quand ses valeurs sont des catégories, et quantitative quand ce sont des nombres qui mesurent une quantité.
  2. Une variable qualitative est nominale si ses catégories n'ont pas d'ordre, comme la ville.
  3. Elle est ordinale si ses catégories sont ordonnées, comme la satisfaction de un à cinq.
  4. Une variable quantitative est discrète si l'on peut compter ses valeurs une à une, comme le nombre de sinistres.
  5. Elle est continue si elle peut prendre toutes les valeurs d'un intervalle, comme un montant ou une durée.
- **Voix EN**
  1. Chapter two. A variable is qualitative when its values are categories, and quantitative when they are numbers that measure an amount.
  2. A qualitative variable is nominal if its categories have no order, like the city.
  3. It is ordinal if its categories are ordered, like satisfaction from one to five.
  4. A quantitative variable is discrete if its values can be counted one by one, like the number of claims.
  5. It is continuous if it can take any value in an interval, like an amount or a duration.

### Page 15 · `tri` · explication simple
Les cartes « Ville », « Satisfaction », « Nb sinistres », « Montant » volent dans leurs cases. Cubo tient une carte « N° contrat 1047 » et hésite.
- **Bulle Cubo** : « Un numéro, c'est un nombre ? » / « A number is a quantity? »
- **Voix FR**
  1. Le test simple, c'est de se demander si une moyenne aurait un sens. Pour la ville, non. Pour un montant, oui.
  2. Attention, un nombre n'est pas forcément une quantité. Le numéro de contrat mille quarante-sept est une étiquette.
- **Voix EN**
  1. The simple test is to ask whether an average would make sense. For the city, no. For an amount, yes.
  2. Careful, a number is not always a quantity. Policy number ten forty-seven is a label.

### Page 16 · `definition` (les quatre échelles de mesure)
- **Textes** : **Nominale** : on peut seulement dire égal ou différent. **Ordinale** : on peut en plus ranger. **D'intervalle** (interval) : les écarts ont un sens, le zéro est conventionnel. **De rapport** (ratio) : il existe un zéro absolu, les rapports ont un sens.
- **Voix FR**
  1. Définition. L'échelle de mesure dit quelles opérations ont un sens sur les valeurs.
  2. Sur une échelle nominale, on peut seulement dire si deux valeurs sont égales ou différentes.
  3. Sur une échelle ordinale, on peut en plus les ranger de la plus petite à la plus grande.
  4. Sur une échelle d'intervalle, les écarts ont un sens, mais le zéro est choisi par convention.
  5. Sur une échelle de rapport, il existe un vrai zéro, et dire deux fois plus a un sens.
- **Voix EN**
  1. Definition. The measurement scale tells us which operations make sense on the values.
  2. On a nominal scale, we can only say whether two values are equal or different.
  3. On an ordinal scale, we can also rank them from smallest to largest.
  4. On an interval scale, differences make sense, but zero is chosen by convention.
  5. On a ratio scale, there is a true zero, and saying twice as much makes sense.

### Page 17 · `escalier` (opérations et résumés permis)
| Marche | Opération ajoutée | Résumé permis (nouveau) |
|---|---|---|
| Nominale | `=,\ \neq` | effectifs, mode |
| Ordinale | `<` | médiane, quantiles |
| Intervalle | `x_1-x_2` | moyenne, écart-type |
| Rapport | `x_1/x_2` | « deux fois plus », coefficient de variation (vu plus tard) |
- **Voix FR**
  1. On peut voir les échelles comme un escalier. Chaque marche garde les opérations de la marche du dessous, et en ajoute une.
  2. Nominale, on compte les effectifs et on cherche le mode, la catégorie la plus fréquente.
  3. Ordinale, on peut aussi prendre la médiane, la valeur du milieu une fois les données rangées.
  4. Intervalle, on peut aussi faire des différences et donc calculer une moyenne.
  5. Rapport, on peut enfin diviser deux valeurs et dire deux fois plus.
- **Voix EN**
  1. You can picture the scales as a staircase. Each step keeps the operations of the step below, and adds one.
  2. Nominal, we count frequencies and find the mode, the most frequent category.
  3. Ordinal, we can also take the median, the middle value once the data are sorted.
  4. Interval, we can also take differences, and therefore compute a mean.
  5. Ratio, we can finally divide two values and say twice as much.

### Page 18 · rappel lycée (`calcul`, sans pause)
- **Lignes** : `\bar x=\dfrac{x_1+\dots+x_n}{n}` ; médiane = valeur du milieu des données rangées (ou moyenne des deux valeurs du milieu si n est pair) ; mode = valeur la plus fréquente.
- **Voix FR**
  1. Petit rappel du lycée. La moyenne, c'est la somme des valeurs divisée par leur nombre.
  2. La médiane, c'est la valeur du milieu quand on range les données. Si leur nombre est pair, on prend la moyenne des deux valeurs du milieu.
- **Voix EN**
  1. A quick high school reminder. The mean is the sum of the values divided by how many there are.
  2. The median is the middle value once the data are sorted. If there is an even number of values, we take the mean of the two middle ones.

### Page 19 · `calcul` + `tri` · Exemple 2.1 (classer la table d'Actu-Basics Assurance)
| Variable | Type | Échelle |
|---|---|---|
| Ville | nominale | nominale |
| N° de contrat | nominale (identifiant) | nominale |
| Satisfaction 1 à 5 | ordinale | ordinale |
| Nombre de sinistres | discrète | rapport |
| Montant d'un sinistre | continue | rapport |
| Température le jour du sinistre (°C) | continue | intervalle |
- **Voix FR**
  1. Exemple résolu, classons les colonnes du fichier d'Actu-Basics Assurance.
  2. La ville et le numéro de contrat sont nominaux. La satisfaction est ordinale.
  3. Le nombre de sinistres est discret, et zéro sinistre est un vrai zéro. C'est une échelle de rapport.
  4. Le montant est continu, avec un vrai zéro, donc aussi une échelle de rapport.
  5. La température en degrés Celsius est continue, mais sur une échelle d'intervalle. Voyons pourquoi.
- **Voix EN**
  1. Worked example, let's classify the columns of the Actu-Basics Insurance file.
  2. City and policy number are nominal. Satisfaction is ordinal.
  3. The number of claims is discrete, and zero claims is a true zero. It is a ratio scale.
  4. The amount is continuous, with a true zero, so it is also a ratio scale.
  5. Temperature in degrees Celsius is continuous, but on an interval scale. Let's see why.

### Page 20 · `definition` (démonstration, mise en place)
- **Formule** : changement d'unité affine `y=a\,x+b,\ a>0` ; pour la température `F=1{,}8\,C+32` et `K=C+273{,}15`.
- **Voix FR**
  1. Démonstration. Changer d'unité de température, c'est appliquer une fonction affine, y égale a x plus b.
  2. Les degrés Fahrenheit valent un virgule huit fois les degrés Celsius, plus trente-deux.
  3. Les kelvins valent les degrés Celsius plus deux cent soixante-treize virgule quinze.
- **Voix EN**
  1. Proof. Changing the unit of temperature means applying a linear function, y equals a x plus b.
  2. Degrees Fahrenheit equal one point eight times degrees Celsius, plus thirty-two.
  3. Kelvins equal degrees Celsius plus two hundred seventy-three point one five.

### Page 21 · `regles` · les rapports ne tiennent pas
- **Lignes**
  - `\dfrac{20\ °\mathrm{C}}{10\ °\mathrm{C}}=2`
  - `10\ °\mathrm{C}=50\ °\mathrm{F},\quad 20\ °\mathrm{C}=1{,}8\times 20+32=68\ °\mathrm{F}`
  - `\dfrac{68}{50}=1{,}36`
  - `\dfrac{293{,}15}{283{,}15}\approx 1{,}035`
- **Voix FR**
  1. Il fait dix degrés Celsius à six heures, et vingt degrés à midi. Fait-il deux fois plus chaud ?
  2. En Celsius, vingt divisé par dix donne deux.
  3. En Fahrenheit, dix degrés Celsius donnent un virgule huit fois dix plus trente-deux, soit cinquante. Vingt degrés donnent trente-six plus trente-deux, soit soixante-huit.
  4. Soixante-huit divisé par cinquante donne un virgule trente-six, et non deux.
  5. En kelvins, deux cent quatre-vingt-treize virgule quinze divisé par deux cent quatre-vingt-trois virgule quinze donne environ un virgule zéro trois cinq.
  6. Le même fait donne trois rapports différents. Le rapport n'a donc aucun sens sur cette échelle.
- **Voix EN**
  1. It is ten degrees Celsius at six in the morning, and twenty degrees at noon. Is it twice as hot?
  2. In Celsius, twenty divided by ten gives two.
  3. In Fahrenheit, ten degrees Celsius give one point eight times ten plus thirty-two, which is fifty. Twenty degrees give thirty-six plus thirty-two, which is sixty-eight.
  4. Sixty-eight divided by fifty gives one point three six, not two.
  5. In kelvins, two hundred ninety-three point one five divided by two hundred eighty-three point one five gives about one point zero three five.
  6. The same fact gives three different ratios. So a ratio has no meaning on this scale.
- **Vérifier** : 1,8 × 20 + 32 = 68 ; 68/50 = 1,36 ; 293,15/283,15 ≈ 1,0353.

### Page 22 · `regles` + `calcul` · les écarts tiennent (preuve générale)
- **Lignes**
  - `\dfrac{30-20}{20-10}=1\qquad \dfrac{86-68}{68-50}=\dfrac{18}{18}=1`
  - `y_1-y_2=(a x_1+b)-(a x_2+b)=a\,(x_1-x_2)`
  - `\dfrac{y_1-y_2}{y_3-y_4}=\dfrac{a\,(x_1-x_2)}{a\,(x_3-x_4)}=\dfrac{x_1-x_2}{x_3-x_4}`
  - `\dfrac{y_1}{y_2}=\dfrac{a x_1+b}{a x_2+b}\neq\dfrac{x_1}{x_2}\ \text{si}\ b\neq 0`
- **Voix FR**
  1. Comparons maintenant des écarts. De dix à vingt degrés, puis de vingt à trente, l'écart est le même. Le rapport des écarts vaut un.
  2. En Fahrenheit, trente degrés Celsius donnent quatre-vingt-six. Les écarts valent dix-huit et dix-huit, et leur rapport vaut encore un.
  3. Prouvons-le en général. y un moins y deux égale a x un plus b, moins a x deux moins b.
  4. Les b s'annulent, il reste a fois x un moins x deux.
  5. Dans un rapport de deux écarts, le facteur a se simplifie. Le rapport des écarts ne dépend donc pas de l'unité.
  6. Pour un rapport de valeurs, le b reste au numérateur et au dénominateur, et ne se simplifie pas. Tout vient du zéro choisi par convention.
- **Voix EN**
  1. Now let's compare differences. From ten to twenty degrees, then from twenty to thirty, the difference is the same. The ratio of the differences is one.
  2. In Fahrenheit, thirty degrees Celsius give eighty-six. The differences are eighteen and eighteen, and their ratio is still one.
  3. Let's prove it in general. y one minus y two equals a x one plus b, minus a x two minus b.
  4. The b terms cancel out, leaving a times x one minus x two.
  5. In a ratio of two differences, the factor a cancels. So the ratio of differences does not depend on the unit.
  6. For a ratio of values, b stays in the numerator and the denominator, and does not cancel. It all comes from the zero chosen by convention.
- **Vérifier** : 1,8 × 30 + 32 = 86 ; 86 − 68 = 18 ; 68 − 50 = 18.

### Page 23 · `calcul` · Exemple 2.2 (échelle de rapport, montants)
- **Lignes** : `y=\dfrac{x}{655{,}957}` (francs CFA → euros, parité fixe) ; `300\,000\ \mathrm{F}\to 457{,}35\ €` ; `150\,000\ \mathrm{F}\to 228{,}67\ €` ; `\dfrac{457{,}35}{228{,}67}=2=\dfrac{300\,000}{150\,000}`.
- **Voix FR**
  1. Avec un montant, c'est différent. Pour passer des francs aux euros, on divise par six cent cinquante-cinq virgule neuf cinq sept.
  2. C'est une fonction y égale a x, sans terme b, car zéro franc vaut zéro euro.
  3. Un sinistre de trois cent mille francs vaut environ quatre cent cinquante-sept euros. Un sinistre de cent cinquante mille francs vaut environ deux cent vingt-huit euros.
  4. Le rapport vaut deux dans les deux unités. Sur une échelle de rapport, dire deux fois plus cher a un sens.
- **Voix EN**
  1. With an amount, things are different. To go from francs to euros, we divide by six hundred fifty-five point nine five seven.
  2. This is a function y equals a x, with no b term, because zero francs is zero euros.
  3. A claim of three hundred thousand francs is worth about four hundred fifty-seven euros. A claim of one hundred fifty thousand francs is worth about two hundred twenty-eight euros.
  4. The ratio is two in both units. On a ratio scale, saying twice as expensive makes sense.
- **Vérifier** : 300 000/655,957 ≈ 457,35 ; 150 000/655,957 ≈ 228,67 ; rapport = 2.

### Page 24 · `codage` · Exemple 2.3 (démonstration : pourquoi pas de moyenne sur une échelle ordinale)
Deux agences. A : réponses 2, 2, 4. B : réponses 1, 3, 3.
- **Lignes**
  - Codage 1 (1, 2, 3, 4, 5) : `\bar x_A=\dfrac{2+2+4}{3}=\dfrac{8}{3}\approx 2{,}67\qquad \bar x_B=\dfrac{1+3+3}{3}=\dfrac{7}{3}\approx 2{,}33`
  - Codage 2 (1, 2, 4, 4,5, 5) : `\bar x_A=\dfrac{2+2+4{,}5}{3}=\dfrac{8{,}5}{3}\approx 2{,}83\qquad \bar x_B=\dfrac{1+4+4}{3}=\dfrac{9}{3}=3`
  - Médianes : codage 1, A = 2 < B = 3 ; codage 2, A = 2 < B = 4.
- **Voix FR**
  1. Démonstration pour une échelle ordinale. Deux agences notent leur satisfaction. L'agence A répond deux, deux et quatre. L'agence B répond un, trois et trois.
  2. Avec les codes un à cinq, la moyenne de A vaut deux plus deux plus quatre, soit huit, divisé par trois, environ deux virgule soixante-sept.
  3. La moyenne de B vaut un plus trois plus trois, soit sept, divisé par trois, environ deux virgule trente-trois. A semble devant.
  4. Mais les codes sont arbitraires. Gardons le même ordre avec d'autres codes, un, deux, quatre, quatre virgule cinq et cinq.
  5. A devient deux plus deux plus quatre virgule cinq, soit huit virgule cinq, divisé par trois, environ deux virgule quatre-vingt-trois.
  6. B devient un plus quatre plus quatre, soit neuf, divisé par trois, soit trois. Cette fois, B est devant !
  7. Les médianes, elles, donnent toujours B devant A, quel que soit le codage. La médiane ne dépend que de l'ordre.
- **Voix EN**
  1. Proof for an ordinal scale. Two branches rate their satisfaction. Branch A answers two, two and four. Branch B answers one, three and three.
  2. With codes one to five, the mean of A is two plus two plus four, which is eight, divided by three, about two point six seven.
  3. The mean of B is one plus three plus three, which is seven, divided by three, about two point three three. A seems ahead.
  4. But the codes are arbitrary. Let's keep the same order with other codes, one, two, four, four point five and five.
  5. A becomes two plus two plus four point five, which is eight point five, divided by three, about two point eight three.
  6. B becomes one plus four plus four, which is nine, divided by three, which is three. This time, B is ahead!
  7. The medians always put B ahead of A, whatever the coding. The median only depends on the order.
- **Vérifier** : 8/3, 7/3, 8,5/3, 3 ; médianes 2, 3, 2, 4 ; inversion du classement des moyennes.

### Page 25 · `erreur` · Erreur fréquente 2.1
- **Faux** : « Ville moyenne = 2,1 (1 = Dakar, 2 = Abidjan, 3 = Douala) ». **Correction** : variable nominale, on donne le mode.
- **Voix FR**
  1. Erreur fréquente, calculer la moyenne d'un code de ville. On trouve deux virgule un, mais cela ne veut rien dire.
  2. Une ville n'est pas une quantité. Pour une variable nominale, on donne les effectifs et le mode.
- **Voix EN**
  1. A common mistake is computing the mean of a city code. We get two point one, but it means nothing.
  2. A city is not a quantity. For a nominal variable, we report counts and the mode.

### Page 26 · `erreur` · Erreur fréquente 2.2
- **Faux** : « 20 °C, c'est deux fois plus chaud que 10 °C. » **Correction** : échelle d'intervalle ; on peut dire « 10 degrés de plus ».
- **Voix FR**
  1. Autre erreur, dire que vingt degrés Celsius, c'est deux fois plus chaud que dix degrés.
  2. Sur une échelle d'intervalle, on compare des écarts. On peut dire qu'il fait dix degrés de plus, pas deux fois plus chaud.
- **Voix EN**
  1. Another mistake is saying that twenty degrees Celsius is twice as hot as ten degrees.
  2. On an interval scale, we compare differences. We can say it is ten degrees warmer, not twice as hot.

### Page 27 · `exercice` + `escalier` · Exercice 2.1 (application directe)
- **Énoncé** : « Donne le type et l'échelle : (a) branche d'assurance (auto, santé, habitation) ; (b) âge du conducteur en années ; (c) année de naissance ; (d) niveau d'études (aucun, primaire, secondaire, supérieur). »
- **Correction** : (a) nominale ; (b) continue (souvent arrondie), rapport ; (c) intervalle (l'an zéro est une convention) ; (d) ordinale.
- **Voix FR**
  1. À toi ! Donne le type et l'échelle de quatre variables. La branche d'assurance, l'âge en années, l'année de naissance, et le niveau d'études. Pause !
  2. La branche est nominale. L'âge est quantitatif, avec un vrai zéro, donc une échelle de rapport.
  3. Piège, l'année de naissance. L'an zéro est une convention du calendrier, donc c'est une échelle d'intervalle. Une différence d'années a un sens, un rapport non.
  4. Enfin, le niveau d'études est ordinal. Il a un ordre, mais pas d'écarts égaux.
- **Voix EN**
  1. Your turn! Give the type and the scale of four variables. The line of insurance, age in years, year of birth, and education level. Pause!
  2. The line of insurance is nominal. Age is quantitative, with a true zero, so a ratio scale.
  3. Trap, the year of birth. Year zero is a calendar convention, so it is an interval scale. A difference of years makes sense, a ratio does not.
  4. Finally, education level is ordinal. It has an order, but not equal gaps.

### Page 28 · `qcm` · Exercice 2.2 (intermédiaire)
- **Énoncé** : « Cinq clients notent un service de 1 à 5 : 1, 2, 2, 4, 5. On recode la réponse 5 en 10 (l'ordre est inchangé). Quel résumé ne change pas ? (A) la moyenne (B) la médiane (C) la somme (D) l'écart entre max et min (E) aucun. »
- **Correction** : moyenne 14/5 = 2,8 → 19/5 = 3,8 ; médiane 2 → 2. Réponse **B**.
- **Voix FR**
  1. Exercice intermédiaire. Cinq clients répondent un, deux, deux, quatre et cinq. On recode la réponse cinq en dix, l'ordre ne change pas. Quel résumé reste le même ? Pause !
  2. Avant, la moyenne vaut un plus deux plus deux plus quatre plus cinq, soit quatorze, divisé par cinq, donc deux virgule huit.
  3. Après, la somme vaut dix-neuf, et la moyenne vaut dix-neuf divisé par cinq, soit trois virgule huit. Elle change.
  4. La médiane est la troisième valeur rangée, deux, avant comme après. La bonne réponse est B.
- **Voix EN**
  1. Intermediate exercise. Five customers answer one, two, two, four and five. We recode the answer five as ten, and the order does not change. Which summary stays the same? Pause!
  2. Before, the mean is one plus two plus two plus four plus five, which is fourteen, divided by five, so two point eight.
  3. After, the sum is nineteen, and the mean is nineteen divided by five, which is three point eight. It changes.
  4. The median is the third sorted value, two, before and after. The right answer is B.
- **Vérifier** : 14/5 = 2,8 ; 19/5 = 3,8 ; médiane 2.

---

## Chapitre 3 · Structure d'une table et granularité

### Page 29 · `definition` (table, clé, granularité, exposition)
Compétence affichée : « Calculer une fréquence avec le bon dénominateur ».
- **Textes** : **Table rectangulaire** : lignes = unités, colonnes = variables, cellules = observations. **Clé** (key) : variable qui identifie chaque ligne de façon unique. **Granularité** (granularity) : ce que représente une ligne. **Exposition** (exposure) : durée pendant laquelle un contrat est couvert, en années ; un contrat couvert six mois compte 0,5 contrat-année.
- **Formule** : `\text{fréquence}=\dfrac{\text{nombre de sinistres}}{\text{exposition totale}}` (EN `\text{frequency}=\dfrac{\text{number of claims}}{\text{total exposure}}`)
- **Voix FR**
  1. Chapitre trois. Une table de données est rectangulaire. Les lignes sont les unités, les colonnes sont les variables, et chaque cellule est une observation.
  2. La clé est une colonne qui identifie chaque ligne sans doublon, comme le numéro de contrat.
  3. La granularité, c'est ce que représente une ligne. Un contrat, un sinistre, un client ou un paiement.
  4. L'exposition est la durée pendant laquelle un contrat est couvert, comptée en années. Six mois comptent pour un demi contrat-année.
  5. La fréquence de sinistres est le nombre de sinistres divisé par l'exposition totale.
- **Voix EN**
  1. Chapter three. A data table is rectangular. Rows are units, columns are variables, and each cell is an observation.
  2. The key is a column that identifies each row with no duplicates, like the policy number.
  3. Granularity is what one row stands for. A policy, a claim, a customer or a payment.
  4. Exposure is the length of time a policy is covered, counted in years. Six months count as half a policy-year.
  5. Claim frequency is the number of claims divided by the total exposure.

### Page 30 · `tableau` · explication simple (deux tables, deux granularités)
À gauche, table « Contrats » (une ligne par contrat) ; à droite, table « Sinistres » (une ligne par sinistre). Des flèches relient les sinistres à leur contrat par la clé.
- **Bulle Cubo** : « Une ligne, c'est quoi ici ? » / « What is a row here? »
- **Voix FR**
  1. Le même portefeuille peut être rangé de deux façons. Dans la table des contrats, une ligne est un contrat.
  2. Dans la table des sinistres, une ligne est un sinistre, et un même contrat peut avoir plusieurs lignes. Avant tout calcul, demande-toi ce qu'est une ligne.
- **Voix EN**
  1. The same portfolio can be stored in two ways. In the policy table, a row is a policy.
  2. In the claims table, a row is a claim, and the same policy can have several rows. Before any calculation, ask yourself what one row is.

### Page 31 · `tableau` + `calcul` · Exemple 3.1 (expositions entières)
Table « Contrats moto-taxi 2025 » : 5 contrats couverts toute l'année, sinistres 0, 1, 0, 2, 0.
- **Lignes** : `0+1+0+2+0=3` ; `\text{exposition}=5\times 1=5` ; `\text{fréquence}=\dfrac{3}{5}=0{,}6`
- **Voix FR**
  1. Premier exemple. Cinq contrats moto-taxi sont couverts toute l'année deux mille vingt-cinq.
  2. Ils ont zéro, un, zéro, deux et zéro sinistres. La colonne s'additionne, cela fait trois sinistres.
  3. Chaque contrat compte pour un contrat-année, donc l'exposition totale vaut cinq.
  4. La fréquence vaut trois divisé par cinq, soit zéro virgule six sinistre par contrat-année.
- **Voix EN**
  1. First example. Five motorcycle taxi policies are covered for the whole year twenty twenty-five.
  2. They have zero, one, zero, two and zero claims. Adding up the column gives three claims.
  3. Each policy counts as one policy-year, so the total exposure is five.
  4. The frequency is three divided by five, which is zero point six claims per policy-year.
- **Vérifier** : 3/5 = 0,6.

### Page 32 · `calcul` · Exemple 3.2 (expositions partielles : le fichier de Lina)
Table de 6 contrats :
| Contrat | Exposition (années) | Sinistres |
|---|---|---|
| C-101 | 1 | 0 |
| C-102 | 1 | 2 |
| C-103 | 0,5 | 1 |
| C-104 | 1 | 0 |
| C-105 | 0,25 | 0 |
| C-106 | 0,75 | 1 |
- **Lignes** : `0+2+1+0+0+1=4` ; `1+1+0{,}5+1+0{,}25+0{,}75=4{,}5` ; `\text{fréquence}=\dfrac{4}{4{,}5}=\dfrac{8}{9}\approx 0{,}89`
- **Voix FR**
  1. Revenons au fichier de Lina. Six contrats, mais tous ne sont pas couverts toute l'année.
  2. Le contrat cent trois est couvert six mois, soit zéro virgule cinq. Le cent cinq, trois mois, soit zéro virgule vingt-cinq. Le cent six, neuf mois, soit zéro virgule soixante-quinze.
  3. Les sinistres font zéro plus deux plus un plus zéro plus zéro plus un, soit quatre.
  4. L'exposition fait un plus un plus zéro virgule cinq plus un plus zéro virgule vingt-cinq plus zéro virgule soixante-quinze, soit quatre virgule cinq.
  5. La fréquence vaut quatre divisé par quatre virgule cinq. On multiplie en haut et en bas par deux, cela donne huit neuvièmes, environ zéro virgule quatre-vingt-neuf.
  6. John avait raison. Lina avait divisé quatre sinistres par les quatre lignes de la table des sinistres, ce qui donne un. Une ligne n'était pas un contrat.
- **Voix EN**
  1. Back to Lina's file. Six policies, but not all of them are covered for the whole year.
  2. Policy one-oh-three is covered for six months, so zero point five. Policy one-oh-five, three months, so zero point two five. Policy one-oh-six, nine months, so zero point seven five.
  3. The claims add up to zero plus two plus one plus zero plus zero plus one, which is four.
  4. The exposure adds up to one plus one plus zero point five plus one plus zero point two five plus zero point seven five, which is four point five.
  5. The frequency is four divided by four point five. Multiplying top and bottom by two gives eight ninths, about zero point eight nine.
  6. John was right. Lina had divided four claims by the four rows of the claims table, which gives one. A row was not a policy.
- **Vérifier** : somme = 4 ; exposition = 4,5 ; 4/4,5 = 8/9 ≈ 0,889.

### Page 33 · `erreur` · Erreur fréquente 3.1 (ignorer l'exposition)
- **Faux** : `\dfrac{4}{6}\approx 0{,}67` **Correction** : `\dfrac{4}{4{,}5}\approx 0{,}89`
- **Voix FR**
  1. Erreur fréquente, diviser par le nombre de contrats au lieu de l'exposition. Quatre divisé par six donne environ zéro virgule soixante-sept.
  2. C'est trop bas, car trois contrats n'ont pas été couverts toute l'année. Il faut diviser par l'exposition, quatre virgule cinq.
- **Voix EN**
  1. A common mistake is dividing by the number of policies instead of the exposure. Four divided by six gives about zero point six seven.
  2. That is too low, because three policies were not covered for the whole year. You must divide by the exposure, four point five.

### Page 34 · `erreur` · Erreur fréquente 3.2 (fréquence ou part de contrats sinistrés)
- **Faux** : « 3 contrats sur 6 ont eu un sinistre, donc la fréquence vaut 0,5. » **Correction** : 3/6 = 0,5 est la **part de contrats sinistrés**, une autre grandeur ; le contrat C-102 a eu deux sinistres.
- **Voix FR**
  1. Autre piège, confondre la fréquence avec la part de contrats sinistrés.
  2. Trois contrats sur six ont eu au moins un sinistre, soit la moitié. Mais le contrat cent deux en a eu deux, et ils comptent tous les deux dans la fréquence.
  3. Ce sont deux grandeurs différentes, avec deux granularités différentes. Il faut toujours dire laquelle on calcule.
- **Voix EN**
  1. Another trap is confusing frequency with the share of policies that had a claim.
  2. Three policies out of six had at least one claim, which is half. But policy one-oh-two had two claims, and both count in the frequency.
  3. These are two different quantities, with two different granularities. Always say which one you are computing.
- **Vérifier** : 3/6 = 0,5.

### Page 35 · `exercice` · Exercice 3.1 (application directe)
- **Énoncé** : « 10 contrats, tous couverts un an, totalisent 7 sinistres. Fréquence ? »
- **Correction** : `\dfrac{7}{10}=0{,}7`
- **Voix FR**
  1. À toi ! Dix contrats, tous couverts un an, totalisent sept sinistres. Quelle est la fréquence ? Pause !
  2. L'exposition vaut dix fois un, soit dix contrats-années. La fréquence vaut sept divisé par dix, soit zéro virgule sept.
- **Voix EN**
  1. Your turn! Ten policies, all covered for one year, have seven claims in total. What is the frequency? Pause!
  2. The exposure is ten times one, so ten policy-years. The frequency is seven divided by ten, which is zero point seven.
- **Vérifier** : 7/10 = 0,7.

### Page 36 · `exercice` · Exercice 3.2 (intermédiaire)
- **Énoncé** : « Quatre contrats : 12 mois et 1 sinistre ; 6 mois et 0 ; 3 mois et 1 ; 9 mois et 0. Fréquence ? »
- **Correction** : exposition `1+0{,}5+0{,}25+0{,}75=2{,}5` ; sinistres 2 ; `\dfrac{2}{2{,}5}=0{,}8`
- **Voix FR**
  1. Exercice intermédiaire. Quatre contrats. Douze mois et un sinistre, six mois et aucun, trois mois et un sinistre, neuf mois et aucun. Calcule la fréquence. Pause !
  2. On convertit les mois en années. Un, zéro virgule cinq, zéro virgule vingt-cinq et zéro virgule soixante-quinze.
  3. L'exposition totale vaut deux virgule cinq. Il y a deux sinistres.
  4. La fréquence vaut deux divisé par deux virgule cinq, soit zéro virgule huit.
- **Voix EN**
  1. Intermediate exercise. Four policies. Twelve months and one claim, six months and none, three months and one claim, nine months and none. Compute the frequency. Pause!
  2. Convert months into years. One, zero point five, zero point two five and zero point seven five.
  3. The total exposure is two point five. There are two claims.
  4. The frequency is two divided by two point five, which is zero point eight.
- **Vérifier** : 1 + 0,5 + 0,25 + 0,75 = 2,5 ; 2/2,5 = 0,8.

### Page 37 · `exercice` · Exercice 3.3 (type examen, en plusieurs questions)
- **Énoncé** : « Un portefeuille compte 8 contrats, pour une exposition totale de 6,4 contrats-années. La table des sinistres a 5 lignes, qui concernent 3 contrats distincts. (a) Quelle est la granularité de chaque table ? (b) Calcule la fréquence de sinistres. (c) Calcule la part de contrats sinistrés. (d) Un collègue trouve 5/8 = 0,625 : quelle est son erreur ? »
- **Correction** : (a) contrats : une ligne par contrat ; sinistres : une ligne par sinistre. (b) `\dfrac{5}{6{,}4}=0{,}78125\approx 0{,}78`. (c) `\dfrac{3}{8}=0{,}375`. (d) Il divise par le nombre de contrats et non par l'exposition.
- **Voix FR**
  1. Exercice de type examen. Huit contrats, exposition totale six virgule quatre contrats-années. La table des sinistres a cinq lignes, qui concernent trois contrats. Réponds aux quatre questions. Pause !
  2. Question a. La table des contrats a une ligne par contrat. La table des sinistres a une ligne par sinistre.
  3. Question b. La fréquence vaut cinq divisé par six virgule quatre. Cinquante divisé par soixante-quatre donne zéro virgule sept huit un deux cinq, environ zéro virgule soixante-dix-huit.
  4. Question c. Trois contrats sur huit ont eu un sinistre, soit zéro virgule trois sept cinq.
  5. Question d. Cinq huitièmes, c'est diviser par le nombre de contrats et non par l'exposition. Le résultat est faux.
- **Voix EN**
  1. Exam-style exercise. Eight policies, total exposure six point four policy-years. The claims table has five rows, which involve three policies. Answer the four questions. Pause!
  2. Question a. The policy table has one row per policy. The claims table has one row per claim.
  3. Question b. The frequency is five divided by six point four. Fifty divided by sixty-four gives zero point seven eight one two five, about zero point seven eight.
  4. Question c. Three policies out of eight had a claim, which is zero point three seven five.
  5. Question d. Five eighths means dividing by the number of policies, not by the exposure. The result is wrong.
- **Vérifier** : 5/6,4 = 0,78125 ; 3/8 = 0,375 ; 5/8 = 0,625.

---

## Synthèse et clôture

### Page 38 · John explique (`question`, décor `bureau-assurance`)
- **Voix FR** : John conclut. Avant tout calcul, un actuaire écrit noir sur blanc la population, l'unité, la granularité et l'échelle de chaque variable. C'est la première étape de toute étude.
- **Voix EN** : John sums it up. Before any calculation, an actuary writes down the population, the unit, the granularity and the scale of each variable. It is the first step of every study.

### Page 39 · `qcm` · Exercice de synthèse (type examen, style des examens nord-américains)
- **Énoncé FR** : « Un fichier contient une ligne par sinistre déclaré en 2025 : numéro de contrat, ville, montant en francs, température du jour en °C, satisfaction de 1 à 5. Le portefeuille compte 15 contrats-années d'exposition et le fichier a 12 lignes. Quelle affirmation est correcte ?
  (A) La moyenne des numéros de contrat est un résumé utile.
  (B) Un montant de 200 000 F est deux fois un montant de 100 000 F, quelle que soit la devise.
  (C) Une température de 30 °C est trois fois plus chaude que 10 °C.
  (D) La fréquence de sinistres vaut 12/12 = 1.
  (E) La moyenne des satisfactions ne dépend pas du codage choisi. »
- **Énoncé EN** : même énoncé, en anglais (« A file contains one row per claim reported in 2025… »).
- **Correction** : **B**. (A) nominal ; (C) intervalle ; (D) diviser par 15, `\dfrac{12}{15}=0{,}8` ; (E) faux, vu page 24.
- **Voix FR**
  1. Exercice de synthèse, dans le style des examens d'actuariat. Lis les cinq affirmations et choisis la bonne. Pause !
  2. La réponse A est fausse, car un numéro de contrat est nominal.
  3. La réponse C est fausse, car la température Celsius est une échelle d'intervalle.
  4. La réponse D est fausse, car il faut diviser douze sinistres par quinze contrats-années, ce qui donne zéro virgule huit.
  5. La réponse E est fausse, nous l'avons démontré avec les deux agences.
  6. La bonne réponse est B. Un montant a un vrai zéro, et un changement de devise multiplie tout par le même nombre.
- **Voix EN**
  1. Synthesis exercise, in the style of actuarial exams. Read the five statements and pick the correct one. Pause!
  2. Answer A is false, because a policy number is nominal.
  3. Answer C is false, because Celsius temperature is an interval scale.
  4. Answer D is false, because twelve claims must be divided by fifteen policy-years, which gives zero point eight.
  5. Answer E is false, as we proved with the two branches.
  6. The right answer is B. An amount has a true zero, and changing currency multiplies everything by the same number.
- **Vérifier** : 12/15 = 0,8.

### Page 40 · `retenir` · Résumé
- **Trois lignes à l'écran** :
  1. Population ⊃ échantillon ; une ligne = une unité ; une colonne = une variable.
  2. Nominale (mode) → ordinale (médiane) → intervalle (moyenne, écarts) → rapport (rapports).
  3. `\text{fréquence}=\dfrac{\text{sinistres}}{\text{exposition}}` : d'abord la granularité.
- **Voix FR**
  1. Résumé. La population est ce que l'on veut décrire, l'échantillon ce que l'on observe. Une ligne est une unité et une colonne est une variable.
  2. L'échelle dit quels résumés sont permis. Le mode pour une nominale, la médiane pour une ordinale, la moyenne et les écarts pour une intervalle, les rapports pour une échelle de rapport.
  3. Et la fréquence de sinistres se calcule en divisant le nombre de sinistres par l'exposition, après avoir vérifié ce qu'est une ligne.
- **Voix EN**
  1. Summary. The population is what we want to describe, the sample is what we observe. A row is a unit and a column is a variable.
  2. The scale tells us which summaries are allowed. The mode for nominal, the median for ordinal, the mean and differences for interval, ratios for a ratio scale.
  3. And claim frequency is the number of claims divided by the exposure, after checking what one row stands for.

### Page 41 · `retenir` · question au public et clôture
- **Bulle** : « Ta réponse en commentaire ! » / « Your answer in the comments! »
- **Voix FR**
  1. Et toi, voici ta question. Un code postal est-il une variable quantitative ? Réponds en commentaire et explique pourquoi !
  2. Si cet épisode t'a aidé, clique sur j'aime, partage la vidéo et abonne-toi pour suivre le parcours statistique.
- **Voix EN**
  1. Now here is your question. Is a postal code a quantitative variable? Answer in the comments and explain why!
  2. If this episode helped you, like the video, share it and subscribe to follow the statistics path.

---

## Illustrations à demander à JG (DEC-048, gabarit de `docs/technique/style-manga.md`)

1. **Thermomètre** de rue à double graduation, vu de face (page 21–22). Les graduations chiffrées restent dessinées par le moteur ; l'image ne porte aucun chiffre.
2. **Fiche de satisfaction** papier avec cinq visages de très mécontent à très content, sans texte (pages 24, 28).
3. **Pile de dossiers de sinistres** avec un trombone, sans texte (pages 1, 30, 32).

Prompt prêt à coller (une image par objet, au format carré) :

```text
Dans le style exact de la fiche de référence Lina et Cubo (jointe) : [un thermomètre de rue à aiguille, sans aucun chiffre ni graduation | une fiche de satisfaction papier avec cinq visages allant de très mécontent à très content, sans texte | une pile de trois dossiers cartonnés avec un trombone, sans texte].
Fond blanc cassé parfaitement uni #F5F3EE, aucun texte, aucun logo, trait d'encre net, couleurs plates, une ombre douce.
Palette : bleu nuit #0B1526, bleu #3E7CB1, jaune #F2B134, orange #E66000. Format carré 1024 x 1024.
```

## Contrôles faits

- `python verifier_calculs.py` : tous les nombres de l'épisode recalculés, aucune erreur.
- Voix : chaque phrase commence par une majuscule et compte au moins quatre mots ; aucun sigle prononcé (« francs », « degrés Celsius », « kelvins »).
- Rien n'est utilisé avant d'être défini : moyenne, médiane et mode sont rappelés page 18, avant leur premier usage page 24 ; l'exposition est définie page 29 avant son usage.
- Définition formelle d'abord, puis explication simple (règle du 29/11) ; résumé avant la clôture ; question au public et appel à l'action au tutoiement.
