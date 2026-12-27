# Programme détaillé du Parcours statistique

**Statut : proposition du 27/12/2026, à valider par JG.** Ce document détaille, vidéo par vidéo et dans l'ordre de visionnage, ce que chaque leçon du Parcours statistique enseigne. Il complète le plan `docs/parcours/parcours-statistique.md`, qui reste la référence pour les numéros, les titres et les places. Les vidéos produites gardent leur numéro et leur contenu : leur fiche est tirée du catalogue (`programme/catalogue/statistiques-*.txt`) et de leur fiche-résumé, sans rien leur ajouter. Les manques comblés par les vidéos 151 à 179 viennent du contrôle du 27/12/2026 (`docs/parcours/controle-programmes-2026-12-27.md`).

## Comment lire une fiche

- **Compétence visée** : ce que l'étudiant sait faire à la fin, en une phrase (format étudiant, `00_STRATEGY/FORMAT_ETUDIANT.md`).
- **Notions et formules** : définitions, formules et théorèmes nommés. Chaque concept est d'abord défini formellement, puis expliqué simplement dans la vidéo. Un signe × sépare toujours deux expressions multipliées (DEC-120).
- **Démonstrations à écrire** : écrites à la main, ligne par ligne, au rythme de la voix (page `demonstration`, DEC-119 et DEC-124), sans aucune étape supposée connue.
- **Animation vectorielle** : ce qui se construit trait par trait à l'écran (DEC-059, DEC-061). Toute région d'intégration ou de sommation à deux ou trois variables est balayée par bandes ou par tranches, et chaque calcul double est fait dans les deux ordres (DEC-133).
  Pour une vidéo déjà produite, ce champ décrit l'animation interactive à construire pour le site (DEC-133) et pour une refonte éventuelle ; il ne prétend pas décrire ce que la vidéo montre déjà.
- **Prérequis** : numéros du Parcours statistique, sauf mention d'un autre parcours (Probabilités, Mathématiques, Actuariel).
- **Examens et cours visés** : objectifs SRM, PA, ATPA (SOA), MAS-I et MAS-II (CAS) quand ils s'appliquent, sinon cours universitaires connus (Laval STT, Waterloo STAT, Montréal STT) ou « cursus universitaire ».
- **État** : produite ou prévue.

## Ordre de visionnage

« Après N » veut dire « une fois la vidéo N vue ». Quand plusieurs vidéos suivent la même, l'ordre retenu ici est celui des fiches. Les synthèses d'examen (122, 123, 170, 171) sont rangées à la fin du volet baccalauréat, après toutes les notions qu'elles révisent, juste avant le projet 124. Les vidéos 17 à 30 (probabilités), 25, 50, 66 et 67 (outils de calcul) et 68 et 69 (processus) sont enseignées dans d'autres parcours ; leur place est signalée là où elles se regardent.

# Volet baccalauréat

## Niveau 1 · Décrire des données

### 1. Décrire une étude : population, échantillon, variables et échelles de mesure

- **Compétence visée** : décomposer une étude en population, unité, échantillon et variables, et classer chaque variable selon son échelle.
- **Notions et formules** : question statistique (qui suppose de la variabilité) et question factuelle ; une donnée comme mesure faite selon une définition ; population, unité statistique (individu, ménage), échantillon, variable ; variables qualitatives nominales et ordinales, quantitatives discrètes et continues ; échelles nominale, ordinale, d'intervalle et de rapport, et opérations permises ; table de données, clé, granularité.
- **Démonstrations à écrire** : un changement d'unité affine y = a × x + b (a > 0) garde les rapports d'écarts, mais pas les rapports de valeurs (20 °C n'est pas « deux fois » 10 °C).
- **Animation vectorielle** : une phrase de presse se découpe en étiquettes population, unité et variable ; les quatre échelles se rangent sur un escalier qui débloque une opération par marche.
- **Prérequis** : aucun.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100) ; lignes directrices de l'ASA (gestion des données).
- **État** : produite.

### 2. D'où viennent les données : sources, échantillons et biais de sélection

- **Compétence visée** : reconnaître la source d'un chiffre et repérer un biais de sélection que la taille de l'échantillon ne corrige pas.
- **Notions et formules** : recensement, enquête par sondage, données administratives, données de capteurs et de plateformes, avec une force et une limite de chacune ; échantillon représentatif ; tirage au hasard ; biais de sélection ; sondage du Literary Digest (1936) face à Gallup.
- **Démonstrations à écrire** : sur 4 clients, les 6 paires possibles d'un tirage de 2 au sort donnent en moyenne la vraie part (50 %), alors qu'une sélection orientée donne toujours le même mauvais chiffre.
- **Animation vectorielle** : la liste des 6 paires se construit, leurs parts se posent sur un axe et leur moyenne tombe sur la vraie valeur ; un entonnoir de sélection écarte une partie de la population.
- **Prérequis** : 1.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100, STT-4600 en introduction).
- **État** : produite.

### 3. Observer ou expérimenter, mesurer juste et repérer les erreurs de données

- **Compétence visée** : distinguer étude observationnelle et expérience, séparer bruit et biais de mesure, et repérer les erreurs et ruptures d'une série.
- **Notions et formules** : étude observationnelle et expérience, tirage au sort, groupe témoin, déséquilibre fortuit ; données manquantes qui ne le sont pas « au hasard » ; rupture de série (définition ou méthode qui change) ; erreurs de saisie, doublons, unités incohérentes ; erreur aléatoire (bruit) et erreur systématique (biais) ; fiabilité et validité.
- **Démonstrations à écrire** : la moyenne de n mesures vaut v + b + (e₁ + … + eₙ) ÷ n ; la moyenne des bruits tend vers 0, le biais b reste : plus de données réduit le bruit, jamais le biais.
- **Animation vectorielle** : des mesures tombent autour d'une cible décalée ; leur moyenne se resserre vers le point décalé, pas vers le centre.
- **Prérequis** : 1, 2.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100) ; ASA (conception des études, biais).
- **État** : produite.

### 4. Outils de calcul 1 : fractions, règle de trois, puissances de 10 et notation Σ

- **Compétence visée** : calculer sans erreur avec des fractions, des proportions, des ordres de grandeur et lire une somme écrite avec Σ.
- **Notions et formules** : simplifier une fraction ; règle de trois ; conversion fraction, décimal, pourcentage ; notation scientifique a × 10ⁿ ; ordre de grandeur ; variables et indices ; Σᵢ₌₁ⁿ xᵢ = x₁ + x₂ + … + xₙ et son développement.
- **Démonstrations à écrire** : aucune démonstration formelle ; méthodes pas à pas (règle de trois, développement d'une somme Σ terme à terme).
- **Animation vectorielle** : une barre se découpe en parts égales ; une somme Σ se déplie en ses termes, puis se replie.
- **Prérequis** : aucun.
- **Examens et cours visés** : prérequis de tout cursus universitaire.
- **État** : produite.

### 5. Pourcentages, graphiques et premières probabilités : lire un chiffre sans erreur

- **Compétence visée** : calculer une évolution en pourcentage et en points, critiquer un graphique et exprimer une chance sous trois formes.
- **Notions et formules** : évolution en pourcentage (V₁ − V₀) ÷ V₀ et en points de pourcentage ; effectif, proportion, taux pour 1 000 ou 100 000 ; axe tronqué, double échelle, surface trompeuse ; titre, unité, période et source ; anonymisation et pseudonymisation, risque de réidentification ; chance en fraction, fréquence et pourcentage ; rare et impossible.
- **Démonstrations à écrire** : aucune démonstration formelle ; calculs d'évolution pas à pas.
- **Animation vectorielle** : un axe tronqué se rallonge jusqu'à zéro et l'écart apparent fond ; deux barres se transforment en surfaces trompeuses.
- **Prérequis** : 4.
- **Examens et cours visés** : cursus universitaire ; ASA (éthique, communication).
- **État** : produite.

### 6. Tableaux de fréquences, histogrammes et forme d'une distribution

- **Compétence visée** : construire un tableau de fréquences et un histogramme, et décrire la forme d'une distribution.
- **Notions et formules** : effectif nᵢ, fréquence fᵢ = nᵢ ÷ n, fréquences cumulées ; diagramme en barres pour une variable qualitative, histogramme pour une variable quantitative ; dans un histogramme, l'aire est proportionnelle à l'effectif (densité = fréquence ÷ largeur de classe) ; effet du choix des classes ; symétrie, asymétrie à droite ou à gauche, mode, distribution bimodale, queue.
- **Démonstrations à écrire** : aucune démonstration formelle ; construction pas à pas du tableau et de l'histogramme.
- **Animation vectorielle** : les observations tombent une à une dans leurs classes et l'histogramme monte ; les classes s'élargissent puis rétrécissent et la forme change sous les yeux.
- **Prérequis** : 4, 5.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100) ; PA 2 (exploration).
- **État** : produite.

### 7. Moyenne et médiane : calculer et choisir le bon indicateur de centre

- **Compétence visée** : calculer une moyenne simple ou pondérée et une médiane, et choisir l'indicateur adapté à la question.
- **Notions et formules** : x̄ = (1 ÷ n) × Σ xᵢ ; moyenne pondérée Σ wᵢ × xᵢ ÷ Σ wᵢ ; moyenne comme point d'équilibre et comme partage égal ; médiane (n pair et impair) ; sens de l'écart moyenne-médiane selon l'asymétrie ; sensibilité de la moyenne aux valeurs extrêmes.
- **Démonstrations à écrire** : Σ (xᵢ − x̄) = Σ xᵢ − n × x̄ = 0 pour toute série.
- **Animation vectorielle** : une règle posée sur un pivot s'équilibre à la moyenne ; une valeur extrême s'éloigne et tire la moyenne, pas la médiane.
- **Prérequis** : 4, 6.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100).
- **État** : produite.

### 8. Quantiles, quartiles, écart interquartile et boîte à moustaches

- **Compétence visée** : calculer quartiles et déciles, l'étendue et l'écart interquartile, et construire une boîte à moustaches.
- **Notions et formules** : quantile d'ordre p ; quartiles Q₁, Q₂, Q₃ ; déciles et rapport interdécile D9 ÷ D1 ; étendue ; écart interquartile Q₃ − Q₁ ; quartiles d'un tableau en classes ; boîte à moustaches et limites Q₁ − 1,5 × (Q₃ − Q₁) et Q₃ + 1,5 × (Q₃ − Q₁).
- **Démonstrations à écrire** : aucune ; méthode de calcul pas à pas.
- **Animation vectorielle** : les valeurs triées se rangent sur un axe, les quartiles se posent, la boîte et les moustaches se dessinent.
- **Prérequis** : 7.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100).
- **État** : produite.

### 9. Variance, écart-type et score z

- **Compétence visée** : calculer à la main une variance, un écart-type et un score z, et les interpréter dans l'unité des données.
- **Notions et formules** : variance σ² = (1 ÷ n) × Σ (xᵢ − x̄)² et variance corrigée s² avec n − 1 ; écart-type ; pourquoi le carré ; formule de calcul σ² = moyenne des carrés − carré de la moyenne ; variance d'un tableau d'effectifs ; si y = a × x + b, alors σ_y = |a| × σ_x ; score z = (x − x̄) ÷ σ.
- **Démonstrations à écrire** : la formule de calcul à partir de la définition ; l'effet d'un changement d'unité sur la moyenne et l'écart-type.
- **Animation vectorielle** : chaque écart à la moyenne devient un carré dont l'aire se cumule ; deux distributions se ramènent à la même règle graduée en scores z.
- **Prérequis** : 4, 7, 8.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100) ; base de SRM et MAS-I B.
- **État** : produite.

### 10. Valeurs atypiques et comparaison de groupes

- **Compétence visée** : repérer une valeur atypique, décider quoi en faire en le justifiant, et comparer deux groupes en centre et en dispersion.
- **Notions et formules** : règle des 1,5 × écart interquartile ; règle du score z ; effet de masque ; erreur prouvée, valeur vraie de la même population, valeur vraie d'une autre population ; mise à jour de la moyenne après retrait d'une valeur ; boîtes côte à côte.
- **Démonstrations à écrire** : la moyenne mise à jour, x̄ + (y − x) ÷ n quand x est remplacé par y et (n × x̄ − x) ÷ (n − 1) quand x est retiré ; l'effet de masque : z² ≤ n − 1, donc un score z ne peut pas dépasser √(n − 1).
- **Animation vectorielle** : un point s'écarte, la limite des moustaches se trace et le désigne ; deux boîtes s'alignent sur le même axe.
- **Prérequis** : 8, 9.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100).
- **État** : produite.

### 11. Tableaux croisés, pourcentages conditionnels et paradoxe de Simpson

- **Compétence visée** : construire un tableau croisé, choisir les pourcentages qui répondent à la question et expliquer un paradoxe de Simpson.
- **Notions et formules** : tableau croisé et marges ; pourcentages en ligne, en colonne et du total ; absence de lien quand la même proportion vaut sur toutes les lignes ; taux total comme moyenne des taux des groupes pondérée par leurs parts ; variable de confusion ; paradoxe de Simpson.
- **Démonstrations à écrire** : total de la colonne = p × n sous absence de lien ; taux total = Σ (part du groupe × taux du groupe) ; la différence des totaux vaut w × (différence du groupe 1) + (1 − w) × (différence du groupe 2) quand les parts sont égales.
- **Animation vectorielle** : un tableau se remplit case par case, puis se scinde en deux sous-tableaux ; les taux basculent quand les poids changent.
- **Prérequis** : 5, 7.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100, STT-4400 en introduction).
- **État** : produite.

### 12. Outils de calcul 2 : droites, puissances, exponentielle et logarithme

- **Compétence visée** : lire un repère, écrire l'équation d'une droite, calculer avec puissances et racines, et utiliser l'exponentielle et le logarithme.
- **Notions et formules** : coordonnées, échelle graduée ; droite y = a × x + b, pente et ordonnée à l'origine, droite par deux points ; règles des puissances et des racines ; factorielle et suites géométriques ; ln(a × b) = ln a + ln b ; ln(aⁿ) = n × ln a ; résoudre eˣ = c ; temps de doublement ; échelle logarithmique.
- **Démonstrations à écrire** : aucune démonstration formelle ; méthodes pas à pas (droite par deux points, résoudre une équation exponentielle par le logarithme).
- **Animation vectorielle** : une droite pivote quand la pente change et glisse quand l'ordonnée change ; une courbe exponentielle devient une droite sur une échelle logarithmique.
- **Prérequis** : 4.
- **Examens et cours visés** : prérequis de tout cursus ; Mathématiques 1 à 4 pour approfondir.
- **État** : produite.

### 13. Nuage de points et coefficient de corrélation

- **Compétence visée** : construire et décrire un nuage de points, calculer une covariance et un coefficient de corrélation linéaire.
- **Notions et formules** : point moyen G(x̄ ; ȳ) ; forme, sens, intensité, points atypiques ; covariance cov(x, y) = (1 ÷ n) × Σ (xᵢ − x̄) × (yᵢ − ȳ) et sa formule rapide ; r = cov(x, y) ÷ (σ_x × σ_y) ; −1 ≤ r ≤ 1 ; r ne mesure que le lien linéaire ; r ne change pas quand on change d'unité.
- **Démonstrations à écrire** : d'où vient la formule rapide de la covariance ; pourquoi −1 ≤ r ≤ 1.
- **Animation vectorielle** : le nuage se découpe en quatre quadrants autour de G, les rectangles des produits d'écarts se colorent selon leur signe et s'additionnent.
- **Prérequis** : 9, 12.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100) ; base de SRM 2.
- **État** : produite.

### 14. Corrélation ou causalité, et droite des moindres carrés

- **Compétence visée** : distinguer corrélation et causalité, et calculer la droite des moindres carrés pour une prévision prudente.
- **Notions et formules** : confusion, causalité inverse, coïncidence ; critère des moindres carrés ; pente a = cov(x, y) ÷ σ_x² = r × σ_y ÷ σ_x ; ordonnée b = ȳ − a × x̄ ; la droite passe par G ; prévision dans le domaine observé ; trois questions encore ouvertes (hasard, causalité, extrapolation).
- **Démonstrations à écrire** : le meilleur b à pente fixée ; la meilleure pente ; la pente écrite avec r ; le tout sans dérivée, par décomposition des carrés.
- **Animation vectorielle** : les résidus deviennent des carrés visibles, la droite tourne et leur aire totale diminue jusqu'au minimum.
- **Prérequis** : 13.
- **Examens et cours visés** : cursus universitaire (Laval STT-2100 en introduction) ; SRM 2.
- **État** : produite.

### 15. Évolutions dans le temps : indices et moyennes mobiles

- **Compétence visée** : enchaîner des évolutions, calculer un indice base 100 et lisser une série par une moyenne mobile.
- **Notions et formules** : taux d'évolution et coefficient multiplicateur ; enchaîner des évolutions ; taux moyen m = (produit des coefficients)^(1 ÷ n) − 1 ; indice base 100 ; indice de Laspeyres comme moyenne des indices pondérée par la dépense de base ; série chronologique ; moyenne mobile d'ordre impair et d'ordre 4 (trimestres) ; modèle additif et valeur corrigée des variations saisonnières.
- **Démonstrations à écrire** : l'indice de Laspeyres comme moyenne pondérée des indices de chaque bien.
- **Animation vectorielle** : une série brute se lisse au passage d'une fenêtre glissante ; les indices se rebasent à 100.
- **Prérequis** : 5, 12.
- **Examens et cours visés** : cursus universitaire (Laval STT-4630 en introduction) ; base de SRM 3.
- **État** : produite.

### 16. Explorer un jeu de données de A à Z

- **Compétence visée** : mener l'exploration complète d'un jeu de données et rédiger une conclusion honnête en trois phrases.
- **Notions et formules** : démarche en cinq étapes (question, provenance, nettoyage, description, communication) ; décrire une variable qualitative par des pourcentages et une variable quantitative par centre, dispersion et forme ; relier deux variables ; confusion entre deux variables explicatives.
- **Démonstrations à écrire** : ȳ(B) − ȳ(A) = a × (x̄(B) − x̄(A)) + (ē(B) − ē(A)) : une différence de groupes peut venir d'une autre variable.
- **Animation vectorielle** : la démarche se construit comme un chemin à cinq étapes qui s'allument ; les graphiques des vidéos 6 à 14 se retrouvent sur un même jeu de données.
- **Prérequis** : 1 à 15.
- **Examens et cours visés** : cursus universitaire (Laval STT-1100) ; PA 2.
- **État** : produite.

## Outils du statisticien : programmer

### 144. Penser comme un programmeur : algorithmes, conditions, boucles, récursion et notation O

- **Compétence visée** : écrire un algorithme en pseudocode avec conditions, boucles ou récursion, et estimer son coût.
- **Notions et formules** : jalons des langages, compilé ou interprété, typage ; système de fichiers, chemins absolus et relatifs ; algorithme en langage naturel puis en pseudocode ; instructions conditionnelles ; itération et récursion (n! = n × (n − 1)!, suite de Fibonacci) ; coût d'un algorithme, notation O(n), O(n²), O(2ⁿ).
- **Démonstrations à écrire** : la récursion de la factorielle se termine (cas de base) ; le nombre d'appels de la Fibonacci naïve croît exponentiellement.
- **Animation vectorielle** : un organigramme se dessine bloc par bloc ; l'arbre des appels récursifs se déploie ; les courbes n, n² et 2ⁿ s'écartent.
- **Prérequis** : 16 ; Mathématiques 19.
- **Examens et cours visés** : Laval IFT-4902 et IFT-1004 ; ASA (calcul).
- **État** : prévue.

### 93. Programmer en R pour la statistique : données, graphiques et fonctions

- **Compétence visée** : charger un jeu de données dans R, le résumer, le représenter et écrire une fonction simple.
- **Notions et formules** : console et script ; objets et affectation ; vecteurs et tableaux de données ; fonctions summary, mean, sd, quantile, table ; graphiques de base (histogramme, boîte, nuage) ; écrire et appeler une fonction ; graine aléatoire et reproductibilité.
- **Démonstrations à écrire** : aucune ; programme commenté ligne par ligne.
- **Animation vectorielle** : un tableau de données se construit colonne par colonne ; chaque ligne de code allume la partie du graphique qu'elle produit.
- **Prérequis** : 16, 144.
- **Examens et cours visés** : Laval IFT-4902 et STT-4230 ; Waterloo STAT 341 ; PA et ATPA (lecture de code R) ; SRM (lecture de sorties R).
- **État** : prévue.

### 145. Structures de données de R et fonctions d'application

- **Compétence visée** : choisir la bonne structure de R, l'indicer correctement et résumer une structure par une fonction d'application.
- **Notions et formules** : histoire et principes de R ; vecteur, matrice, tableau, liste, tableau de données, facteur, date ; arithmétique vectorielle et recyclage ; indiçage par position, par nom, par condition ; définir une fonction ; apply, lapply, sapply, mapply, Reduce.
- **Démonstrations à écrire** : règle du recyclage sur un exemple (longueurs 6 et 2) ; Reduce comme somme pliée pas à pas.
- **Animation vectorielle** : les structures s'emboîtent comme des boîtes ; apply parcourt une matrice ligne par ligne puis colonne par colonne.
- **Prérequis** : 93, 144.
- **Examens et cours visés** : Laval IFT-4902 ; Waterloo STAT 341.
- **État** : prévue.

### 146. Bonnes pratiques, tests unitaires et débogage en R

- **Compétence visée** : écrire un code lisible et versionné, le tester et trouver une erreur avec les outils de débogage.
- **Notions et formules** : style, nommage, commentaires, documentation ; travail collaboratif et gestion de versions ; tests unitaires et lecture des résultats ; erreur de syntaxe et erreur de logique ; traceback, browser, debug ; ajout du contrôle : documents dynamiques (R Markdown, Quarto) et chaîne données brutes → script → rapport.
- **Démonstrations à écrire** : aucune ; séance de débogage commentée.
- **Animation vectorielle** : l'historique des versions se dessine comme un arbre de branches ; la pile d'appels se déroule jusqu'à la ligne fautive.
- **Prérequis** : 145.
- **Examens et cours visés** : Laval IFT-4902 ; ASA (pratique statistique) ; ATPA (reproductibilité).
- **État** : prévue.

### 147. Trier et chercher : les algorithmes classiques et leur mise en œuvre en R

- **Compétence visée** : programmer un tri et une recherche en R, et comparer leurs coûts.
- **Notions et formules** : tri par sélection, par insertion, à bulles, par fusion, rapide ; recherche séquentielle O(n) et dichotomique O(log n) ; tri par fusion en O(n × log n) ; boucles en R ; vérification par des tests.
- **Démonstrations à écrire** : la recherche dichotomique fait au plus ⌈log₂(n + 1)⌉ comparaisons ; le tri par sélection fait n × (n − 1) ÷ 2 comparaisons.
- **Animation vectorielle** : des barres de hauteurs différentes s'échangent selon chaque tri ; l'intervalle de recherche se coupe en deux à chaque pas.
- **Prérequis** : 144, 146.
- **Examens et cours visés** : Laval IFT-4902 et IFT-2008.
- **État** : prévue.

### 148. Importer, exporter et utiliser des paquetages

- **Compétence visée** : lire et écrire des données dans les formats courants et installer, charger et documenter un paquetage.
- **Notions et formules** : fichiers texte, CSV, Excel, données en ligne ; séparateurs, encodage, valeurs manquantes à l'import ; export lisible par d'autres outils ; bibliothèque et paquetage ; CRAN, install.packages, library, aide.
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : un fichier CSV se transforme en tableau de données, colonne par colonne, avec les types reconnus.
- **Prérequis** : 145.
- **Examens et cours visés** : Laval IFT-4902 ; PA 2 et ATPA (préparation des données).
- **État** : prévue.

### 149. Traiter du texte : expressions régulières, grep, sed et awk

- **Compétence visée** : décrire un motif de texte par une expression régulière et nettoyer une colonne de données.
- **Notions et formules** : classes, quantificateurs, ancres, groupes ; grep, sed et awk en ligne de commande ; grepl, sub, gsub, regmatches dans R ; nettoyage d'une colonne (dates, codes, montants).
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : le motif glisse sur la chaîne et surligne chaque correspondance.
- **Prérequis** : 148.
- **Examens et cours visés** : Laval IFT-4902 ; PA 2 (données non structurées).
- **État** : prévue.

### 150. Comment R évalue le code : environnements, portée lexicale et évaluation paresseuse

- **Compétence visée** : prévoir quelle valeur R associe à un symbole dans une fonction, et s'en servir pour écrire des fonctions plus simples.
- **Notions et formules** : environnement d'une fonction et environnement d'évaluation ; recherche d'un symbole de parent en parent ; portée lexicale ; fonctions qui créent des fonctions (fermetures) ; évaluation paresseuse des arguments.
- **Démonstrations à écrire** : trace pas à pas de la recherche d'un symbole dans une fermeture.
- **Animation vectorielle** : les environnements se dessinent comme des cadres emboîtés, une flèche remonte de cadre en cadre.
- **Prérequis** : 145, 149.
- **Examens et cours visés** : Laval IFT-4902 ; Waterloo STAT 341.
- **État** : prévue.

### 94. Python pour la statistique : pandas, graphiques et carnets

- **Compétence visée** : refaire en Python, dans un carnet, l'analyse descriptive faite en R.
- **Notions et formules** : carnets ; types de base ; tableaux NumPy ; DataFrame pandas, sélection, groupby ; graphiques avec matplotlib ou seaborn ; équivalences R et Python.
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : deux colonnes de code R et Python s'alignent ligne à ligne et produisent le même graphique.
- **Prérequis** : 93, 145.
- **Examens et cours visés** : ATPA (R ou Python) ; Laval STT-1100.
- **État** : prévue.

### 151. Visualiser des données : perception, grammaire des graphiques, cartes et grande dimension

- **Compétence visée** : choisir et construire le graphique qui répond à une question, selon les principes de perception et la grammaire des graphiques.
- **Notions et formules** : hiérarchie de perception (position sur une échelle commune, longueur, angle, aire, couleur) ; grammaire des graphiques : données, correspondances esthétiques, géométries, échelles, facettes, thèmes (ggplot2) ; graphiques univariés et bivariés ; petits multiples ; cartes choroplèthes, normalisation par la population ; matrice de nuages, coordonnées parallèles, carte de chaleur ; couleurs accessibles.
- **Démonstrations à écrire** : aucune ; comparaison chiffrée d'une même donnée lue en camembert puis en barres.
- **Animation vectorielle** : un graphique se compose couche par couche (données, axes, points, couleur, facettes) ; une carte brute se transforme en carte de taux.
- **Prérequis** : 5, 16, 93, 148.
- **Examens et cours visés** : PA 2 (20 à 30 %, lecture Healy) ; Waterloo STAT 442 ; ASA (communication).
- **État** : prévue.

### 95. Bases de données et SQL pour le statisticien

- **Compétence visée** : interroger une base relationnelle en SQL pour extraire et résumer les données d'une étude.
- **Notions et formules** : table, clé primaire, clé étrangère ; SELECT, WHERE, GROUP BY, HAVING, ORDER BY ; jointures ; agrégats ; lien entre requête SQL et tableau de données de R ou Python.
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : deux tables se rapprochent par leur clé et les lignes appariées s'allument.
- **Prérequis** : 94.
- **Examens et cours visés** : Laval IFT-2004 ; ASA (gestion des données).
- **État** : prévue.

### 152. Préparer les données : format tidy, jointures, pivots, granularité et ingénierie des variables

- **Compétence visée** : transformer des données brutes en table d'analyse propre, au bon niveau de granularité, avec des variables utiles.
- **Notions et formules** : données « tidy » (une ligne par observation, une colonne par variable, une table par unité) ; pivots long et large ; jointures interne, gauche, complète, anti-jointure, et doublons qu'elles créent ; granularité et période d'observation (rappel de la vidéo 1) ; données structurées et non structurées ; création de variables : regroupement de modalités, ratios, indicatrices, variables temporelles ; fuite d'information.
- **Démonstrations à écrire** : comptage des lignes d'une jointure quand la clé n'est pas unique (n₁ × n₂ lignes par valeur de clé).
- **Animation vectorielle** : une table large pivote en table longue cellule par cellule ; une jointure duplique des lignes sous les yeux.
- **Prérequis** : 1, 95, 148.
- **Examens et cours visés** : PA 2a, 2c et 3a ; ATPA ; ASA (gestion des données).
- **État** : prévue.

## Entre les vidéos 152 et 31 : probabilités et analyse dans les autres parcours

Les vidéos 17 à 30 du plan sont enseignées au Parcours probabilités, et l'ancienne vidéo 25 au Parcours mathématiques. Elles se regardent ici, avant la vidéo 31.

| Ancien n° | Titre | Où la regarder |
|---:|---|---|
| 17 | Définir une probabilité et simuler le hasard | Probabilités 1 |
| 18 | Dénombrer : principe multiplicatif et combinaisons | Probabilités 2 |
| 19 | Union, intersection, complément et paradoxe des anniversaires | Probabilités 3 |
| 20 | Probabilité conditionnelle et indépendance | Probabilités 4 |
| 21 | Arbres, probabilités totales et formule de Bayes | Probabilités 5 |
| 22 | Variable aléatoire, loi de probabilité et espérance | Probabilités 6 |
| 23 | Variance d'une variable aléatoire et loi binomiale | Probabilités 7 |
| 24 | Lois géométrique et de Poisson | Probabilités 8 |
| 25 | Outils de calcul 3 : dérivées et intégrales | Mathématiques 5, 6, 7 et 10 |
| 26 | Variables continues, densité et loi exponentielle | Probabilités 9 |
| 27 | Loi normale, loi uniforme, log-normale et Pareto | Probabilités 10 |
| 28 | Couples de variables, covariance et somme de variables aléatoires | Probabilités 11 |
| 29 | Loi des grands nombres et théorème central limite | Probabilités 12 |
| 30 | Espérance conditionnelle et loi de l'espérance totale | Probabilités 13 |

Pour la suite du parcours statistique, les vidéos Probabilités 14 à 17 (répartition, fonctions génératrices, lois jointes continues, statistiques d'ordre) et 21 à 24 sont aussi utiles ; chaque fiche les cite dans ses prérequis.

## Niveau 3 · Inférence et modèles

### 31. Outils de calcul 4 : développements de Taylor, intégrales et changements de variables

- **Compétence visée** : approcher une fonction par son polynôme de Taylor, calculer une intégrale par parties ou par changement de variable, et calculer une intégrale double avec un jacobien.
- **Notions et formules** : polynôme de Taylor d'ordre n, T₂(x) = f(a) + f′(a) × (x − a) + f″(a) ÷ 2 × (x − a)² ; reste de Lagrange ; eˣ et ln(1 + x) près de 0 ; primitive et ∫ₐᵇ f(x) dx = F(b) − F(a) ; intégration par parties ; changement de variable ; intégrale double sur un rectangle ; jacobien et loi d'une transformation.
- **Démonstrations à écrire** : origine des factorielles dans Taylor ; théorème fondamental de l'analyse par la bande d'aire A(x + h) − A(x) ≈ f(x) × h ; formules par parties et de changement de variable tirées de la dérivée d'un produit et d'une composée.
- **Animation vectorielle** : la parabole de Taylor épouse la courbe de plus en plus près ; l'aire sous la courbe se remplit bande par bande ; un carré du plan (u, v) se déforme en parallélogramme d'aire |J|.
- **Prérequis** : 12 ; Mathématiques 5, 6, 7 et 10.
- **Examens et cours visés** : prérequis de SRM, MAS-I et de la VEE statistique mathématique ; Laval STT-2000.
- **État** : produite.

### 32. Paramètre, statistique et distribution d'échantillonnage

- **Compétence visée** : distinguer paramètre et statistique, et construire la distribution d'échantillonnage d'une statistique.
- **Notions et formules** : paramètre μ, p (fixe, inconnu) et statistique x̄, p̂ (calculée, variable) ; erreur d'échantillonnage ; distribution d'échantillonnage par énumération et par simulation ; distribution des données et distribution d'une statistique ; E(X̄) = μ ; effet de n sur la dispersion de X̄.
- **Démonstrations à écrire** : E(X̄) = (E(X₁) + … + E(Xₙ)) ÷ n = n × μ ÷ n = μ, avec ou sans remise.
- **Animation vectorielle** : tous les échantillons possibles se tirent, leurs moyennes tombent une à une et dessinent la distribution d'échantillonnage, qui se resserre quand n grandit.
- **Prérequis** : 16 ; Probabilités 6, 11, 12.
- **Examens et cours visés** : Laval STT-1300 ; base de MAS-I B.
- **État** : produite.

### 33. Erreur standard et marge d'erreur d'un sondage

- **Compétence visée** : calculer l'erreur standard d'une moyenne ou d'une proportion et la marge d'erreur à 95 % d'un sondage, et en dire les limites.
- **Notions et formules** : ES(X̄) = σ ÷ √n ; ES(p̂) = √(p × (1 − p) ÷ n) ; loi en 1 ÷ √n ; correction de population finie ; marge E = 1,96 × ES ; taille d'échantillon n = (1,96 ÷ E)² × p × (1 − p), au plus (1,96 ÷ E)² ÷ 4 ; avance entre deux candidats d'un même sondage ; ce que la marge ne couvre pas (non-réponse, couverture, formulation, quotas).
- **Démonstrations à écrire** : Var(X₁ + … + Xₙ) = n × σ² par l'indépendance (covariances nulles), donc Var(X̄) = σ² ÷ n.
- **Animation vectorielle** : l'intervalle p̂ ± E se pose sur un axe et rétrécit comme 1 ÷ √n quand n quadruple.
- **Prérequis** : 32 ; Probabilités 11, 12.
- **Examens et cours visés** : Laval STT-1300 et STT-4600.
- **État** : produite.

### 34. Lois du khi-deux, de Student et de Fisher

- **Compétence visée** : construire les lois du khi-deux, de Student et de Fisher à partir de lois normales et choisir la bonne pour une situation.
- **Notions et formules** : χ²(k) = Z₁² + … + Zₖ², espérance k, variance 2 × k ; t(k) = Z ÷ √(U ÷ k) ; F(k₁ ; k₂) = (U ÷ k₁) ÷ (V ÷ k₂) ; (n − 1) × S² ÷ σ² suit χ²(n − 1) ; (X̄ − μ) ÷ (S ÷ √n) suit t(n − 1) ; S₁² ÷ S₂² suit F(n₁ − 1 ; n₂ − 1) sous égalité des variances ; degrés de liberté ; théorème de Cochran (admis).
- **Démonstrations à écrire** : E(Z²) = 1 et V(Z²) = 2 par intégration par parties ; Σ (Xᵢ − μ)² = (n − 1) × S² + n × (X̄ − μ)² ; construction de la statistique de Student.
- **Animation vectorielle** : des carrés de normales s'empilent et la densité du khi-deux se forme ; la densité de Student s'aplatit puis rejoint la normale quand k grandit.
- **Prérequis** : 9, 31, 33 ; Probabilités 10, 15.
- **Examens et cours visés** : MAS-I B ; VEE statistique mathématique ; Laval STT-2000 ; Waterloo STAT 330.
- **État** : produite.

### 35. Plans de sondage : stratifier, grapper et pondérer

- **Compétence visée** : décrire et comparer sondage aléatoire simple, stratifié, en grappes et à deux degrés, et pondérer par l'inverse de la probabilité d'inclusion.
- **Notions et formules** : plan de sondage ; probabilité d'inclusion π(i) ; sondage stratifié, allocation proportionnelle et allocation optimale de Neyman ; grappes et corrélation intra-grappe ρ ; effet de plan deff = 1 + (b − 1) × ρ ; sondage à deux degrés ; quotas ; poids 1 ÷ π(i) ; estimateur de Horvitz-Thompson T̂ = Σ x(i) ÷ π(i).
- **Démonstrations à écrire** : variance de la moyenne de grappes à partir de b × σ² + b × (b − 1) × ρ × σ² ; E(T̂) = Σ π(i) × x(i) ÷ π(i) = T avec l'indicatrice d'inclusion.
- **Animation vectorielle** : une carte se découpe en strates puis en grappes ; chaque personne tirée grossit selon son poids jusqu'à représenter sa part de population.
- **Prérequis** : 33.
- **Examens et cours visés** : Laval STT-4600 ; Waterloo STAT 332 et 454.
- **État** : produite.

### 36. Non-réponse, calage sur marges et variance sous plan complexe

- **Compétence visée** : corriger la non-réponse par des poids, caler un échantillon sur des marges connues et chiffrer la vraie précision d'un plan complexe.
- **Notions et formules** : non-réponse totale et partielle, taux de réponse ; biais = t × (μ_R − μ_M) ; poids par post-stratification w_h = N_h ÷ r_h ; calage sur marges et méthode itérative (raking) ; effet de plan, taille efficace n_eff = n ÷ deff ; effet de plan des poids inégaux (formule de Kish) ; poids de réplication (jackknife à k grappes, bootstrap) ; erreur standard « classique » trop optimiste.
- **Démonstrations à écrire** : biais de non-réponse à partir de μ = (1 − t) × μ_R + t × μ_M ; pourquoi le poids N_h ÷ r_h rend à chaque groupe son vrai effectif.
- **Animation vectorielle** : un tableau de poids se recale ligne puis colonne, passage après passage, jusqu'à retrouver toutes les marges.
- **Prérequis** : 35.
- **Examens et cours visés** : Laval STT-4600 ; Waterloo STAT 454.
- **État** : produite.

### 112. Estimateurs par le ratio et par la régression, sondage à deux degrés

- **Compétence visée** : améliorer une estimation de sondage avec une variable auxiliaire connue, et estimer sous un plan à deux degrés.
- **Notions et formules** : estimateur par le ratio R̂ = ȳ ÷ x̄ et Ŷ_R = R̂ × X ; biais et variance approchée du ratio ; estimateur par la régression ȳ_reg = ȳ + b × (X̄ − x̄) ; gain par rapport à l'aléatoire simple selon la corrélation ; sondage à deux degrés, variance à deux composantes (entre unités primaires, dans les unités primaires).
- **Démonstrations à écrire** : variance approchée du ratio par linéarisation (Taylor d'ordre 1, vidéo 31) ; condition de gain du ratio sur la moyenne simple.
- **Animation vectorielle** : le nuage (x, y) des unités tirées, la droite par l'origine du ratio, puis la droite de régression qui corrige l'écart x̄ − X̄.
- **Prérequis** : 31, 35, 36.
- **Examens et cours visés** : Laval STT-4600 ; Waterloo STAT 332 et 454.
- **État** : prévue.

### 153. Sondage à probabilités inégales : tirage proportionnel à la taille, Horvitz-Thompson, Hájek et estimateur par régression généralisée

- **Compétence visée** : tirer avec des probabilités proportionnelles à la taille, estimer un total et sa variance, et caler par l'estimateur par régression généralisée.
- **Notions et formules** : tirage proportionnel à la taille avec remise (estimateur de Hansen-Hurwitz) et sans remise ; probabilités d'inclusion d'ordre 2 π(i, j) ; variance de Horvitz-Thompson et forme de Sen-Yates-Grundy ; estimateur de Hájek Σ (yᵢ ÷ πᵢ) ÷ Σ (1 ÷ πᵢ) ; sondage systématique ; domaines et petits domaines (idée) ; GREG : Ŷ_HT + B̂ᵀ × (X − X̂_HT), lien avec le calage de la vidéo 36 ; logiciels d'enquête.
- **Démonstrations à écrire** : variance de Horvitz-Thompson à partir des indicatrices d'inclusion (le sans-biais est rappelé de la vidéo 35) ; passage à la forme de Sen-Yates-Grundy.
- **Animation vectorielle** : les unités deviennent des segments de longueur proportionnelle à leur taille, mis bout à bout ; un pas systématique tombe sur la règle et désigne les unités tirées.
- **Prérequis** : 35, 36, 112.
- **Examens et cours visés** : Waterloo STAT 454 ; Laval STT-4600.
- **État** : prévue.

### 37. Qualité d'un estimateur : biais, variance, erreur quadratique et consistance

- **Compétence visée** : calculer le biais, la variance et l'erreur quadratique moyenne d'un estimateur, et dire s'il est consistant.
- **Notions et formules** : estimateur θ̂ ; biais E(θ̂) − θ ; variance ; EQM = Var(θ̂) + biais² ; estimateur sans biais ; consistance (θ̂ₙ tend vers θ en probabilité) ; efficacité relative ; moyenne et médiane pour le centre d'une loi normale ; biais de la variance divisée par n.
- **Démonstrations à écrire** : EQM = Var + biais² en développant E((θ̂ − θ)²) autour de E(θ̂) ; E(S²) = σ² avec le diviseur n − 1.
- **Animation vectorielle** : une cible reçoit des tirs groupés ou dispersés, centrés ou décalés ; l'EQM se décompose en deux carrés.
- **Prérequis** : 32, 34 ; Probabilités 12, 29.
- **Examens et cours visés** : MAS-I B (propriétés des estimateurs) ; VEE statistique mathématique ; Laval STT-2000 ; Waterloo STAT 330.
- **État** : prévue.

### 38. Méthode des moments et fonction de vraisemblance

- **Compétence visée** : estimer un paramètre par la méthode des moments, et écrire la vraisemblance et la log-vraisemblance d'un échantillon.
- **Notions et formules** : moments théoriques et empiriques ; égaler E(X) à x̄ (et E(X²) à la moyenne des carrés si deux paramètres) ; lois de Poisson, exponentielle, gamma ; vraisemblance L(θ) = Π f(xᵢ ; θ) ; log-vraisemblance ℓ(θ) = Σ ln f(xᵢ ; θ) ; probabilité des données et vraisemblance du paramètre.
- **Démonstrations à écrire** : estimateurs des moments de la gamma à deux paramètres ; passage du produit à la somme par le logarithme.
- **Animation vectorielle** : la courbe de vraisemblance se trace point par point quand θ glisse ; son maximum s'allume.
- **Prérequis** : 37 ; Probabilités 22.
- **Examens et cours visés** : MAS-I B ; VEE statistique mathématique ; Laval STT-2000.
- **État** : prévue.

### 39. Estimateur du maximum de vraisemblance

- **Compétence visée** : obtenir un estimateur du maximum de vraisemblance en dérivant la log-vraisemblance, y compris avec des données censurées ou tronquées simples.
- **Notions et formules** : équation de vraisemblance ℓ′(θ) = 0 et condition du second ordre ; p̂ = k ÷ n ; μ̂ = x̄ et σ̂² = (1 ÷ n) × Σ (xᵢ − x̄)² pour la normale ; λ̂ de l'exponentielle et de la Poisson ; maximum au bord (loi uniforme sur [0 ; θ]) ; invariance par reparamétrage ; contribution d'une observation censurée S(c ; θ).
- **Démonstrations à écrire** : les quatre estimateurs, dérivée par dérivée ; θ̂ = max(xᵢ) pour l'uniforme, sans dérivée.
- **Animation vectorielle** : la log-vraisemblance et sa tangente horizontale au maximum ; pour l'uniforme, la vraisemblance tombe à zéro à gauche du maximum observé.
- **Prérequis** : 38 ; Mathématiques 5.
- **Examens et cours visés** : MAS-I B (maximum de vraisemblance avec censure et troncature) ; VEE ; Waterloo STAT 330.
- **État** : prévue.

### 40. Intervalle de confiance : définition et intervalle d'une moyenne

- **Compétence visée** : interpréter correctement un intervalle de confiance et construire l'intervalle de Student d'une moyenne.
- **Notions et formules** : intervalle de confiance comme procédure de niveau 1 − α ; quantité pivot ; x̄ ± t(n − 1 ; 1 − α ÷ 2) × s ÷ √n ; intervalle avec σ connu ; effet du niveau et de n sur la largeur ; contresens fréquents.
- **Démonstrations à écrire** : de P(−t ≤ T ≤ t) = 1 − α à l'intervalle, en isolant μ ligne par ligne.
- **Animation vectorielle** : 100 intervalles simulés se posent les uns sous les autres, environ 5 manquent la vraie valeur et rougissent.
- **Prérequis** : 34, 37.
- **Examens et cours visés** : MAS-I B ; Laval STT-1300.
- **État** : prévue.

### 41. Intervalle de confiance d'une proportion et taille d'échantillon

- **Compétence visée** : construire un intervalle de Wald puis de Wilson pour une proportion, et calculer la taille d'échantillon d'une précision voulue.
- **Notions et formules** : p̂ ± z × √(p̂ × (1 − p̂) ÷ n) ; défauts de Wald près de 0 ou 1 ; intervalle de Wilson ; intervalle d'une différence de proportions ; n = z² × p × (1 − p) ÷ E² ; compromis coût, précision, sous-groupes.
- **Démonstrations à écrire** : l'intervalle de Wilson comme solution d'une inéquation du second degré en p.
- **Animation vectorielle** : la couverture réelle de Wald oscille sous 95 % quand p varie, celle de Wilson reste proche.
- **Prérequis** : 33, 40.
- **Examens et cours visés** : MAS-I B ; Laval STT-1300.
- **État** : prévue.

### 42. Test d'hypothèse et p-value

- **Compétence visée** : formuler H₀ et H₁, calculer une p-value et conclure sans contresens.
- **Notions et formules** : hypothèse nulle et alternative, unilatérale ou bilatérale ; statistique de test ; région de rejet et valeur critique ; p-value comme probabilité, sous H₀, d'un résultat au moins aussi extrême ; seuil α ; « ne pas rejeter » n'est pas « accepter » ; quatre contresens ; p-value par simulation.
- **Démonstrations à écrire** : sous H₀ et pour une statistique continue, la p-value suit une loi uniforme sur [0 ; 1], donc P(p ≤ α) = α.
- **Animation vectorielle** : la densité sous H₀, la valeur observée qui s'y pose et l'aire de la queue qui se colorie.
- **Prérequis** : 40.
- **Examens et cours visés** : MAS-I B ; Laval STT-1300.
- **État** : prévue.

### 43. Erreurs de type I et II, puissance et taille d'effet

- **Compétence visée** : calculer α, β et la puissance d'un test, et juger l'importance pratique d'un effet.
- **Notions et formules** : erreur de type I (α) et de type II (β) ; puissance 1 − β ; effet de n et de la taille d'effet ; effet minimal détectable ; taille de l'échantillon pour une puissance voulue ; différence absolue, d de Cohen = (μ₁ − μ₂) ÷ σ ; « non significatif » n'est pas « aucun effet ».
- **Démonstrations à écrire** : puissance d'un test z unilatéral, 1 − Φ(z₁₋α − (μ₁ − μ₀) × √n ÷ σ).
- **Animation vectorielle** : deux densités (sous H₀ et sous H₁) et une valeur critique qui glisse : α et β s'échangent leurs aires.
- **Prérequis** : 42.
- **Examens et cours visés** : MAS-I B (erreurs de type I et II) ; Laval STT-1300.
- **État** : prévue.

### 44. Test t pour comparer des moyennes, données appariées

- **Compétence visée** : mener un test t à un ou deux échantillons, y compris sur données appariées, et vérifier ses conditions.
- **Notions et formules** : t = (x̄ − μ₀) ÷ (s ÷ √n) ; deux échantillons à variances égales (variance commune s_p²) ; test de Welch et ses degrés de liberté ; données appariées et test sur les différences ; gain de précision de l'appariement ; conditions (indépendance, normalité ou n grand).
- **Démonstrations à écrire** : Var(D̄) = (σ₁² + σ₂² − 2 × Cov) ÷ n, qui montre pourquoi l'appariement gagne.
- **Animation vectorielle** : des paires reliées par des segments, puis les seules différences qui se rassemblent autour de leur moyenne.
- **Prérequis** : 34, 42.
- **Examens et cours visés** : MAS-I B (tests de moyennes) ; Laval STT-1300.
- **État** : prévue.

### 154. Inférence sur les variances : intervalle du khi-deux, test F de deux variances, tests de Levene et de Bartlett

- **Compétence visée** : construire un intervalle de confiance pour une variance et tester l'égalité de deux ou plusieurs variances.
- **Notions et formules** : intervalle de σ² : [(n − 1) × s² ÷ χ²(1 − α ÷ 2) ; (n − 1) × s² ÷ χ²(α ÷ 2)] ; test d'une variance par valeurs critiques ; test F = s₁² ÷ s₂² ; sensibilité de ces tests à la non-normalité ; test de Bartlett ; tests de Levene et de Brown-Forsythe pour k groupes ; choix entre test t à variances égales et Welch.
- **Démonstrations à écrire** : l'intervalle de σ² à partir du pivot (n − 1) × S² ÷ σ² (vidéo 34) ; F(k₂ ; k₁) = 1 ÷ F(k₁ ; k₂) pour lire la valeur critique basse.
- **Animation vectorielle** : la densité asymétrique du khi-deux avec ses deux queues coloriées, puis l'intervalle de σ² qui se déduit et n'est pas symétrique autour de s².
- **Prérequis** : 34, 40, 44.
- **Examens et cours visés** : MAS-I B4 (tester moyennes et variances par valeurs critiques) ; Laval STT-1300 et STT-2300.
- **État** : prévue.

### 120. Maîtrise statistique des procédés : cartes de contrôle et capabilité

- **Compétence visée** : construire et lire une carte de contrôle et calculer les indices de capabilité d'un procédé.
- **Notions et formules** : variation commune et variation spéciale ; cartes X̄ et R, carte p, carte c ; limites à 3 sigmas ; règles de détection (règles de Western Electric) ; période d'apprentissage ; capabilité Cp = (LSS − LSI) ÷ (6 × σ) et Cpk ; carte CUSUM et EWMA (idée) ; systèmes de mesure.
- **Démonstrations à écrire** : probabilité de fausse alarme d'un point hors des limites à 3 sigmas (environ 0,0027) et durée moyenne entre fausses alarmes (environ 370 points).
- **Animation vectorielle** : les points du procédé arrivent un à un sur la carte, les limites se tracent, un glissement de moyenne fait sortir un point.
- **Prérequis** : 33, 44.
- **Examens et cours visés** : Waterloo STAT 435 ; cursus universitaire.
- **État** : prévue.

### 45. Test du khi-deux et tests d'adéquation

- **Compétence visée** : tester l'égalité de proportions et l'indépendance par le khi-deux, et vérifier qu'un échantillon suit une loi supposée.
- **Notions et formules** : test de deux proportions ; effectifs attendus Eᵢⱼ = (total de ligne × total de colonne) ÷ n ; χ² = Σ (O − E)² ÷ E et ses degrés de liberté ; diagramme quantile-quantile ; ajouts du contrôle : Kolmogorov-Smirnov (D = sup |Fₙ(x) − F₀(x)|), correction de Lilliefors, Anderson-Darling, Shapiro-Wilk, khi-deux d'adéquation avec paramètres estimés, à (k − 1 − nombre de paramètres estimés) degrés de liberté ; rejet d'écarts sans importance quand n est grand.
- **Démonstrations à écrire** : effectifs attendus sous indépendance ; décompte des degrés de liberté (r − 1) × (c − 1).
- **Animation vectorielle** : la fonction de répartition empirique en escalier se superpose à la théorique et le plus grand écart vertical D s'allume ; les points du diagramme quantile-quantile s'alignent ou se courbent.
- **Prérequis** : 11, 34, 42.
- **Examens et cours visés** : MAS-I B ; Laval STT-4400 et STT-4500 ; Actuariel (tests d'adéquation).
- **État** : prévue.

### 107. Tables de contingence : test exact de Fisher, test de McNemar et mesures d'association

- **Compétence visée** : analyser un tableau 2 × 2 ou r × c quand le khi-deux ne convient pas, et mesurer la force d'une association.
- **Notions et formules** : test exact de Fisher par la loi hypergéométrique ; test de McNemar pour des paires ; V de Cramér, coefficient φ ; rapport de cotes et son intervalle par ln(OR) ± z × √(1 ÷ a + 1 ÷ b + 1 ÷ c + 1 ÷ d) ; tables stratifiées et estimateur de Mantel-Haenszel (idée).
- **Démonstrations à écrire** : probabilité hypergéométrique d'un tableau à marges fixées ; statistique de McNemar (b − c)² ÷ (b + c) sur les paires discordantes.
- **Animation vectorielle** : tous les tableaux compatibles avec les marges défilent, ceux au moins aussi extrêmes se colorent et leurs probabilités s'additionnent.
- **Prérequis** : 45 ; Probabilités 21.
- **Examens et cours visés** : Laval STT-4400 ; Waterloo STAT 431.
- **État** : prévue.

### 155. Biostatistique et épidémiologie : prévalence, incidence, taux standardisés, cohortes et cas-témoins, tests diagnostiques

- **Compétence visée** : calculer et interpréter les mesures de fréquence et d'association d'une étude épidémiologique, et évaluer un test diagnostique.
- **Notions et formules** : prévalence ; incidence cumulée et taux d'incidence par personne-temps ; standardisation directe et indirecte par âge et sexe, ratio standardisé de mortalité ; risque relatif, différence de risques, rapport de cotes ; études de cohorte, cas-témoins, transversales, et mesure estimable dans chacune ; sensibilité, spécificité, valeurs prédictives positive et négative, rôle de la prévalence ; confusion et stratification de Mantel-Haenszel.
- **Démonstrations à écrire** : dans une étude cas-témoins, le rapport de cotes de l'exposition est égal au rapport de cotes de la maladie ; valeur prédictive positive par Bayes (renvoi Probabilités 5).
- **Animation vectorielle** : deux populations de structures d'âge différentes se superposent à une population type et leurs taux bruts puis standardisés se comparent.
- **Prérequis** : 11, 45, 107 ; Probabilités 5.
- **Examens et cours visés** : Waterloo STAT 337 ; Montréal STT 6510 (en introduction).
- **État** : prévue.

### 46. Lien entre tests et intervalles, tests d'équivalence

- **Compétence visée** : passer d'un test bilatéral à un intervalle de confiance, et conclure à une équivalence par deux tests unilatéraux.
- **Notions et formules** : dualité : H₀ : θ = θ₀ rejetée à 5 % si et seulement si θ₀ est hors de l'intervalle à 95 % ; présenter une estimation avec son intervalle ; absence de preuve et preuve d'absence ; marge d'équivalence fixée avant l'étude ; deux tests unilatéraux (TOST) et intervalle à 90 %.
- **Démonstrations à écrire** : la dualité test-intervalle pour le test t ; pourquoi TOST à 5 % correspond à un intervalle à 90 %.
- **Animation vectorielle** : un intervalle glisse face à la marge d'équivalence ; on conclut quand il y entre tout entier.
- **Prérequis** : 40, 42, 44.
- **Examens et cours visés** : cursus universitaire ; Laval STT-1300.
- **État** : prévue.

### 47. Tests multiples, p-hacking et méta-analyse

- **Compétence visée** : corriger un ensemble de tests et combiner les résultats de plusieurs études.
- **Notions et formules** : P(au moins un faux positif) = 1 − (1 − α)ᵏ ; Bonferroni, Holm ; Benjamini-Hochberg et taux de fausses découvertes ; recherche exploratoire et confirmatoire, p-hacking, HARKing, pré-enregistrement ; méta-analyse par poids inverses de variance θ̂ = Σ wᵢ × θ̂ᵢ ÷ Σ wᵢ ; forest plot ; Q de Cochran, I² ; effets fixes et aléatoires ; funnel plot et biais de publication.
- **Démonstrations à écrire** : inégalité de Bonferroni par l'union ; variance de l'estimateur combiné 1 ÷ Σ wᵢ.
- **Animation vectorielle** : les p-values triées se posent sous la droite de Benjamini-Hochberg ; le forest plot se construit étude par étude.
- **Prérequis** : 42, 43.
- **Examens et cours visés** : cursus universitaire ; ASA (reproductibilité).
- **État** : prévue.

### 48. Régression linéaire simple : estimation, R² et résidus

- **Compétence visée** : écrire le modèle de régression simple, en estimer les coefficients et juger l'ajustement par R² et les résidus.
- **Notions et formules** : yᵢ = β₀ + β₁ × xᵢ + εᵢ ; β̂₁ = Σ (xᵢ − x̄) × (yᵢ − ȳ) ÷ Σ (xᵢ − x̄)² et β̂₀ = ȳ − β̂₁ × x̄ ; résidus ; SCT = SCE + SCR ; R² = SCE ÷ SCT = r² ; estimation de σ² par SCR ÷ (n − 2).
- **Démonstrations à écrire** : équations normales par dérivées partielles (renvoi Mathématiques) ; décomposition SCT = SCE + SCR avec double produit nul.
- **Animation vectorielle** : la variation totale de chaque point se coupe en deux segments, expliqué et résiduel, et les carrés des deux parties se comptent.
- **Prérequis** : 14, 39.
- **Examens et cours visés** : SRM 2 ; MAS-I C ; Laval STT-2100 ; Waterloo STAT 331.
- **État** : prévue.

### 49. Inférence sur les coefficients et ANOVA à un facteur

- **Compétence visée** : tester et encadrer une pente, prédire avec son incertitude, et comparer plusieurs moyennes par l'ANOVA.
- **Notions et formules** : ES(β̂₁) = σ̂ ÷ √(Σ (xᵢ − x̄)²) ; t = β̂₁ ÷ ES ; intervalle de la pente ; hypothèses du modèle ; ajout du contrôle : intervalle de la moyenne prédite ŷ₀ ± t × σ̂ × √(1 ÷ n + (x₀ − x̄)² ÷ Σ (xᵢ − x̄)²) et intervalle de prédiction avec « 1 + » sous la racine ; ANOVA à un facteur, SCT = SC entre + SC dans, F = CM entre ÷ CM dans ; ANOVA comme régression sur indicatrices.
- **Démonstrations à écrire** : variance de β̂₁ comme combinaison linéaire des yᵢ ; variance d'une prédiction nouvelle (σ² de l'observation plus variance de ŷ₀).
- **Animation vectorielle** : la bande de confiance en forme de trompette autour de la droite, puis la bande de prédiction plus large ; les groupes de l'ANOVA s'écartent ou se rapprochent et F varie.
- **Prérequis** : 34, 48.
- **Examens et cours visés** : SRM 2f (intervalles de confiance et de prédiction) ; MAS-I C (tableaux d'ANOVA) ; Laval STT-2100 et STT-2300.
- **État** : prévue.

### 105. Comparaisons multiples après une ANOVA : Tukey, Bonferroni et Scheffé

- **Compétence visée** : après une ANOVA significative, dire quels groupes diffèrent en contrôlant le risque global.
- **Notions et formules** : contraste Σ cᵢ × μᵢ avec Σ cᵢ = 0 ; taux d'erreur par famille ; méthode de Tukey (étendue studentisée) ; Bonferroni ; Scheffé pour tous les contrastes ; Dunnett face à un témoin ; choix selon la famille de comparaisons.
- **Démonstrations à écrire** : variance d'un contraste σ² × Σ (cᵢ² ÷ nᵢ) ; pourquoi Scheffé est plus large que Tukey pour les paires.
- **Animation vectorielle** : les intervalles de toutes les paires se posent face à zéro, ceux qui ne le touchent pas s'allument.
- **Prérequis** : 47, 49.
- **Examens et cours visés** : Laval STT-2300 ; Waterloo STAT 430.
- **État** : prévue.

> **Place de la vidéo 50** (« Outils de calcul 5 : matrices, systèmes, projections et décomposition en valeurs singulières ») : à regarder ici, dans le Parcours mathématiques, vidéos 11 à 14.

### 51. Régression multiple, variables indicatrices et interactions

- **Compétence visée** : interpréter un coefficient de régression multiple « toutes choses égales par ailleurs », coder une variable qualitative et interpréter une interaction.
- **Notions et formules** : y = β₀ + β₁ × x₁ + … + βₚ × xₚ + ε ; interprétation à autres variables fixées ; changement d'un coefficient quand on ajoute une variable (biais de variable omise) ; indicatrices et modalité de référence ; piège des indicatrices ; terme d'interaction x₁ × x₂ et pentes différentes par groupe ; écriture matricielle y = X × β + ε en aperçu.
- **Démonstrations à écrire** : formule du biais de variable omise dans le cas de deux variables.
- **Animation vectorielle** : un plan de régression se pose dans le nuage en trois dimensions et tourne ; deux droites parallèles (indicatrice) puis de pentes différentes (interaction).
- **Prérequis** : 49 ; Mathématiques 11 à 14.
- **Examens et cours visés** : SRM 2 ; MAS-I C (prédicteurs catégoriels et interactions) ; PA 4 ; Laval STT-2100.
- **État** : prévue.

### 101. Le modèle linéaire en écriture matricielle : moindres carrés et théorème de Gauss-Markov

- **Compétence visée** : estimer un modèle linéaire en écriture matricielle et démontrer que les moindres carrés sont le meilleur estimateur linéaire sans biais.
- **Notions et formules** : y = X × β + ε, E(ε) = 0, Var(ε) = σ² × I ; équations normales Xᵀ × X × β̂ = Xᵀ × y ; β̂ = (Xᵀ × X)⁻¹ × Xᵀ × y ; matrice chapeau H et projection orthogonale ; Var(β̂) = σ² × (Xᵀ × X)⁻¹ ; s² = SCR ÷ (n − p − 1) ; théorème de Gauss-Markov.
- **Démonstrations à écrire** : équations normales par l'orthogonalité des résidus ; sans-biais et variance de β̂ ; Gauss-Markov par la différence de variances semi-définie positive.
- **Animation vectorielle** : le vecteur y se projette sur le plan engendré par les colonnes de X ; le résidu tombe à angle droit.
- **Prérequis** : 51 ; Mathématiques 11 à 14.
- **Examens et cours visés** : SRM 2 ; MAS-I C ; Laval STT-2100 et STT-4300 ; Waterloo STAT 331.
- **État** : prévue.

### 102. Inférence dans le modèle linéaire général : tests F emboîtés, contrastes et prévision

- **Compétence visée** : tester un groupe de coefficients par un test F emboîté, tester un contraste et prédire avec son intervalle.
- **Notions et formules** : test F global et emboîté F = ((SCR_réduit − SCR_complet) ÷ q) ÷ (SCR_complet ÷ (n − p − 1)) ; hypothèse linéaire générale C × β = d ; test t d'un contraste ; ajout du contrôle : intervalle de la moyenne prédite et intervalle de prédiction en régression multiple avec x₀ᵀ × (Xᵀ × X)⁻¹ × x₀ ; lecture de sorties logicielles.
- **Démonstrations à écrire** : variance de x₀ᵀ × β̂ ; lien entre test F emboîté et R² des deux modèles.
- **Animation vectorielle** : deux sous-espaces emboîtés ; la différence des longueurs des résidus au carré se lit comme le numérateur de F.
- **Prérequis** : 101.
- **Examens et cours visés** : SRM 2f ; MAS-I C ; Laval STT-4300.
- **État** : prévue.

### 103. Moindres carrés pondérés et généralisés, erreurs corrélées

- **Compétence visée** : estimer un modèle linéaire quand les erreurs n'ont pas la même variance ou sont corrélées.
- **Notions et formules** : Var(ε) = σ² × V ; moindres carrés pondérés avec poids 1 ÷ variance ; moindres carrés généralisés β̂ = (Xᵀ × V⁻¹ × X)⁻¹ × Xᵀ × V⁻¹ × y ; blanchiment par V^(−1/2) ; erreurs autorégressives d'ordre 1 ; moindres carrés généralisés réalisables ; erreurs standard robustes (sandwich, idée).
- **Démonstrations à écrire** : retour au modèle de Gauss-Markov après transformation par V^(−1/2).
- **Animation vectorielle** : un nuage en éventail se redresse en bande régulière après pondération.
- **Prérequis** : 102.
- **Examens et cours visés** : MAS-II D (régression à erreurs autocorrélées) ; Laval STT-4300 ; Waterloo STAT 331.
- **État** : prévue.

### 52. Diagnostics de régression et multicolinéarité

- **Compétence visée** : lire les graphiques de résidus, repérer hétéroscédasticité, non-linéarité et points influents, et mesurer la multicolinéarité.
- **Notions et formules** : résidus contre valeurs ajustées ; hétéroscédasticité et non-linéarité ; levier et distance de Cook (première approche) ; multicolinéarité et inflation des erreurs standard ; facteur d'inflation de la variance VIF = 1 ÷ (1 − R²ⱼ).
- **Démonstrations à écrire** : Var(β̂ⱼ) = σ² ÷ ((n − 1) × s²ⱼ × (1 − R²ⱼ)), d'où vient le VIF.
- **Animation vectorielle** : un point de fort levier tire la droite vers lui ; deux variables presque alignées rendent le plan de régression instable.
- **Prérequis** : 101.
- **Examens et cours visés** : SRM 2 ; MAS-I C ; Laval STT-2100.
- **État** : prévue.

### 156. Diagnostics avancés de régression : levier, distance de Cook, graphiques de variable ajoutée et transformation de Box-Cox

- **Compétence visée** : diagnostiquer un modèle linéaire avec les outils nommés à l'examen, et choisir une transformation de Box-Cox.
- **Notions et formules** : H = X × (Xᵀ × X)⁻¹ × Xᵀ, levier hᵢᵢ, Σ hᵢᵢ = p + 1 ; résidus standardisés et studentisés ; distance de Cook Dᵢ = rᵢ² × hᵢᵢ ÷ ((p + 1) × (1 − hᵢᵢ)) ; DFFITS, DFBETAS ; graphique de variable ajoutée, de résidus partiels, de modèle marginal ; diagramme quantile-quantile des résidus ; Box-Cox y^(λ) = (y^λ − 1) ÷ λ et ln y si λ = 0, choix de λ par la vraisemblance profilée.
- **Démonstrations à écrire** : Var(eᵢ) = σ² × (1 − hᵢᵢ) ; pente du graphique de variable ajoutée égale à β̂ⱼ du modèle complet (théorème de Frisch-Waugh-Lovell).
- **Animation vectorielle** : le graphique de variable ajoutée se construit par deux régressions de résidus ; la courbe de log-vraisemblance en λ et son intervalle.
- **Prérequis** : 52, 101.
- **Examens et cours visés** : MAS-I C8 (graphiques de résidus, de modèle marginal, quantile-quantile et de variable ajoutée) ; SRM 2 ; Laval STT-4300.
- **État** : prévue.

### 53. Transformations, non-linéarité et choix de modèle

- **Compétence visée** : transformer une variable pour linéariser une relation, et choisir un modèle sans surajuster.
- **Notions et formules** : pente après logarithme (modèles log-niveau, niveau-log, log-log, lecture en %) ; terme quadratique ; surajustement ; échantillon de validation ; AIC = −2 × ℓ + 2 × k ; BIC = −2 × ℓ + k × ln n ; modèle pour expliquer et modèle pour prédire.
- **Démonstrations à écrire** : lecture en % d'un coefficient de modèle log-niveau par 100 × (e^β − 1).
- **Animation vectorielle** : un nuage courbe se redresse quand l'axe passe en échelle logarithmique ; l'erreur d'entraînement baisse et l'erreur de validation remonte avec la complexité.
- **Prérequis** : 52, 39.
- **Examens et cours visés** : SRM 2 ; MAS-I C (AIC, BIC) ; Laval STT-2100.
- **État** : prévue.

### 104. Sélection de variables : AIC, BIC, méthodes pas à pas et leurs pièges

- **Compétence visée** : choisir les variables d'un modèle par un critère, et savoir pourquoi les méthodes pas à pas trompent l'inférence.
- **Notions et formules** : ajout du contrôle : meilleur sous-ensemble (2ᵖ modèles), sélection ascendante et descendante ; Cp de Mallows = (SCR + 2 × d × σ̂²) ÷ n ; R² ajusté = 1 − (SCR ÷ (n − d − 1)) ÷ (SCT ÷ (n − 1)) ; formules de l'AIC et du BIC de l'ISLR 6.1.3 ; validation croisée ; pièges : p-values après sélection, instabilité, biais des coefficients.
- **Démonstrations à écrire** : nombre de modèles examinés par la sélection ascendante, 1 + p × (p + 1) ÷ 2.
- **Animation vectorielle** : l'arbre des modèles candidats s'élague à chaque étape de la sélection ascendante ; les courbes Cp, BIC et R² ajusté selon d.
- **Prérequis** : 53.
- **Examens et cours visés** : SRM 2e ; MAS-I C ; PA 4.
- **État** : prévue.

### 54. Régression quantile et statistique robuste

- **Compétence visée** : modéliser un quantile conditionnel et estimer un centre ou une pente sans se laisser tirer par les valeurs extrêmes.
- **Notions et formules** : perte de quantile ρ_τ(u) = u × (τ − 1(u < 0)) ; régression médiane ; coefficients différents selon le quantile ; moyenne tronquée ; écart absolu médian (MAD) ; point de rupture ; M-estimateur (perte de Huber) ; régression robuste ; erreur, valeur rare et observation influente.
- **Démonstrations à écrire** : minimiser Σ |xᵢ − m| donne la médiane ; point de rupture de la moyenne (0) et de la médiane (50 %).
- **Animation vectorielle** : des droites de quantiles 0,1, 0,5 et 0,9 s'ouvrent en éventail dans un nuage hétéroscédastique ; une valeur aberrante tire la moyenne mais pas la médiane.
- **Prérequis** : 53, 10.
- **Examens et cours visés** : cursus universitaire (Laval STT-4300, STT-4500).
- **État** : prévue.

### 55. Plans d'expérience : ANOVA à deux facteurs, plans factoriels et blocs

- **Compétence visée** : analyser un plan à deux facteurs avec interaction, construire un plan factoriel 2ᵏ et utiliser des blocs.
- **Notions et formules** : modèle yᵢⱼₖ = μ + αᵢ + βⱼ + (αβ)ᵢⱼ + εᵢⱼₖ ; tableau d'ANOVA à deux facteurs ; effets principaux et interaction, graphique d'interaction ; plan factoriel complet 2ᵏ, effets estimés par contrastes ; plan fractionnaire et alias (première approche) ; blocs complets randomisés.
- **Démonstrations à écrire** : estimation d'un effet principal dans un plan 2² comme différence de moyennes ; décomposition de la somme des carrés en quatre parts.
- **Animation vectorielle** : le cube d'un plan 2³ se dessine, ses sommets portent les résultats, les faces opposées se comparent pour chaque effet.
- **Prérequis** : 49.
- **Examens et cours visés** : Laval STT-2300 et STT-4100 ; Waterloo STAT 430.
- **État** : prévue.

### 106. Analyse de covariance et plans à mesures répétées

- **Compétence visée** : ajuster une comparaison de groupes sur une covariable, et analyser des mesures répétées sur les mêmes sujets.
- **Notions et formules** : ANCOVA, droites parallèles et moyennes ajustées ; hypothèse de pentes égales ; plans à mesures répétées ; sphéricité et correction de Greenhouse-Geisser ; plan croisé (crossover) ; lien avec les modèles mixtes (vidéo 60).
- **Démonstrations à écrire** : moyenne ajustée ȳᵢ − β̂ × (x̄ᵢ − x̄).
- **Animation vectorielle** : deux groupes de droites parallèles glissent jusqu'à la même valeur de covariable ; la différence ajustée se lit.
- **Prérequis** : 55, 51.
- **Examens et cours visés** : Laval STT-2300 et STT-4100 ; Waterloo STAT 430.
- **État** : prévue.

### 157. Plans d'expérience classiques : carré latin, parcelles divisées, plans emboîtés et composantes de variance

- **Compétence visée** : reconnaître et analyser un carré latin, un plan à parcelles divisées et un plan emboîté, et estimer des composantes de variance.
- **Notions et formules** : carré latin (deux facteurs de blocage et un traitement), son modèle et son tableau d'ANOVA ; carré gréco-latin ; parcelles divisées, grande et petite parcelle, deux termes d'erreur ; facteurs croisés ou emboîtés ; ANOVA à effets aléatoires yᵢⱼ = μ + aᵢ + εᵢⱼ ; espérances des carrés moyens, σ̂²_a = (CM entre − CM dans) ÷ n ; effets fixes ou aléatoires.
- **Démonstrations à écrire** : E(CM entre) = σ² + n × σ²_a dans le modèle à un facteur aléatoire, ligne par ligne.
- **Animation vectorielle** : une grille 4 × 4 se remplit de lettres sans répétition en ligne ni en colonne ; un champ se coupe en grandes parcelles puis en petites.
- **Prérequis** : 55, 106.
- **Examens et cours visés** : Waterloo STAT 430 ; Laval STT-4100 et STT-2300.
- **État** : prévue.

### 158. Plans 2ᵏ fractionnaires et surfaces de réponse : alias, résolution, plans composites centrés

- **Compétence visée** : construire un plan fractionnaire, en lire la structure d'alias et la résolution, puis optimiser un procédé par une surface de réponse.
- **Notions et formules** : plan 2ᵏ⁻ᵖ, générateurs (par exemple D = A × B × C) et relation de définition I = A × B × C × D ; alias ; résolution III, IV, V ; plans de criblage ; modèle du second ordre y = β₀ + Σ βᵢ × xᵢ + Σ βᵢᵢ × xᵢ² + Σ βᵢⱼ × xᵢ × xⱼ ; plan composite centré, points axiaux et points au centre ; plus forte pente ; point stationnaire.
- **Démonstrations à écrire** : calcul des alias en multipliant par la relation de définition (A² = I) ; point stationnaire par dérivées partielles nulles.
- **Animation vectorielle** : la moitié des sommets du cube 2⁴ s'allume pour la fraction ; une surface de réponse en relief, ses courbes de niveau et le chemin de plus forte pente.
- **Prérequis** : 55, 157 ; Mathématiques 10.
- **Examens et cours visés** : Laval STT-4100 ; Waterloo STAT 430 et 435.
- **État** : prévue.

### 56. Conduire un essai randomisé

- **Compétence visée** : planifier un essai randomisé et en analyser les résultats malgré l'attrition et la non-conformité.
- **Notions et formules** : unité de randomisation (individu, classe, village) ; randomisation par blocs et stratifiée ; placebo, simple et double aveugle ; intention de traiter et traitement reçu ; attrition, contamination, non-conformité ; effet du traitement reçu = effet en intention de traiter ÷ (différence des taux de traitement).
- **Démonstrations à écrire** : l'estimateur de Wald de l'effet chez les observants à partir de l'effet en intention de traiter.
- **Animation vectorielle** : des participants se répartissent au hasard en deux bras, certains changent de bras ou disparaissent, et les deux analyses se comparent.
- **Prérequis** : 3, 44, 55.
- **Examens et cours visés** : cursus universitaire ; Waterloo STAT 438 (en introduction).
- **État** : prévue.

### 57. Régression logistique et rapport de cotes

- **Compétence visée** : modéliser une réponse binaire par une régression logistique et interpréter ses coefficients comme des rapports de cotes.
- **Notions et formules** : limites de la droite pour une probabilité ; cote p ÷ (1 − p) et log-cote ; modèle ln(p ÷ (1 − p)) = β₀ + β₁ × x ; p = 1 ÷ (1 + e^(−(β₀ + β₁ × x))) ; rapport de cotes e^β₁ ; rapport de cotes et risque relatif dans un tableau 2 × 2, quand ils divergent ; estimation par maximum de vraisemblance ; fonction de lien.
- **Démonstrations à écrire** : passage de la log-cote à la probabilité ; e^β₁ comme rapport des cotes en x + 1 et en x.
- **Animation vectorielle** : une droite qui sort de [0 ; 1] se plie en sigmoïde ; la sigmoïde glisse et se raidit quand β₀ et β₁ changent.
- **Prérequis** : 39, 51.
- **Examens et cours visés** : SRM 2 (Frees ch. 11) ; MAS-I C ; PA 4 ; Waterloo STAT 431.
- **État** : prévue.

### 159. Régression probit et lien log-log complémentaire : choisir le lien d'une réponse binaire

- **Compétence visée** : écrire un modèle probit ou log-log complémentaire, interpréter ses coefficients et choisir le lien d'une réponse binaire.
- **Notions et formules** : modèle à variable latente y* = xᵀ × β + ε, y = 1 si y* > 0 ; probit Φ⁻¹(p) = xᵀ × β ; log-log complémentaire ln(−ln(1 − p)) = xᵀ × β, asymétrique ; lien avec un comptage de Poisson sous-jacent ; comparaison logit, probit, log-log complémentaire (logit ≈ 1,6 × probit) ; effets marginaux φ(xᵀ × β) × βⱼ ; choix par la déviance et l'AIC.
- **Démonstrations à écrire** : le probit découle d'une variable latente à erreur normale ; le log-log complémentaire découle de P(N ≥ 1) = 1 − e^(−λ) avec ln λ = xᵀ × β.
- **Animation vectorielle** : les trois courbes de lien se superposent ; la densité de l'erreur latente se décale et l'aire au-dessus de zéro donne p.
- **Prérequis** : 57.
- **Examens et cours visés** : SRM 2 (Frees ch. 11) ; MAS-I C2 (choix du lien, Dobson et Barnett ch. 7).
- **État** : prévue.

### 108. Régression logistique multinomiale et ordinale

- **Compétence visée** : modéliser une réponse à plusieurs modalités, nominale ou ordonnée, et interpréter les coefficients.
- **Notions et formules** : logit généralisé par rapport à une modalité de référence, ln(pⱼ ÷ p₁) = xᵀ × βⱼ ; probabilités par la fonction softmax ; modèle ordinal à cotes proportionnelles ln(P(Y ≤ j) ÷ P(Y > j)) = αⱼ − xᵀ × β ; test de l'hypothèse des cotes proportionnelles ; indépendance des alternatives non pertinentes.
- **Démonstrations à écrire** : retrouver les probabilités à partir des log-cotes de la multinomiale.
- **Animation vectorielle** : des seuils αⱼ se posent sur la densité d'une variable latente et découpent les modalités ordonnées.
- **Prérequis** : 57.
- **Examens et cours visés** : SRM 2 (Frees ch. 11) ; MAS-I C ; Laval STT-4400 ; Waterloo STAT 431.
- **État** : prévue.

### 117. Inférence causale : résultats potentiels, appariement et score de propension

- **Compétence visée** : définir un effet causal par les résultats potentiels et l'estimer dans une étude observationnelle par appariement ou score de propension.
- **Notions et formules** : résultats potentiels Y(1) et Y(0) ; effet moyen E(Y(1) − Y(0)) et effet chez les traités ; ignorabilité et positivité ; appariement sur les covariables ; score de propension e(x) = P(T = 1 | X = x) ; appariement et stratification sur le score ; équilibre des covariables ; ajout du contrôle : estimateur de base par pondération inverse du score, Σ Tᵢ × Yᵢ ÷ e(xᵢ) ÷ n − Σ (1 − Tᵢ) × Yᵢ ÷ (1 − e(xᵢ)) ÷ n.
- **Démonstrations à écrire** : sous ignorabilité, E(T × Y ÷ e(X)) = E(Y(1)).
- **Animation vectorielle** : deux nuages de traités et de témoins mal équilibrés ; chaque point grossit selon son poids jusqu'à ce que les distributions se superposent.
- **Prérequis** : 56, 57 ; Probabilités 13.
- **Examens et cours visés** : Waterloo STAT 438 ; cursus universitaire.
- **État** : prévue.

### 118. Variables instrumentales, différences de différences et régression sur discontinuité

- **Compétence visée** : estimer un effet causal quand la confusion n'est pas observée, avec un instrument, une double différence ou un seuil.
- **Notions et formules** : instrument (pertinence, exclusion) ; estimateur de Wald et doubles moindres carrés ; effet local chez les observants ; différences de différences et hypothèse de tendances parallèles ; régression sur discontinuité nette et floue, fenêtre autour du seuil.
- **Démonstrations à écrire** : estimateur instrumental Cov(Z, Y) ÷ Cov(Z, X) ; double différence comme différence de deux différences dans un tableau 2 × 2.
- **Animation vectorielle** : deux courbes de tendance parallèles, l'une décroche après le traitement ; une droite de régression se brise au seuil.
- **Prérequis** : 117, 51.
- **Examens et cours visés** : cursus universitaire ; catalogue d'économétrie pour approfondir.
- **État** : prévue.

### 58. Régression de Poisson et modèles linéaires généralisés

- **Compétence visée** : modéliser un comptage par une régression de Poisson avec exposition, et décrire tout modèle linéaire généralisé par sa loi, son lien et sa déviance.
- **Notions et formules** : ln μ = ln(exposition) + xᵀ × β ; e^β comme rapport de taux ; surdispersion et binomiale négative (première approche) ; famille exponentielle, prédicteur linéaire η = xᵀ × β, fonction de lien g(μ) = η, liens canoniques ; déviance D = 2 × (ℓ_saturé − ℓ_modèle) ; comparaison de modèles emboîtés par différence de déviances.
- **Démonstrations à écrire** : écriture de la loi de Poisson sous forme de famille exponentielle ; déviance de la Poisson 2 × Σ (yᵢ × ln(yᵢ ÷ μ̂ᵢ) − (yᵢ − μ̂ᵢ)).
- **Animation vectorielle** : les comptages observés en points, la courbe exponentielle ajustée et, à chaque x, une petite loi de Poisson qui se dessine verticalement.
- **Prérequis** : 57 ; Probabilités 8.
- **Examens et cours visés** : SRM 2 (Frees ch. 12) ; MAS-I C ; PA 4 ; Waterloo STAT 431.
- **État** : prévue.

### 109. Modèles log-linéaires pour les tables de contingence

- **Compétence visée** : modéliser les effectifs d'une table de contingence par un modèle log-linéaire et tester des structures d'indépendance.
- **Notions et formules** : ln μᵢⱼ = λ + λᵢ^A + λⱼ^B + λᵢⱼ^AB ; indépendance, indépendance conditionnelle, association homogène dans une table à trois entrées ; modèles hiérarchiques ; déviance G² ; lien avec la régression logistique.
- **Démonstrations à écrire** : l'indépendance μᵢⱼ = n × pᵢ × pⱼ devient additive après logarithme.
- **Animation vectorielle** : un cube de contingence 2 × 2 × 2 se découpe en couches ; les termes du modèle s'ajoutent un à un et l'ajustement s'améliore.
- **Prérequis** : 58, 107.
- **Examens et cours visés** : Laval STT-4400 ; Waterloo STAT 431.
- **État** : prévue.

### 110. Estimer un modèle linéaire généralisé : vraisemblance, algorithme IRLS et résidus

- **Compétence visée** : expliquer comment un logiciel estime un modèle linéaire généralisé et lire ses résidus.
- **Notions et formules** : fonction score et information de Fisher d'un GLM ; méthode de Newton-Raphson et scores de Fisher ; algorithme des moindres carrés pondérés itérés (IRLS), réponse de travail et poids ; paramètre de dispersion ; résidus de Pearson et de déviance ; erreurs standard par (Xᵀ × W × X)⁻¹.
- **Démonstrations à écrire** : une itération de Newton-Raphson réécrite comme une régression pondérée.
- **Animation vectorielle** : la log-vraisemblance et ses approximations quadratiques successives qui convergent vers le maximum.
- **Prérequis** : 58, 101 ; Mathématiques 16.
- **Examens et cours visés** : MAS-I C (sorties logicielles) ; Waterloo STAT 431.
- **État** : prévue.

### 160. Comptages en pratique : binomiale négative, quasi-Poisson, exposition, variable de décalage et poids

- **Compétence visée** : modéliser des comptages surdispersés, intégrer exposition et poids, et choisir entre Poisson, quasi-Poisson et binomiale négative.
- **Notions et formules** : variable de décalage ln(exposition) au coefficient fixé à 1 ; poids a priori ; mesure de la surdispersion φ̂ = Σ (résidus de Pearson)² ÷ (n − p) ; quasi-Poisson Var(Y) = φ × μ ; binomiale négative Var(Y) = μ + μ² ÷ θ ; comparaison par la déviance, l'AIC et un test ; variables de contrôle ; lecture de sorties.
- **Démonstrations à écrire** : la binomiale négative comme mélange Poisson-gamma (renvoi Probabilités 18) et sa variance par la variance totale.
- **Animation vectorielle** : l'histogramme des comptages observés face à la Poisson ajustée, puis à la binomiale négative, qui épouse la queue.
- **Prérequis** : 58, 110 ; Probabilités 18, 21.
- **Examens et cours visés** : MAS-I C6 (variables de contrôle et de décalage) ; PA 4b (décalages et poids) ; SRM 2 (Frees ch. 12).
- **État** : prévue.

### 59. Modéliser des montants et des excès de zéros : Gamma et Tweedie

- **Compétence visée** : modéliser des montants positifs asymétriques et des comptages avec trop de zéros.
- **Notions et formules** : GLM gamma à lien log, variance proportionnelle à μ² ; prime pure = fréquence × sévérité ; modèle de Tweedie Var(Y) = φ × μ^p avec 1 < p < 2 et masse en zéro ; excès de zéros par rapport à une Poisson ; modèle à inflation de zéros (deux sources de zéros) et modèle à seuil (décider, puis combien) ; lecture des deux parties.
- **Démonstrations à écrire** : P(Y = 0) sous un modèle à inflation de zéros, π + (1 − π) × e^(−λ).
- **Animation vectorielle** : une barre de zéros qui dépasse la Poisson, puis se coupe en deux couleurs selon sa source.
- **Prérequis** : 58, 160.
- **Examens et cours visés** : SRM 2 (Frees ch. 12-13) ; MAS-I C ; PA 4 ; Actuariel 52.
- **État** : prévue.

### 60. Effets aléatoires et modèles mixtes

- **Compétence visée** : reconnaître des données groupées, écrire un modèle à effets aléatoires et interpréter le rétrécissement et la corrélation intra-classe.
- **Notions et formules** : données groupées et observations dépendantes ; yᵢⱼ = β₀ + uⱼ + β₁ × xᵢⱼ + εᵢⱼ ; ordonnée à l'origine aléatoire et pente aléatoire ; corrélation intra-classe ICC = σ²_u ÷ (σ²_u + σ²_ε) ; rétrécissement vers la moyenne ; modèle mixte ou erreurs standard groupées.
- **Démonstrations à écrire** : covariance de deux observations du même groupe égale à σ²_u, d'où l'ICC ; prédiction d'un effet de groupe comme moyenne pondérée de la moyenne du groupe et de la moyenne générale.
- **Animation vectorielle** : les droites de chaque groupe se rapprochent de la droite commune, d'autant plus que le groupe est petit.
- **Prérequis** : 51, 49.
- **Examens et cours visés** : MAS-II B ; Laval STT-4300.
- **État** : prévue.

### 161. Modèles linéaires mixtes en pratique : pentes aléatoires, modèles à deux et trois niveaux, REML et EBLUP

- **Compétence visée** : construire, estimer et comparer des modèles mixtes à deux ou trois niveaux selon le programme de MAS-II.
- **Notions et formules** : écriture y = X × β + Z × u + ε, u de loi N(0 ; G), ε de loi N(0 ; R) ; intercepts et pentes aléatoires ; modèles à deux et trois niveaux ; mesures répétées et structures de covariance (symétrie composée, autorégressive d'ordre 1, non structurée) ; ML et REML ; EBLUP et rétrécissement ; test du rapport de vraisemblance d'une composante de variance à la frontière (mélange 50-50 de χ²(0) et χ²(1)) ; diagnostics ; AIC et BIC pour choisir la covariance.
- **Démonstrations à écrire** : Var(y) = Z × G × Zᵀ + R ; pourquoi la p-value du test à la frontière est la moitié de celle du χ²(1).
- **Animation vectorielle** : trois niveaux (élèves, classes, écoles) s'emboîtent comme des boîtes ; les matrices de covariance se dessinent case par case selon la structure.
- **Prérequis** : 60, 101.
- **Examens et cours visés** : MAS-II B (West, Welsh et Galecki, 3ᵉ éd.) ; Laval STT-4300.
- **État** : prévue.

### 111. Données longitudinales : quasi-vraisemblance et équations d'estimation généralisées

- **Compétence visée** : analyser des mesures répétées par des équations d'estimation généralisées et choisir entre modèle marginal et modèle mixte.
- **Notions et formules** : modèle marginal et modèle conditionnel ; quasi-vraisemblance (moyenne et variance seules) ; équations d'estimation généralisées Σ Dᵢᵀ × Vᵢ⁻¹ × (yᵢ − μᵢ) = 0 ; matrice de corrélation de travail (indépendance, échangeable, AR(1)) ; estimateur sandwich robuste ; données manquantes complètement au hasard.
- **Démonstrations à écrire** : pourquoi l'estimateur reste convergent quand la corrélation de travail est fausse, et pourquoi il faut alors le sandwich.
- **Animation vectorielle** : des trajectoires individuelles en spaghetti, la courbe moyenne marginale qui se dégage, et les courbes conditionnelles par sujet.
- **Prérequis** : 60, 110, 161.
- **Examens et cours visés** : Waterloo STAT 437 ; cursus universitaire.
- **État** : prévue.

### 61. Simulation de Monte-Carlo et bootstrap

- **Compétence visée** : estimer une quantité par simulation avec sa précision, et construire un intervalle bootstrap par percentiles.
- **Notions et formules** : estimateur de Monte-Carlo (1 ÷ N) × Σ g(Xᵢ) ; erreur standard en 1 ÷ √N ; nombre de simulations pour une précision voulue ; bootstrap : tirage avec remise, B réplications ; erreur standard bootstrap ; intervalle par percentiles ; limites (petits échantillons, dépendance).
- **Démonstrations à écrire** : variance de l'estimateur de Monte-Carlo Var(g(X)) ÷ N ; probabilité qu'une observation donnée manque dans un échantillon bootstrap, (1 − 1 ÷ n)ⁿ ≈ e⁻¹.
- **Animation vectorielle** : des échantillons bootstrap tirés de l'urne des données, leurs statistiques qui s'empilent en histogramme, les percentiles 2,5 % et 97,5 % qui se posent.
- **Prérequis** : 40, 93 ; Probabilités 12.
- **Examens et cours visés** : Waterloo STAT 340 et 341 ; Montréal STT 6220 (en introduction).
- **État** : prévue.

### 96. Générer des variables aléatoires : inversion, rejet et Box-Muller

- **Compétence visée** : générer des valeurs d'une loi donnée à partir de nombres uniformes, par inversion, par rejet ou par Box-Muller.
- **Notions et formules** : générateurs pseudo-aléatoires et graine ; méthode d'inversion X = F⁻¹(U) ; loi exponentielle X = −ln(1 − U) ÷ λ ; lois discrètes par inversion ; méthode du rejet avec enveloppe c × g(x) et taux d'acceptation 1 ÷ c ; méthode de Box-Muller ; mélanges.
- **Démonstrations à écrire** : P(F⁻¹(U) ≤ x) = F(x) ; validité du rejet ; Box-Muller par passage en coordonnées polaires (renvoi Probabilités 65), avec le jacobien.
- **Animation vectorielle** : des points uniformes sur l'axe vertical se projettent par la fonction de répartition sur l'axe horizontal ; des points tombent sous l'enveloppe et ne gardent que ceux sous la densité.
- **Prérequis** : 61 ; Probabilités 14.
- **Examens et cours visés** : Waterloo STAT 340 ; Actuariel (simulation).
- **État** : prévue.

### 97. Réduction de variance : variables antithétiques, variables de contrôle et échantillonnage préférentiel

- **Compétence visée** : réduire la variance d'une estimation de Monte-Carlo et chiffrer le gain obtenu.
- **Notions et formules** : variables antithétiques U et 1 − U, Var((g(U) + g(1 − U)) ÷ 2) ; variable de contrôle Y − c × (X − E(X)) et c optimal = Cov(X, Y) ÷ Var(X) ; stratification ; échantillonnage préférentiel E_f(g(X)) = E_h(g(X) × f(X) ÷ h(X)) ; choix de h ; efficacité relative.
- **Démonstrations à écrire** : c optimal en minimisant une variance du second degré ; sans-biais de l'échantillonnage préférentiel.
- **Animation vectorielle** : deux nuages d'estimations, avant et après réduction, dont la dispersion fond ; la densité h qui se déplace vers la queue d'intérêt.
- **Prérequis** : 96.
- **Examens et cours visés** : Waterloo STAT 340 ; Actuariel (simulation).
- **État** : prévue.

### 62. Tests de permutation et méthodes de rangs

- **Compétence visée** : réaliser un test de permutation et appliquer les tests de Mann-Whitney, de Wilcoxon et de Kruskal-Wallis sur un petit exemple.
- **Notions et formules** : test de permutation, distribution de la statistique sous H₀ par réaffectation des étiquettes, p-value de permutation ; passage aux rangs ; Mann-Whitney et ce qu'il teste réellement, P(X > Y) ; Wilcoxon ; Kruskal-Wallis pour plusieurs groupes ; ce que l'on gagne et perd à passer aux rangs.
- **Démonstrations à écrire** : nombre de permutations C(n₁ + n₂ ; n₁) ; somme des rangs n × (n + 1) ÷ 2.
- **Animation vectorielle** : les étiquettes des deux groupes se mélangent et se redistribuent ; chaque permutation ajoute un point à la distribution de référence.
- **Prérequis** : 42, 44, 61.
- **Examens et cours visés** : Laval STT-4500.
- **État** : prévue.

### 162. Tests de rangs : signe, Wilcoxon signé, Mann-Whitney, Kruskal-Wallis, Friedman, corrélations de Spearman et de Kendall

- **Compétence visée** : choisir et mener le test de rangs nommé qui convient à un plan, et mesurer une corrélation de rangs.
- **Notions et formules** : test du signe (loi binomiale de paramètre 1 ÷ 2) ; test des rangs signés de Wilcoxon W⁺ ; statistique U = R₁ − n₁ × (n₁ + 1) ÷ 2 de Mann-Whitney ; Kruskal-Wallis H = 12 ÷ (n × (n + 1)) × Σ Rⱼ² ÷ nⱼ − 3 × (n + 1) ; Friedman pour des blocs ; ex aequo et rangs moyens ; approximation normale ; Spearman ρ_s = 1 − 6 × Σ dᵢ² ÷ (n × (n² − 1)) ; tau de Kendall par paires concordantes et discordantes ; efficacité relative asymptotique (3 ÷ π ≈ 0,955 pour Mann-Whitney face au t sous normalité).
- **Démonstrations à écrire** : espérance et variance de W⁺ sous H₀ ; formule de Spearman à partir de la corrélation de Pearson des rangs.
- **Animation vectorielle** : les observations des deux groupes se rangent sur un même axe et reçoivent leurs rangs ; les paires concordantes et discordantes se relient par des segments de deux couleurs.
- **Prérequis** : 44, 62.
- **Examens et cours visés** : Laval STT-4500 ; cursus universitaire.
- **État** : prévue.

### 63. Validation croisée et reproductibilité

- **Compétence visée** : estimer l'erreur de prédiction par validation croisée sans fuite d'information, et organiser une analyse reproductible.
- **Notions et formules** : échantillon de validation ; validation croisée à k blocs, CV(k) = (1 ÷ k) × Σ EQMᵢ ; validation croisée un contre tous (LOOCV) et sa formule rapide en régression ; fuites d'information (prétraitement fait avant le découpage) ; chaîne reproductible : données brutes, script, graine, versions.
- **Démonstrations à écrire** : formule rapide de LOOCV, (1 ÷ n) × Σ ((yᵢ − ŷᵢ) ÷ (1 − hᵢᵢ))².
- **Animation vectorielle** : les données se découpent en k blocs, chaque bloc s'allume tour à tour comme bloc de test.
- **Prérequis** : 53, 93.
- **Examens et cours visés** : SRM 1 (ISLR ch. 5.1) ; PA ; MAS-II C.
- **État** : prévue.

### 121. Mener une consultation statistique et rédiger un rapport

- **Compétence visée** : conduire une consultation, de la question du client au rapport, en traduisant une question vague en question statistique.
- **Notions et formules** : entretien et reformulation ; ajout du contrôle : analytique descriptive, prédictive ou prescriptive, contraintes de mise en œuvre ; plan d'analyse ; taille d'échantillon ; limites et hypothèses ; structure d'un rapport (résumé, méthodes, résultats, limites) ; communiquer l'incertitude ; éthique (ASA).
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : une question vague se transforme, étape par étape, en population, variable, mesure et méthode.
- **Prérequis** : 63, 16.
- **Examens et cours visés** : PA 1 (définition du problème) ; Laval STT-3300 ; ASA (pratique statistique).
- **État** : prévue.

### 64. Lissage, splines et estimation de densité

- **Compétence visée** : lisser une relation sans forme imposée et estimer une densité par noyau, en réglant le degré de lissage.
- **Notions et formules** : régression locale ; splines cubiques, nœuds, splines naturelles ; spline de lissage et pénalité λ × ∫ f″(x)² dx ; modèles additifs généralisés ; choix du lissage par validation croisée ; estimateur à noyau f̂(x) = (1 ÷ (n × h)) × Σ K((x − xᵢ) ÷ h) ; largeur de fenêtre h et compromis biais-variance.
- **Démonstrations à écrire** : l'estimateur à noyau intègre à 1 (changement de variable u = (x − xᵢ) ÷ h).
- **Animation vectorielle** : une petite bosse se pose sur chaque observation et leur somme forme la densité ; h grandit et la courbe s'aplanit.
- **Prérequis** : 53, 63 ; Mathématiques 7.
- **Examens et cours visés** : SRM (ISLR ch. 7 en lecture complémentaire) ; Laval STT-4500.
- **État** : prévue.

### 65. Jackknife, intervalles bootstrap avancés et analyse multivers

- **Compétence visée** : corriger un biais par le jackknife, construire un intervalle BCa ou par blocs, et vérifier qu'un résultat tient aux choix d'analyse.
- **Notions et formules** : estimations jackknife θ̂₍₋ᵢ₎, biais (n − 1) × (θ̄₍.₎ − θ̂), variance jackknife ; intervalle BCa avec correction de biais z₀ et accélération a ; bootstrap par blocs pour séries ; cas d'échec du bootstrap (maximum, très petits échantillons, plans complexes) ; analyse multivers et courbe de spécifications ; exploratoire et confirmatoire.
- **Démonstrations à écrire** : le jackknife élimine le terme en 1 ÷ n du biais.
- **Animation vectorielle** : la courbe de spécifications se construit, chaque analyse ajoutant son estimation et son intervalle.
- **Prérequis** : 61.
- **Examens et cours visés** : Montréal STT 6220 ; cursus universitaire.
- **État** : prévue.

> **Place des vidéos 66 à 69** : les « Outils de calcul 6 » (optimisation, convexité, Lagrange, Newton-Raphson) et « Outils de calcul 7 » (démonstrations, convergence, espaces probabilisés, intégrale de Lebesgue) se regardent ici, au Parcours mathématiques (vidéos 15, 16 et 19 à 22). La marche aléatoire, les chaînes de Markov, le processus de Poisson, le mouvement brownien et les martingales (anciennes 68 et 69) se regardent au Parcours probabilités, vidéos 36 à 44.

## Niveau 4 · Approfondissements

### 70. Statistique bayésienne : loi a priori, modèle bêta-binomial et intervalle de crédibilité

- **Compétence visée** : mettre à jour une loi a priori par la vraisemblance, calculer une loi a posteriori bêta et un intervalle de crédibilité.
- **Notions et formules** : a posteriori ∝ vraisemblance × a priori ; mise à jour sur une grille ; loi bêta(a ; b) comme a priori d'une proportion ; a posteriori bêta(a + k ; b + n − k) ; moyenne a posteriori (a + k) ÷ (a + b + n) comme moyenne pondérée ; intervalle de crédibilité et intervalle de plus haute densité ; comparaison avec l'intervalle de confiance ; décision.
- **Démonstrations à écrire** : conjugaison bêta-binomiale en multipliant les deux noyaux ; la moyenne a posteriori comme compromis entre a ÷ (a + b) et k ÷ n.
- **Animation vectorielle** : la densité a priori se multiplie point par point par la vraisemblance et se renormalise en a posteriori ; chaque nouvelle donnée la resserre.
- **Prérequis** : 39, 40 ; Probabilités 5, 22.
- **Examens et cours visés** : Laval STT-4140 ; université seulement (bayésien retiré de MAS-II depuis 2023) ; base de la crédibilité (Actuariel 42).
- **État** : prévue.

### 71. Méthodes MCMC et modèles hiérarchiques bayésiens

- **Compétence visée** : décrire l'algorithme de Metropolis, lire des diagnostics simples et construire un modèle hiérarchique bayésien.
- **Notions et formules** : chaîne de Markov dont la loi stationnaire est l'a posteriori ; algorithme de Metropolis, proposition symétrique, taux d'acceptation min(1 ; π(θ*) ÷ π(θ)) ; période de chauffe ; trace et autocorrélation ; modèle hiérarchique, partage d'information entre groupes, rétrécissement (lien vidéo 60) ; comparaison bayésien et fréquentiste.
- **Démonstrations à écrire** : l'équilibre détaillé π(θ) × q(θ* | θ) × α(θ, θ*) = π(θ*) × q(θ | θ*) × α(θ*, θ) assure la loi stationnaire (renvoi Probabilités 38).
- **Animation vectorielle** : un marcheur se promène sur la courbe a posteriori, accepte ou refuse chaque pas, et l'histogramme de ses positions épouse la courbe.
- **Prérequis** : 70, 60 ; Probabilités 38.
- **Examens et cours visés** : Laval STT-4140 ; université seulement.
- **État** : prévue.

### 72. Données multivariées et loi normale multivariée

- **Compétence visée** : représenter des données à p variables comme un nuage, calculer et lire une matrice de corrélation, et décrire une loi normale multivariée.
- **Notions et formules** : individu comme point, variable comme axe ; vecteur des moyennes, matrice de covariance S = (1 ÷ (n − 1)) × Xcᵀ × Xc ; matrice de corrélation ; distance de Mahalanobis ; loi normale multivariée N(μ ; Σ), ellipses de densité ; marginales et conditionnelles normales (théorie complète : Probabilités 32).
- **Démonstrations à écrire** : écriture matricielle de S à partir des données centrées.
- **Animation vectorielle** : un nuage en trois dimensions tourne ; les ellipses de densité se dessinent et s'orientent selon la corrélation.
- **Prérequis** : 13, 101 ; Probabilités 32 ; Mathématiques 11 à 14.
- **Examens et cours visés** : Laval STT-2200 ; Montréal STT 6515 (en introduction).
- **État** : prévue.

### 113. MANOVA et T² de Hotelling

- **Compétence visée** : comparer des vecteurs de moyennes entre groupes par le T² de Hotelling et la MANOVA.
- **Notions et formules** : T² = n × (x̄ − μ₀)ᵀ × S⁻¹ × (x̄ − μ₀) et sa loi F ; T² à deux échantillons ; MANOVA, matrices H et E ; lambda de Wilks, trace de Pillai, trace de Hotelling-Lawley, plus grande racine de Roy ; hypothèses.
- **Démonstrations à écrire** : lien entre T² et la loi F, (n − p) ÷ (p × (n − 1)) × T² ; T² comme carré du plus grand t sur toutes les combinaisons linéaires.
- **Animation vectorielle** : deux ellipses de groupes se séparent ; la direction qui les sépare le mieux s'allume.
- **Prérequis** : 72, 49 ; Probabilités 32.
- **Examens et cours visés** : Laval STT-2200 ; Montréal STT 6515.
- **État** : prévue.

### 73. Analyse en composantes principales et analyse factorielle

- **Compétence visée** : réaliser et interpréter une analyse en composantes principales, et distinguer analyse factorielle et ACP.
- **Notions et formules** : directions de plus grande dispersion ; composantes comme vecteurs propres de la matrice de covariance ou de corrélation, variances égales aux valeurs propres ; standardiser ou non ; cercle des corrélations, carte des individus ; ajout du contrôle : chargements et scores, proportion de variance expliquée λⱼ ÷ Σ λ et cumulée, graphique des éboulis ; analyse factorielle, saturations, variables latentes et leurs limites.
- **Démonstrations à écrire** : maximiser Var(aᵀ × x) sous aᵀ × a = 1 par un multiplicateur de Lagrange donne un vecteur propre (renvoi Mathématiques 16).
- **Animation vectorielle** : un axe pivote dans le nuage et la variance projetée se lit sur une jauge jusqu'à son maximum ; le nuage tourne pour s'aligner sur les composantes.
- **Prérequis** : 72 ; Mathématiques 13, 14, 16.
- **Examens et cours visés** : SRM 5 (ISLR 12.2) ; PA 3 ; Laval STT-2200.
- **État** : prévue.

### 163. Valeurs manquantes et complétion de matrice

- **Compétence visée** : compléter une matrice de données incomplète par une approximation de rang faible, et dire quand cette méthode est légitime.
- **Notions et formules** : matrice X avec cases manquantes ; approximation de rang M par la décomposition en valeurs singulières ; problème min Σ (xᵢⱼ − Σₘ aᵢₘ × bⱼₘ)² sur les cases observées ; algorithme itératif de l'ISLR 12.3 (remplir, décomposer, remplacer, recommencer) ; lien avec l'ACP ; systèmes de recommandation ; mécanismes de données manquantes (renvoi vidéo 88).
- **Démonstrations à écrire** : à chaque itération, l'erreur sur les cases observées ne peut pas augmenter.
- **Animation vectorielle** : une grille aux cases vides se remplit par passages successifs, les valeurs se stabilisent ; la matrice se décompose en produit de deux matrices minces.
- **Prérequis** : 73 ; Mathématiques 14.
- **Examens et cours visés** : MAS-II C (ISLR ch. 12).
- **État** : prévue.

### 74. Analyse des correspondances et données de composition

- **Compétence visée** : représenter un tableau de contingence par une analyse des correspondances, et analyser des parts qui somment à 100 %.
- **Notions et formules** : profils lignes et colonnes ; distance du khi-deux ; inertie totale = χ² ÷ n ; AFC comme ACP pondérée des profils ; ACM pour plusieurs variables qualitatives ; proximité des modalités ; données de composition, contrainte de somme et corrélations faussées ; log-ratios additifs et centrés.
- **Démonstrations à écrire** : l'inertie totale de l'AFC est égale au χ² divisé par n.
- **Animation vectorielle** : les profils d'un tableau deviennent des points d'un triangle, puis se projettent sur le plan factoriel ; une composition se déplace dans le simplexe.
- **Prérequis** : 73, 45.
- **Examens et cours visés** : Laval STT-2200 ; Montréal STT 6515.
- **État** : prévue.

### 75. Classification : k-moyennes, classification hiérarchique et analyse discriminante

- **Compétence visée** : dérouler les k-moyennes et une classification hiérarchique, choisir le nombre de groupes, et classer par analyse discriminante.
- **Notions et formules** : algorithme des k-moyennes et inertie intra-classe ; dendrogramme ; ajout du contrôle : liaisons complète, moyenne, simple et par centroïde, dissimilarité par corrélation, standardisation, choix du nombre de groupes par le coude, la silhouette et la statistique d'écart, sensibilité des k-moyennes au départ ; classification supervisée ; analyse discriminante linéaire et règle de Bayes ; comparaison avec la régression logistique ; matrice de confusion.
- **Démonstrations à écrire** : chaque étape des k-moyennes fait baisser l'inertie intra-classe ; la frontière de l'analyse discriminante linéaire est linéaire en x quand les covariances sont égales.
- **Animation vectorielle** : les centres se déplacent et les points changent de couleur à chaque itération ; le dendrogramme se construit par fusions successives et se coupe à une hauteur.
- **Prérequis** : 73, 57.
- **Examens et cours visés** : SRM 5c-5d (ISLR 12.4) ; PA 3c ; MAS-II C (ISLR 4.4.2) ; Waterloo STAT 441.
- **État** : prévue.

### 76. Copules et données fonctionnelles

- **Compétence visée** : séparer une loi jointe en marginales et copule, et analyser des courbes comme observations.
- **Notions et formules** : théorème de Sklar F(x, y) = C(F_X(x), F_Y(y)) ; copules gaussienne, de Student, de Clayton, de Gumbel ; tau de Kendall et dépendance de queue ; pourquoi la copule gaussienne sous-estime les crises simultanées ; données fonctionnelles, lissage des courbes, courbe moyenne, ACP fonctionnelle et modes de variation.
- **Démonstrations à écrire** : les pseudo-observations F_X(X) et F_Y(Y) suivent des lois uniformes (transformation intégrale).
- **Animation vectorielle** : un nuage à marginales quelconques se transforme en nuage dans le carré unité ; les coins de queue s'allument selon la copule.
- **Prérequis** : 72, 64 ; Probabilités 14.
- **Examens et cours visés** : cursus universitaire ; Actuariel (agrégation des risques).
- **État** : prévue.

### 77. Séries temporelles : tendance, saisonnalité, autocorrélation et lissage exponentiel

- **Compétence visée** : décomposer une série, mesurer son autocorrélation, juger sa stationnarité et la prévoir par lissage exponentiel.
- **Notions et formules** : tendance, saison, bruit ; modèle additif ou multiplicatif ; autocorrélation empirique rₖ et corrélogramme ; bruit blanc et bandes ± 2 ÷ √n ; stationnarité ; marche aléatoire ; lissage exponentiel simple ℓₜ = α × yₜ + (1 − α) × ℓₜ₋₁ ; extensions de Holt et de Holt-Winters (première approche).
- **Démonstrations à écrire** : le lissage exponentiel comme moyenne pondérée à poids géométriques α × (1 − α)ᵏ.
- **Animation vectorielle** : une série se sépare en trois couches qui se superposent ; les barres du corrélogramme se dressent décalage par décalage.
- **Prérequis** : 15, 53.
- **Examens et cours visés** : SRM 3 ; MAS-II D (Cowpertwait et Metcalfe ch. 1-3) ; Laval STT-4630.
- **État** : prévue.

### 78. Modèles ARIMA et prévision

- **Compétence visée** : identifier, estimer et utiliser un modèle ARMA ou ARIMA pour prévoir avec un intervalle, et évaluer honnêtement la prévision.
- **Notions et formules** : AR(p), MA(q), ARMA(p, q) ; conditions de stationnarité et d'inversibilité ; différenciation et ARIMA(p, d, q) ; corrélogrammes simple et partiel pour l'identification ; AIC ; prévision et intervalle qui s'élargit avec l'horizon ; aperçu SARIMA ; évaluation par fenêtres glissantes, prévision naïve de référence, MAE, RMSE, MAPE, calibration des intervalles.
- **Démonstrations à écrire** : autocorrélation d'un AR(1), ρₖ = φᵏ ; variance de l'erreur de prévision d'un AR(1) à l'horizon h.
- **Animation vectorielle** : la série observée, puis le cône de prévision qui s'ouvre au fil de l'horizon.
- **Prérequis** : 77.
- **Examens et cours visés** : SRM 3 ; MAS-II D (ch. 4-7.3) ; Laval STT-4630 ; Waterloo STAT 443.
- **État** : prévue.

### 164. Saisonnalité harmonique, Holt-Winters et régression à erreurs autocorrélées

- **Compétence visée** : modéliser une saisonnalité par des termes harmoniques ou par Holt-Winters, et estimer une régression dont les erreurs sont autocorrélées.
- **Notions et formules** : décomposition additive et multiplicative ; régression saisonnière à indicatrices ; termes harmoniques sin(2π × k × t ÷ s) et cos(2π × k × t ÷ s), choix du nombre d'harmoniques par l'AIC ; Holt-Winters additif et multiplicatif (niveau, tendance, saison, paramètres α, β, γ) ; corrélogramme des résidus et bruit blanc ; régression à erreurs AR(1) par moindres carrés généralisés (vidéo 103).
- **Démonstrations à écrire** : A × cos(ω × t − φ) = A × cos φ × cos(ω × t) + A × sin φ × sin(ω × t), d'où une régression linéaire sur un sinus et un cosinus.
- **Animation vectorielle** : sinus et cosinus de fréquences 1, 2, 3 s'additionnent et dessinent peu à peu le motif saisonnier ; les trois équations de Holt-Winters mettent à jour leurs courbes à chaque période.
- **Prérequis** : 77, 78, 103 ; rappel de trigonométrie dans la vidéo.
- **Examens et cours visés** : MAS-II D (Cowpertwait et Metcalfe ch. 1-5) ; SRM 3 ; Waterloo STAT 443.
- **État** : prévue.

### 114. Séries saisonnières SARIMA et tests de racine unitaire

- **Compétence visée** : modéliser une série saisonnière par un SARIMA et tester la présence d'une racine unitaire.
- **Notions et formules** : différence saisonnière (1 − Bˢ) ; SARIMA(p, d, q)(P, D, Q)ₛ ; identification sur les corrélogrammes aux décalages saisonniers ; racine unitaire ; tests de Dickey-Fuller et Dickey-Fuller augmenté, test KPSS ; tendance déterministe et stochastique.
- **Démonstrations à écrire** : la variance d'une marche aléatoire t × σ² croît avec le temps ; pourquoi la statistique de Dickey-Fuller ne suit pas une loi de Student.
- **Animation vectorielle** : une série saisonnière se différencie au décalage s et sa saisonnalité disparaît sous les yeux.
- **Prérequis** : 78, 164.
- **Examens et cours visés** : SRM 3 ; MAS-II D ; Laval STT-4630.
- **État** : prévue.

### 115. Volatilité : modèles ARCH et GARCH

- **Compétence visée** : modéliser une variance qui change avec le temps par un ARCH ou un GARCH et prévoir la volatilité.
- **Notions et formules** : regroupement de la volatilité ; rendements et carrés des rendements ; ARCH(1) σₜ² = α₀ + α₁ × εₜ₋₁² ; GARCH(1, 1) σₜ² = ω + α × εₜ₋₁² + β × σₜ₋₁² ; condition α + β < 1 et variance de long terme ω ÷ (1 − α − β) ; estimation par maximum de vraisemblance ; prévision de volatilité.
- **Démonstrations à écrire** : variance inconditionnelle d'un GARCH(1, 1) par l'espérance totale.
- **Animation vectorielle** : une série de rendements calme puis agitée, et la bande de volatilité conditionnelle qui respire avec elle.
- **Prérequis** : 114.
- **Examens et cours visés** : SRM 3 (ARCH) ; cursus universitaire.
- **État** : prévue.

### 116. Séries multivariées : modèles VAR et cointégration

- **Compétence visée** : modéliser plusieurs séries ensemble par un VAR, tester la causalité de Granger et reconnaître une cointégration.
- **Notions et formules** : VAR(p) yₜ = c + A₁ × yₜ₋₁ + … + Aₚ × yₜ₋ₚ + εₜ ; choix de p par critère ; causalité de Granger ; fonctions de réponse impulsionnelle ; cointégration, modèle à correction d'erreur ; test d'Engle-Granger, idée du test de Johansen.
- **Démonstrations à écrire** : une combinaison stationnaire de deux marches aléatoires liées (exemple construit).
- **Animation vectorielle** : deux séries qui errent mais restent attachées par un ressort ; un choc se propage d'une série à l'autre.
- **Prérequis** : 115, 101.
- **Examens et cours visés** : cursus universitaire ; Waterloo STAT 443.
- **État** : prévue.

### 79. Analyse spectrale, filtre de Kalman et krigeage

- **Compétence visée** : lire un périodogramme, faire une étape du filtre de Kalman et interpoler des données spatiales par krigeage.
- **Notions et formules** : décomposition en oscillations, fréquences ; périodogramme et vrai cycle contre pic dû au hasard ; modèle espace-état, équation d'état et équation de mesure ; filtre de Kalman, prédiction et mise à jour, gain ; indice de Moran ; variogramme ; krigeage comme interpolation pondérée avec variance ; problème de l'unité spatiale modifiable.
- **Démonstrations à écrire** : une étape de mise à jour de Kalman en dimension 1, x̂ = x̂⁻ + K × (y − x̂⁻) avec K = P⁻ ÷ (P⁻ + R).
- **Animation vectorielle** : la cloche de prédiction et la cloche de mesure se combinent en une cloche plus étroite ; un variogramme se trace nuage par nuage.
- **Prérequis** : 78, 164.
- **Examens et cours visés** : Laval STT-4630 ; Waterloo STAT 436 et 443.
- **État** : prévue.

### 80. Analyse de survie : censure et estimateur de Kaplan-Meier

- **Compétence visée** : traiter des durées censurées, calculer pas à pas un estimateur de Kaplan-Meier et comparer deux courbes.
- **Notions et formules** : censure à droite, à gauche, troncature ; biais quand on ignore les censures ; fonction de survie S(t) ; Ŝ(t) = Π (1 − dⱼ ÷ nⱼ) sur les temps d'événement ; médiane de survie ; ajout du contrôle : test du log-rang, déjà au catalogue (S15.02), nommé à l'écran et dans la description.
- **Démonstrations à écrire** : Kaplan-Meier comme produit de probabilités conditionnelles de survivre à chaque temps d'événement.
- **Animation vectorielle** : des lignes de vie s'arrêtent (événement) ou se terminent par une croix (censure) ; la courbe en escalier descend à chaque événement.
- **Prérequis** : 39 ; Probabilités 25.
- **Examens et cours visés** : MAS-I B (censure) ; Waterloo STAT 437 ; Actuariel 47.
- **État** : prévue.

### 81. Modèle de Cox, lois de survie et risques concurrents

- **Compétence visée** : interpréter un modèle de Cox et vérifier ses hypothèses, modéliser une durée par une loi paramétrique et traiter les risques concurrents.
- **Notions et formules** : risque instantané h(t) = f(t) ÷ S(t) ; h(t | x) = h₀(t) × e^(xᵀ × β) ; rapport de risques ; risques proportionnels et leur vérification (résidus de Schoenfeld, courbes log-log) ; vraisemblance partielle ; lois exponentielle et de Weibull ; médiane de survie ; risques concurrents et fonction d'incidence cumulée.
- **Démonstrations à écrire** : S(t) = exp(−∫₀ᵗ h(u) du) ; pourquoi 1 − Kaplan-Meier surestime l'incidence d'une cause en présence de risques concurrents.
- **Animation vectorielle** : deux courbes de risque parallèles en échelle logarithmique ; l'incidence cumulée se partage en couches selon les causes.
- **Prérequis** : 80.
- **Examens et cours visés** : MAS-I A et B (survie et taux de hasard) ; Waterloo STAT 437.
- **État** : prévue.

### 165. Survie, compléments : Nelson-Aalen, Greenwood, troncature à gauche, censure par intervalle et modèles à temps de vie accéléré

- **Compétence visée** : estimer un risque cumulé et la variance de Kaplan-Meier, traiter troncature et censure par intervalle, et interpréter un modèle à temps de vie accéléré.
- **Notions et formules** : estimateur de Nelson-Aalen Ĥ(t) = Σ dⱼ ÷ nⱼ ; formule de Greenwood Var(Ŝ(t)) = Ŝ(t)² × Σ dⱼ ÷ (nⱼ × (nⱼ − dⱼ)) ; ensemble à risque sous troncature à gauche ; censure par intervalle et vraisemblance S(a) − S(b) ; modèle à temps de vie accéléré ln T = xᵀ × β + σ × W (Weibull, log-normal, log-logistique), facteur d'accélération e^β ; Weibull à la fois risques proportionnels et temps accéléré.
- **Démonstrations à écrire** : Greenwood par la méthode delta appliquée à ln Ŝ(t) ; la Weibull vérifie les deux formes de modèle.
- **Animation vectorielle** : les lignes de vie tronquées entrent tard dans l'ensemble à risque ; l'échelle du temps s'étire d'un facteur e^β.
- **Prérequis** : 80, 81 ; Actuariel 47.
- **Examens et cours visés** : Waterloo STAT 437 ; MAS-I B9 ; Actuariel (données tronquées et censurées).
- **État** : prévue.

### 82. Expliquer ou prédire : compromis biais-variance et évaluation d'un classifieur

- **Compétence visée** : décomposer l'erreur de prédiction et évaluer un classifieur par les bonnes mesures.
- **Notions et formules** : description, prédiction, explication causale ; E((y − f̂(x))²) = biais² + variance + bruit ; complexité et surajustement ; matrice de confusion ; exactitude, précision, rappel, score F1 ; courbe ROC et AUC ; seuil de décision ; lien avec les faux positifs (Probabilités 5).
- **Démonstrations à écrire** : la décomposition biais-variance, en ajoutant et en retirant E(f̂(x)).
- **Animation vectorielle** : un seuil glisse sur deux densités de scores et trace la courbe ROC point par point.
- **Prérequis** : 63, 57.
- **Examens et cours visés** : SRM 1 (ISLR ch. 2) ; MAS-II C (ISLR 2.2, 4.4.2) ; Waterloo STAT 441.
- **État** : prévue.

### 166. Mesurer le pouvoir prédictif d'un modèle de tarification : lift, double lift, courbe de Lorenz et indice de Gini

- **Compétence visée** : comparer des modèles de tarification par leur pouvoir de segmentation avec les graphiques et indices demandés à MAS-II.
- **Notions et formules** : tri des contrats par prime prédite, regroupement en quantiles ; graphique de lift simple (sinistralité observée et prédite par quantile) ; ratio de pertes par décile ; double lift selon le rapport des primes de deux modèles ; courbe de Lorenz (part cumulée des expositions et des pertes) ; indice de Gini = 2 × aire entre la diagonale et la courbe ; rappel ROC et AUC ; renvoi à Actuariel 52.
- **Démonstrations à écrire** : calcul de l'indice de Gini par la méthode des trapèzes, colonne par colonne.
- **Animation vectorielle** : les contrats se trient, la courbe de Lorenz se trace pas à pas sous la diagonale et l'aire entre les deux se remplit.
- **Prérequis** : 58, 82 ; Actuariel 52.
- **Examens et cours visés** : MAS-II C3, C10 et C11 (monographie GLM n° 5 de la CAS, ch. 7 ; Salis, « Measures of Predictive Accuracy », 2025).
- **État** : prévue.

### 83. Régularisation ridge et lasso, haute dimension

- **Compétence visée** : régulariser une régression par ridge, lasso ou elastic net, choisir la pénalité et dire les limites de l'inférence après sélection.
- **Notions et formules** : ridge : min SCR + λ × Σ βⱼ², solution (Xᵀ × X + λ × I)⁻¹ × Xᵀ × y ; lasso : min SCR + λ × Σ |βⱼ| ; elastic net ; standardisation ; chemin de régularisation ; λ par validation croisée ; lasso et variables corrélées ; validation croisée imbriquée ; p-values après sélection trop optimistes ; utile pour prédire ou causal.
- **Démonstrations à écrire** : la solution ridge par dérivée matricielle ; pourquoi le coin du losange du lasso met des coefficients à zéro.
- **Animation vectorielle** : les ellipses de la SCR grandissent jusqu'à toucher le disque (ridge) ou le losange (lasso) ; les chemins des coefficients se tracent quand λ diminue.
- **Prérequis** : 101, 63, 82.
- **Examens et cours visés** : SRM 2 (ISLR 6.2) ; PA 4 (hyperparamètres de régularisation) ; MAS-II C.
- **État** : prévue.

### 167. Régression sur composantes principales et moindres carrés partiels

- **Compétence visée** : réduire la dimension avant une régression par composantes principales ou par moindres carrés partiels, et choisir le nombre de directions.
- **Notions et formules** : régression sur les M premières composantes Z₁, …, Z_M ; coefficients induits β = Σ θₘ × φₘ ; choix de M par validation croisée ; PCR et ridge (rétrécissement des directions de faible variance) ; moindres carrés partiels : première direction de poids proportionnels à la covariance avec y, puis orthogonalisation ; standardisation ; limites (directions non supervisées pour la PCR).
- **Démonstrations à écrire** : avec M = p composantes, la PCR redonne les moindres carrés ordinaires.
- **Animation vectorielle** : le nuage des prédicteurs, la première composante, puis la première direction des moindres carrés partiels qui s'incline vers y.
- **Prérequis** : 73, 83.
- **Examens et cours visés** : SRM 2 (ISLR 6.3) ; MAS-II C.
- **État** : prévue.

### 84. Arbres de décision, forêts aléatoires et boosting

- **Compétence visée** : construire et élaguer un arbre, puis améliorer la prédiction par bagging, forêts aléatoires et boosting.
- **Notions et formules** : partitions binaires récursives ; critères SCR, indice de Gini et entropie ; élagage par complexité-coût ; bagging, erreur hors sac ; forêt aléatoire avec m ≈ √p variables par nœud ; boosting : arbres successifs sur les résidus, taux d'apprentissage, nombre d'étapes, profondeur ; comparaison forêts et boosting.
- **Démonstrations à écrire** : variance d'une moyenne de B arbres corrélés ρ × σ² + (1 − ρ) × σ² ÷ B, qui explique l'intérêt des forêts.
- **Animation vectorielle** : le plan se découpe en rectangles à chaque division, l'arbre pousse en parallèle ; le boosting ajoute une petite correction par étape.
- **Prérequis** : 82, 63.
- **Examens et cours visés** : SRM 4 (ISLR 8.1-8.2) ; PA 5 ; MAS-II C (ISLR ch. 8) ; Waterloo STAT 441.
- **État** : prévue.

### 168. Arbres bayésiens additifs (BART) et importance des variables

- **Compétence visée** : expliquer et utiliser un modèle BART, et mesurer l'importance des variables d'un ensemble d'arbres.
- **Notions et formules** : f̂(x) = Σₖ f̂ₖ(x) sur K arbres ; à chaque itération, chaque arbre est perturbé (ajouter ou retirer une branche, changer les feuilles) pour s'ajuster au résidu partiel ; période de chauffe et moyenne des itérations suivantes ; régularisation par petits arbres ; comparaison avec bagging, forêts et boosting ; importance par baisse d'impureté et par permutation ; graphique de dépendance partielle.
- **Démonstrations à écrire** : le résidu partiel rᵢ = yᵢ − Σ_{k′ ≠ k} f̂ₖ′(xᵢ) sur lequel l'arbre k est mis à jour.
- **Animation vectorielle** : K petits arbres côte à côte, l'un d'eux se modifie à chaque itération et la courbe de prédiction se met à jour.
- **Prérequis** : 84.
- **Examens et cours visés** : MAS-II C (ISLR 8.2.4 ; exclu de SRM).
- **État** : prévue.

### 119. k plus proches voisins et machines à vecteurs de support

- **Compétence visée** : classer par les k plus proches voisins et par une machine à vecteurs de support, et régler leurs paramètres.
- **Notions et formules** : k plus proches voisins, choix de k, fléau de la dimension ; classifieur à marge maximale ; classifieur à vecteurs de support et paramètre C ; noyaux polynomial et radial ; vecteurs de support ; plus de deux classes.
- **Démonstrations à écrire** : distance d'un point à un hyperplan |βᵀ × x + β₀| ÷ ‖β‖, d'où la marge.
- **Animation vectorielle** : la frontière des k plus proches voisins se lisse quand k grandit ; la bande de marge s'élargit jusqu'à toucher les vecteurs de support.
- **Prérequis** : 84, 75.
- **Examens et cours visés** : Waterloo STAT 441 ; MAS-II C (ISLR ch. 2 et 9 en lecture complémentaire).
- **État** : prévue.

### 85. Réseaux de neurones et prédiction conforme

- **Compétence visée** : décrire un réseau à une couche cachée comme une régression non linéaire, et construire un intervalle de prédiction conforme.
- **Notions et formules** : ce qui relève de la statistique et ce qui relève d'ailleurs ; réseau à une couche cachée, activations, estimation par descente de gradient ; régularisation et validation ; prédiction conforme : résidus de calibration, quantile ⌈(n + 1) × (1 − α)⌉ ÷ n, garantie de couverture sous échangeabilité, couverture marginale et non conditionnelle.
- **Démonstrations à écrire** : la garantie de couverture conforme par le rang du nouveau résidu parmi n + 1 résidus échangeables.
- **Animation vectorielle** : le réseau se dessine neurone par neurone ; une bande conforme de largeur constante se pose autour des prédictions.
- **Prérequis** : 82, 83.
- **Examens et cours visés** : MAS-II C (ISLR ch. 10) ; cursus universitaire.
- **État** : prévue.

### 86. Information de Fisher, méthode delta et trois grands tests

- **Compétence visée** : calculer l'information de Fisher et la borne de Cramér-Rao, approcher la variance d'une transformation et comparer les tests de Wald, du rapport de vraisemblance et du score.
- **Notions et formules** : I(θ) = −E(ℓ″(θ)) = E(ℓ′(θ)²) ; borne de Cramér-Rao Var(θ̂) ≥ 1 ÷ (n × I(θ)) ; méthode delta Var(g(θ̂)) ≈ g′(θ)² × Var(θ̂) ; test de Wald, rapport de vraisemblance −2 × ln Λ, test du score ; lecture géométrique sur la courbe de log-vraisemblance ; quand ils divergent.
- **Démonstrations à écrire** : borne de Cramér-Rao par l'inégalité de Cauchy-Schwarz ; méthode delta par Taylor d'ordre 1 (vidéo 31) ; information de la binomiale n ÷ (p × (1 − p)).
- **Animation vectorielle** : sur la courbe de log-vraisemblance, l'écart horizontal (Wald), vertical (rapport) et la pente au point de H₀ (score) se tracent ensemble.
- **Prérequis** : 39, 31 ; Probabilités 29.
- **Examens et cours visés** : MAS-I B ; VEE statistique mathématique ; Waterloo STAT 330 et 450 ; Laval STT-2000.
- **État** : prévue.

### 87. Exhaustivité, Rao-Blackwell et lemme de Neyman-Pearson

- **Compétence visée** : reconnaître une statistique exhaustive, améliorer un estimateur par Rao-Blackwell et construire le test le plus puissant entre deux hypothèses simples.
- **Notions et formules** : statistique exhaustive et critère de factorisation f(x ; θ) = g(T(x) ; θ) × h(x) ; nombre de succès exhaustif pour p ; théorème de Rao-Blackwell θ̃ = E(θ̂ | T) ; lemme de Neyman-Pearson : rejeter quand L(θ₁) ÷ L(θ₀) > k ; puissance du test ; tests uniformément plus puissants pour des familles à rapport de vraisemblance monotone.
- **Démonstrations à écrire** : factorisation pour la Bernoulli ; Var(E(θ̂ | T)) ≤ Var(θ̂) par la variance totale ; lemme de Neyman-Pearson.
- **Animation vectorielle** : les échantillons de même somme se regroupent en une seule classe ; la région de rejet se remplit par ordre décroissant du rapport de vraisemblance.
- **Prérequis** : 86 ; Probabilités 13, 18.
- **Examens et cours visés** : MAS-I B (statistique exhaustive) ; VEE statistique mathématique ; Waterloo STAT 330 et 450.
- **État** : prévue.

### 98. Familles exponentielles, complétude et estimateur sans biais de variance minimale

- **Compétence visée** : écrire une loi sous forme de famille exponentielle, utiliser la complétude et obtenir l'estimateur sans biais de variance minimale.
- **Notions et formules** : famille exponentielle f(x ; θ) = h(x) × exp(η(θ) × T(x) − A(θ)) ; statistique exhaustive naturelle ; complétude ; théorème de Lehmann-Scheffé ; estimateur sans biais de variance minimale ; exemples Poisson, normale, exponentielle ; e^(−λ) estimé sans biais.
- **Démonstrations à écrire** : Lehmann-Scheffé à partir de Rao-Blackwell et de la complétude ; estimateur sans biais de variance minimale de e^(−λ), ((n − 1) ÷ n)^T.
- **Animation vectorielle** : les lois usuelles se rangent dans un même moule h(x) × exp(η × T − A), chaque pièce s'allumant.
- **Prérequis** : 87.
- **Examens et cours visés** : Waterloo STAT 330 et 450 ; Laval STT-2000.
- **État** : prévue.

### 99. Théorie asymptotique du maximum de vraisemblance : convergence, normalité et intervalles de Wald

- **Compétence visée** : énoncer et utiliser la normalité asymptotique de l'estimateur du maximum de vraisemblance pour construire des intervalles de Wald.
- **Notions et formules** : conditions de régularité ; convergence de θ̂ ; √n × (θ̂ − θ) converge en loi vers N(0 ; I(θ)⁻¹) ; information observée ; intervalles de Wald et de vraisemblance profilée ; cas multiparamètre et matrice d'information ; loi limite du rapport de vraisemblance (théorème de Wilks).
- **Démonstrations à écrire** : normalité asymptotique par Taylor de ℓ′ autour de θ, théorème central limite et Slutsky (renvoi Probabilités 29).
- **Animation vectorielle** : la log-vraisemblance se rapproche d'une parabole quand n grandit, et l'histogramme des θ̂ simulés d'une cloche.
- **Prérequis** : 98, 86 ; Probabilités 29.
- **Examens et cours visés** : Waterloo STAT 330 ; VEE statistique mathématique ; Montréal STT 6300 (en introduction).
- **État** : prévue.

### 100. Théorie de la décision statistique : perte, risque, minimax et règle de Bayes

- **Compétence visée** : comparer des règles de décision par leur fonction de risque, et trouver une règle de Bayes ou minimax.
- **Notions et formules** : fonction de perte (quadratique, absolue, 0-1) ; risque R(θ, δ) = E(L(θ, δ(X))) ; admissibilité ; risque de Bayes et règle de Bayes (moyenne a posteriori pour la perte quadratique, médiane pour la perte absolue) ; règle minimax ; exemple de Stein (idée).
- **Démonstrations à écrire** : la moyenne a posteriori minimise la perte quadratique espérée a posteriori.
- **Animation vectorielle** : les courbes de risque de plusieurs estimateurs en fonction de θ se croisent ; le plafond minimax se pose.
- **Prérequis** : 99, 70.
- **Examens et cours visés** : Waterloo STAT 450 ; cursus universitaire.
- **État** : prévue.

### 88. Données manquantes : imputation multiple et algorithme EM

- **Compétence visée** : identifier le mécanisme de données manquantes, imputer de façon multiple et estimer par l'algorithme EM.
- **Notions et formules** : données manquantes complètement au hasard, au hasard, non au hasard ; biais des cas complets ; imputation simple qui sous-estime l'incertitude ; imputation multiple et règles de Rubin (variance totale = moyenne intra + (1 + 1 ÷ m) × variance inter) ; algorithme EM, étape E et étape M ; mélange de deux lois ; convergence vers un maximum local.
- **Démonstrations à écrire** : l'algorithme EM ne fait jamais baisser la vraisemblance (inégalité de Jensen, renvoi Probabilités 28).
- **Animation vectorielle** : les points d'un mélange changent de couleur graduellement à chaque étape E, les deux cloches se déplacent à chaque étape M.
- **Prérequis** : 39, 3 ; Probabilités 28.
- **Examens et cours visés** : MAS-I B (données manquantes) ; Waterloo STAT 440.
- **État** : prévue.

### 89. Théorie des valeurs extrêmes

- **Compétence visée** : modéliser les maxima et les dépassements de seuil, et calculer une période et un niveau de retour.
- **Notions et formules** : maxima par blocs et loi des valeurs extrêmes généralisée (Fisher-Tippett-Gnedenko) ; dépassements de seuil et loi de Pareto généralisée (Pickands-Balkema-de Haan) ; paramètre de forme et queue ; période de retour ; P(au moins un événement centennal en n ans) = 1 − 0,99ⁿ ; niveau de retour et son intervalle ; limites de l'extrapolation.
- **Démonstrations à écrire** : loi du maximum de n variables indépendantes F(x)ⁿ, et renormalisation vers la loi de Gumbel pour l'exponentielle.
- **Animation vectorielle** : la loi du maximum glisse vers la droite quand n grandit, puis se fige après renormalisation.
- **Prérequis** : 39 ; Probabilités 17.
- **Examens et cours visés** : cursus universitaire ; Actuariel (réassurance et risques extrêmes).
- **État** : prévue.

### 90. Réseaux profonds, réseaux convolutifs et descente de gradient stochastique

- **Compétence visée** : décrire un réseau profond et son apprentissage par rétropropagation et descente de gradient stochastique, et expliquer la convolution.
- **Notions et formules** : couche = combinaison linéaire puis activation (ReLU, sigmoïde) ; nombre de paramètres ; rétropropagation par la dérivation en chaîne ; descente de gradient θ ← θ − η × ∇ℓ(θ) ; taux d'apprentissage ; gradient sur petit lot comme estimation bruitée ; filtre de convolution, poids partagés, mise en commun ; nombre de paramètres d'une couche convolutive et d'une couche dense.
- **Démonstrations à écrire** : un pas de rétropropagation sur un réseau à deux couches, dérivée par dérivée.
- **Animation vectorielle** : un point descend la surface de perte en zigzag ; un filtre 3 × 3 glisse sur une image et allume la carte de caractéristiques.
- **Prérequis** : 85 ; Mathématiques 10, 16.
- **Examens et cours visés** : MAS-II C (ISLR ch. 10) ; Laval GLO-4030.
- **État** : prévue.

### 169. Réseaux récurrents, classification de documents et double descente

- **Compétence visée** : représenter un texte pour le classer, décrire un réseau récurrent pour des séquences, et expliquer la double descente.
- **Notions et formules** : sac de mots et plongements ; classification de documents ; réseau récurrent Aₗ = g(W × Xₗ + U × Aₗ₋₁ + b), poids partagés le long de la séquence ; prévoir une série avec un réseau récurrent face à un modèle AR ; quand l'apprentissage profond vaut l'effort ; interpolation (erreur d'entraînement nulle) et double descente de l'erreur de test ; lien avec le compromis biais-variance.
- **Démonstrations à écrire** : déroulement d'un réseau récurrent sur trois pas, avec le nombre de paramètres indépendant de la longueur de la séquence.
- **Animation vectorielle** : la cellule récurrente se déroule le long d'une phrase ; la courbe d'erreur de test monte, culmine au seuil d'interpolation, puis redescend.
- **Prérequis** : 78, 90.
- **Examens et cours visés** : MAS-II C (ISLR ch. 10).
- **État** : prévue.

### 91. Modèles de langue et modèles génératifs

- **Compétence visée** : expliquer comment un modèle de langue calcule la probabilité du mot suivant, et ce que fait un modèle génératif.
- **Notions et formules** : tokens et plongements ; modèle de langue comme loi sur le token suivant ; softmax pᵢ = e^(zᵢ) ÷ Σ e^(zⱼ) ; attention comme combinaison pondérée, principe des Transformers ; hallucination ; génération comme tirage dans une loi apprise ; température ; ressemblance et exactitude ; biais des données, mémorisation, évaluation.
- **Démonstrations à écrire** : effet de la température T sur la softmax, e^(zᵢ ÷ T) ÷ Σ e^(zⱼ ÷ T), quand T tend vers 0 ou vers l'infini.
- **Animation vectorielle** : les barres de probabilité du mot suivant s'aplatissent ou se concentrent quand la température change ; les poids d'attention relient les mots d'une phrase.
- **Prérequis** : 90.
- **Examens et cours visés** : Laval IFT-4022 (en introduction) ; cursus universitaire.
- **État** : prévue.

### 92. Modèles en production, complexité, droit et éthique

- **Compétence visée** : surveiller un modèle déployé, chiffrer la complexité d'un calcul et poser les questions d'exactitude, d'équité et de légalité.
- **Notions et formules** : dérive des données et dérive du concept ; surveillance mensuelle des entrées et du taux d'erreur ; nombre de sous-ensembles 2ᵖ ; temps en n, n², 2ⁿ ; exactitude, équité, légalité ; valeur prédictive positive, taux de faux positifs et de faux négatifs ; impossibilité d'égaliser les trois quand les taux de base diffèrent (Chouldechova, 2017), résultat sous conditions ; cadres juridiques (protection des données, réglementation européenne de l'IA), sans avis juridique.
- **Démonstrations à écrire** : relation entre valeur prédictive positive, prévalence et taux d'erreur, qui montre l'impossibilité.
- **Animation vectorielle** : deux distributions d'entrées se décalent mois après mois ; deux groupes de taux de base différents et leurs matrices de confusion qui ne peuvent s'égaliser.
- **Prérequis** : 82, 90.
- **Examens et cours visés** : ASA (éthique) ; cursus universitaire.
- **État** : prévue.

## Synthèses d'examen et projet de fin de volet

### 122. Problèmes de synthèse type examen SRM

- **Compétence visée** : résoudre en temps limité des questions à choix multiples couvrant tout le programme de SRM.
- **Notions et formules** : révision des cinq thèmes de SRM : bases de l'apprentissage statistique, modèles linéaires (régression, GLM, sélection, régularisation, PCR et PLS), séries temporelles, arbres, apprentissage non supervisé ; lecture de sorties R ; formules de l'ISLR pour l'AIC et le BIC ; gestion du temps (35 questions en 3,5 h).
- **Démonstrations à écrire** : aucune ; résolution commentée de chaque question.
- **Animation vectorielle** : un chronomètre et une grille de réponses ; les éléments clés de chaque solution se tracent.
- **Prérequis** : 48 à 85, 104, 114, 115, 164, 167.
- **Examens et cours visés** : SRM (syllabus de septembre 2026).
- **État** : prévue.

### 123. Problèmes de synthèse type examens MAS-I et MAS-II

- **Compétence visée** : résoudre en temps limité des problèmes couvrant les domaines de MAS-I et MAS-II.
- **Notions et formules** : MAS-I A (renvois Probabilités 39 et Actuariel), B (estimateurs, tests de moyennes et de variances, exhaustivité, maximum de vraisemblance avec censure et troncature, données manquantes), C (modèles linéaires étendus, liens, décalages, diagnostics) ; MAS-II A (crédibilité, Actuariel 41 à 43), B (modèles mixtes), C (apprentissage statistique, lift et Gini, BART, réseaux, complétion de matrice), D (séries temporelles).
- **Démonstrations à écrire** : aucune ; résolution commentée.
- **Animation vectorielle** : carte des domaines qui s'allume au fil des problèmes.
- **Prérequis** : 122, 154, 156, 159 à 161, 163 à 166, 168, 169 ; Probabilités 39 ; Actuariel 43.
- **Examens et cours visés** : MAS-I (grille 2026, version du 29/06/2026) ; MAS-II (grille 2026, session de janvier-février 2027).
- **État** : prévue.

### 170. Préparer l'examen PA : définir le problème, explorer, modéliser et rédiger pour un client

- **Compétence visée** : traiter un cas d'affaires type PA, de la définition du problème à la recommandation écrite, dans le temps imparti.
- **Notions et formules** : les cinq thèmes de PA et leurs poids (définition du problème 10 à 20 %, exploration et visualisation 20 à 30 %, transformations et non supervisé 10 à 20 %, GLM 25 à 35 %, arbres 10 à 20 %) ; analytique descriptive, prédictive, prescriptive ; traduire une question vague ; conception des données (période, échantillonnage, granularité) ; lire des sorties R fournies ; décalages, poids, interactions, régularisation ; élagage, bagging, forêts, boosting ; rédiger pour un public non spécialiste.
- **Démonstrations à écrire** : aucune ; un cas complet rédigé question par question.
- **Animation vectorielle** : le cas se déroule comme un tableau de bord qui se construit thème par thème.
- **Prérequis** : 121, 122, 151, 152.
- **Examens et cours visés** : PA (syllabus d'avril 2026 ; lectures Frees, ISLR, Lander, Healy).
- **État** : prévue.

### 171. Projet type ATPA : un problème d'affaires de bout en bout en R ou en Python, et sa communication

- **Compétence visée** : mener seul un projet d'analyse prédictive sur un problème d'affaires et le communiquer à la direction.
- **Notions et formules** : déroulé de l'épreuve à faire à la maison ; plan de projet ; acquisition, nettoyage et exploration ; plusieurs modèles comparés honnêtement (GLM, arbres, ensembles, non supervisé) ; validation sans fuite ; interprétation ; rapport technique et résumé pour la direction ; code reproductible et documenté.
- **Démonstrations à écrire** : aucune ; projet commenté étape par étape.
- **Animation vectorielle** : le fil du projet se dessine comme une frise, chaque étape renvoyant à sa vidéo du parcours.
- **Prérequis** : 63, 146, 170.
- **Examens et cours visés** : ATPA (objectifs de janvier 2022).
- **État** : prévue.

### 124. Projet de fin de parcours : une étude statistique complète, de la question au rapport

- **Compétence visée** : mener une étude statistique complète, de la question à la communication, en mobilisant les méthodes du volet.
- **Notions et formules** : question de recherche ; plan de collecte ou choix des données ; préparation ; analyse exploratoire ; modèle choisi et justifié ; vérification des hypothèses ; analyse de sensibilité ; rapport et présentation ; reproductibilité.
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : une carte du parcours se rallume étape par étape au fil du projet.
- **Prérequis** : tout le volet baccalauréat.
- **Examens et cours visés** : Laval STT-3300 et STT-3400 ; ASA (pratique statistique).
- **État** : prévue.

# Volet master

Le volet master se regarde après tout le volet baccalauréat. Les vidéos 125 à 131, 139 et 141 dépassent les cours obligatoires des maîtrises québécoises consultées et relèvent plutôt d'un premier cycle de doctorat.

### 125. M-estimateurs et Z-estimateurs : convergence et normalité asymptotique

- **Compétence visée** : établir la convergence et la loi limite d'un estimateur défini par une optimisation ou une équation d'estimation.
- **Notions et formules** : M-estimateur θ̂ = argmax Σ m(Xᵢ ; θ) ; Z-estimateur Σ ψ(Xᵢ ; θ̂) = 0 ; convergence sous identifiabilité et convergence uniforme ; normalité √n × (θ̂ − θ) vers N(0 ; A⁻¹ × B × A⁻ᵀ), avec A = E(ψ′) et B = E(ψ × ψᵀ) ; estimateur sandwich ; exemples : maximum de vraisemblance, médiane, Huber, quasi-vraisemblance.
- **Démonstrations à écrire** : normalité asymptotique d'un Z-estimateur par Taylor de l'équation d'estimation, ligne par ligne.
- **Animation vectorielle** : la fonction d'estimation empirique se rapproche de sa limite et son zéro se resserre autour de θ.
- **Prérequis** : 99, 54 ; Probabilités 29.
- **Examens et cours visés** : Montréal STT 6300 ; Laval STT-7115 ; Waterloo STAT 850.
- **État** : prévue.

### 126. Processus empiriques : théorèmes de Glivenko-Cantelli et de Donsker

- **Compétence visée** : énoncer et utiliser la convergence uniforme de la fonction de répartition empirique et sa limite brownienne.
- **Notions et formules** : processus empirique √n × (Fₙ − F) ; théorème de Glivenko-Cantelli sup |Fₙ(x) − F(x)| → 0 presque sûrement ; inégalité de Dvoretzky-Kiefer-Wolfowitz ; théorème de Donsker et pont brownien ; loi limite de Kolmogorov-Smirnov ; classes de fonctions de Glivenko-Cantelli et de Donsker (idée).
- **Démonstrations à écrire** : Glivenko-Cantelli par une grille finie de quantiles et la loi forte des grands nombres.
- **Animation vectorielle** : l'écart Fₙ − F, grossi par √n, ressemble de plus en plus à une trajectoire de pont brownien.
- **Prérequis** : 125 ; Probabilités 31, 44.
- **Examens et cours visés** : Montréal STT 6300 ; premier cycle de doctorat.
- **État** : prévue.

### 127. Vraisemblance avancée : vraisemblance profilée, conditionnelle et marginale

- **Compétence visée** : éliminer des paramètres de nuisance par vraisemblance profilée, conditionnelle ou marginale.
- **Notions et formules** : paramètre d'intérêt et de nuisance ; vraisemblance profilée L_p(ψ) = sup_λ L(ψ, λ) et intervalle de profil ; biais du profil (exemple de Neyman-Scott) ; vraisemblance conditionnelle sur une statistique exhaustive pour la nuisance ; vraisemblance marginale ; lien avec REML (vidéo 177) et vraisemblance partielle de Cox.
- **Démonstrations à écrire** : l'exemple de Neyman-Scott, où l'estimateur du profil de σ² converge vers σ² ÷ 2.
- **Animation vectorielle** : la surface de vraisemblance en deux paramètres et sa crête, projetée en courbe profilée.
- **Prérequis** : 99, 81.
- **Examens et cours visés** : Laval STT-7115 ; Montréal STT 6700.
- **État** : prévue.

### 172. Pondération inverse de probabilité et équations d'estimation pondérées

- **Compétence visée** : estimer un effet causal ou une moyenne en présence de données manquantes par pondération inverse de probabilité, avec une variance correcte.
- **Notions et formules** : estimateurs IPW de type Horvitz-Thompson et de Hájek pour E(Y(1)) ; poids stabilisés et troncature des poids ; positivité et poids extrêmes ; équations d'estimation pondérées Σ (Rᵢ ÷ πᵢ) × ψ(Yᵢ ; θ) = 0 sous données manquantes au hasard ; variance par sandwich, en tenant compte de l'estimation des poids ; pont vers l'estimateur doublement robuste.
- **Démonstrations à écrire** : sans-biais de l'équation pondérée sous données manquantes au hasard, en conditionnant sur X.
- **Animation vectorielle** : les observations présentes grossissent selon 1 ÷ π jusqu'à reconstituer la population complète.
- **Prérequis** : 117, 111, 125.
- **Examens et cours visés** : Waterloo STAT 438 ; Montréal STT 6510.
- **État** : prévue.

### 128. Inférence semi-paramétrique et estimateurs doublement robustes

- **Compétence visée** : construire un estimateur doublement robuste et en comprendre l'efficacité semi-paramétrique.
- **Notions et formules** : modèle semi-paramétrique ; fonction d'influence ; estimateur augmenté (AIPW) combinant un modèle de résultat et un modèle de propension ; double robustesse ; borne d'efficacité semi-paramétrique (idée) ; estimation ciblée et validation croisée des nuisances (idée).
- **Démonstrations à écrire** : l'AIPW reste sans biais asymptotique si l'un des deux modèles est juste, en écrivant l'erreur comme produit de deux erreurs.
- **Animation vectorielle** : deux leviers (modèle de résultat, modèle de propension) ; casser l'un des deux ne fait pas dévier l'estimation.
- **Prérequis** : 125, 172, 117, 118.
- **Examens et cours visés** : Waterloo STAT 438 ; premier cycle de doctorat.
- **État** : prévue.

### 173. Erreurs de mesure dans les variables explicatives et modèles joints longitudinal-survie

- **Compétence visée** : corriger le biais dû à une variable explicative mal mesurée, et modéliser ensemble un marqueur longitudinal et une durée.
- **Notions et formules** : erreur classique W = X + U et erreur de Berkson ; biais d'atténuation β × λ avec λ = σ²_X ÷ (σ²_X + σ²_U) ; rapport de fiabilité et données de validation ; régression calibrée ; SIMEX (ajouter du bruit puis extrapoler) ; variables instrumentales comme remède ; modèle joint d'un marqueur à effets aléatoires et d'un risque de Cox qui en dépend.
- **Démonstrations à écrire** : la pente de y sur W converge vers β × λ, par Cov(W, Y) ÷ Var(W).
- **Animation vectorielle** : un nuage se brouille horizontalement et la droite s'aplatit ; la courbe SIMEX s'extrapole jusqu'à un bruit nul.
- **Prérequis** : 128, 161, 81.
- **Examens et cours visés** : Waterloo STAT 438.
- **État** : prévue.

### 129. Tests multiples à grande échelle : taux de fausses découvertes de Benjamini-Hochberg

- **Compétence visée** : contrôler le taux de fausses découvertes sur des milliers de tests et en comprendre la garantie.
- **Notions et formules** : taux d'erreur par famille et taux de fausses découvertes FDR = E(V ÷ max(R, 1)) ; procédure de Benjamini-Hochberg et sa garantie FDR ≤ (m₀ ÷ m) × q sous indépendance ; Benjamini-Yekutieli sous dépendance ; estimation de m₀ (Storey) ; valeurs q ; taux local de fausses découvertes et approche empirique de Bayes (idée).
- **Démonstrations à écrire** : garantie de Benjamini-Hochberg sous indépendance, dans la version courte par les p-values uniformes des vraies nulles.
- **Animation vectorielle** : des milliers de p-values triées et la droite i × q ÷ m qui coupe le nuage au dernier point sous elle.
- **Prérequis** : 47, 105.
- **Examens et cours visés** : Montréal STT 6700 ; cursus de maîtrise.
- **État** : prévue.

### 130. Statistique en grande dimension : parcimonie, théorie du lasso et inférence après sélection

- **Compétence visée** : énoncer les garanties du lasso quand p dépasse n, et faire une inférence valide après sélection.
- **Notions et formules** : modèle parcimonieux à s coefficients non nuls ; condition de valeur propre restreinte ; borne d'erreur de prédiction de l'ordre de s × ln p ÷ n ; choix de λ de l'ordre de σ × √(ln p ÷ n) ; cohérence de sélection et condition d'irreprésentabilité ; lasso désbiaisé ; inférence sélective et échantillon divisé.
- **Démonstrations à écrire** : inégalité de base du lasso à partir de sa définition, puis borne avec la concentration des maxima gaussiens (renvoi Probabilités 59).
- **Animation vectorielle** : le cône des directions admissibles, et le chemin du lasso qui sélectionne les bonnes variables quand λ est bien choisi.
- **Prérequis** : 83 ; Probabilités 59.
- **Examens et cours visés** : premier cycle de doctorat ; Waterloo cours de niveau 900.
- **État** : prévue.

### 131. Estimation non paramétrique : vitesses de convergence et optimalité minimax

- **Compétence visée** : calculer la vitesse de convergence d'un estimateur à noyau et montrer qu'aucun estimateur ne fait mieux sur une classe de fonctions.
- **Notions et formules** : biais d'ordre h² et variance d'ordre 1 ÷ (n × h) d'un estimateur à noyau ; fenêtre optimale de l'ordre de n^(−1/5) et EQM intégrée de l'ordre de n^(−4/5) ; classes de Hölder et de Sobolev ; risque minimax ; bornes inférieures (méthode de Le Cam, idée) ; fléau de la dimension n^(−4/(4 + d)).
- **Démonstrations à écrire** : biais et variance de l'estimateur à noyau par Taylor d'ordre 2, puis optimisation de h.
- **Animation vectorielle** : les courbes biais² et variance en fonction de h se croisent, leur somme a un minimum qui recule quand n grandit.
- **Prérequis** : 64, 100.
- **Examens et cours visés** : premier cycle de doctorat.
- **État** : prévue.

### 174. Multivarié classique : analyse canonique des corrélations, positionnement multidimensionnel et analyse discriminante quadratique

- **Compétence visée** : relier deux groupes de variables par l'analyse canonique, représenter des dissimilarités par positionnement multidimensionnel, et classer avec des covariances différentes.
- **Notions et formules** : corrélations canoniques, valeurs propres de Σ₁₁⁻¹ × Σ₁₂ × Σ₂₂⁻¹ × Σ₂₁ ; variables canoniques ; test de Bartlett du nombre de corrélations non nulles ; positionnement multidimensionnel classique (double centrage, valeurs propres) et métrique, stress ; analyse discriminante quadratique, frontière du second degré ; comparaison avec la linéaire.
- **Démonstrations à écrire** : le positionnement classique retrouve exactement des coordonnées euclidiennes par double centrage de la matrice des distances au carré.
- **Animation vectorielle** : une carte se reconstruit à partir d'une simple table de distances entre villes ; la frontière quadratique se courbe autour d'un groupe plus dispersé.
- **Prérequis** : 72, 75, 113.
- **Examens et cours visés** : Montréal STT 6515.
- **État** : prévue.

### 175. Bayésien appliqué : lois a priori, facteur de Bayes, vérification prédictive et diagnostics de Metropolis-Hastings

- **Compétence visée** : choisir une loi a priori défendable, comparer des modèles bayésiens et vérifier un échantillonneur MCMC.
- **Notions et formules** : loi a priori de Jeffreys π(θ) ∝ √I(θ) ; lois faiblement informatives ; analyse de sensibilité ; vraisemblance marginale et facteur de Bayes B₁₀ = p(y | M₁) ÷ p(y | M₀) ; paradoxe de Lindley ; vérification prédictive a posteriori ; Metropolis-Hastings avec proposition asymétrique ; R̂ de Gelman-Rubin et taille d'échantillon effective ; université seulement (bayésien retiré de MAS-II depuis 2023).
- **Démonstrations à écrire** : invariance de la loi de Jeffreys par reparamétrage ; taux d'acceptation de Metropolis-Hastings par l'équilibre détaillé.
- **Animation vectorielle** : plusieurs chaînes partent de points éloignés et se mélangent ; les données répliquées se superposent aux données observées.
- **Prérequis** : 70, 71, 100.
- **Examens et cours visés** : Laval STT-7145 ; Montréal STT 6215.
- **État** : prévue.

### 132. Bayésien avancé : échantillonneur de Gibbs, Monte-Carlo hamiltonien et inférence variationnelle

- **Compétence visée** : simuler un a posteriori multidimensionnel par Gibbs ou Monte-Carlo hamiltonien, et l'approcher par inférence variationnelle.
- **Notions et formules** : lois conditionnelles complètes et échantillonneur de Gibbs ; augmentation de données ; Monte-Carlo hamiltonien, énergie, pas et nombre de sauts ; échantillonneur sans demi-tour (idée) ; inférence variationnelle, borne inférieure de l'évidence, champ moyen ; comparaison des approches.
- **Démonstrations à écrire** : la borne inférieure de l'évidence ln p(y) ≥ E_q(ln p(y, θ)) − E_q(ln q(θ)) par Jensen.
- **Animation vectorielle** : Gibbs avance en escalier parallèle aux axes ; une trajectoire hamiltonienne glisse le long des courbes de niveau.
- **Prérequis** : 175 ; Probabilités 60.
- **Examens et cours visés** : Laval STT-7145 ; Montréal STT 6215 ; université seulement.
- **État** : prévue.

### 133. Bayésien non paramétrique : processus de Dirichlet et processus gaussiens

- **Compétence visée** : utiliser un processus de Dirichlet pour un mélange de taille inconnue et un processus gaussien pour une régression flexible.
- **Notions et formules** : processus de Dirichlet DP(α ; G₀), construction par bâtons cassés, processus du restaurant chinois ; mélange par processus de Dirichlet ; processus gaussien f de moyenne m(x) et de noyau k(x, x′) ; a posteriori gaussien et prévision avec variance ; choix des hyperparamètres par vraisemblance marginale.
- **Démonstrations à écrire** : moyenne et variance a posteriori d'un processus gaussien par conditionnement d'un vecteur gaussien (renvoi Probabilités 32).
- **Animation vectorielle** : un bâton se casse en morceaux de plus en plus petits ; des courbes tirées dans le processus gaussien se resserrent autour des points observés.
- **Prérequis** : 132 ; Probabilités 32.
- **Examens et cours visés** : premier cycle de doctorat.
- **État** : prévue.

### 176. Modèles de mélange : mélanges gaussiens, classes latentes et choix du nombre de composantes

- **Compétence visée** : estimer un mélange gaussien ou un modèle à classes latentes par EM et choisir le nombre de composantes.
- **Notions et formules** : densité f(x) = Σₖ πₖ × φ(x ; μₖ, Σₖ) ; responsabilités de l'étape E ; mises à jour fermées de l'étape M ; non-identifiabilité des étiquettes et vraisemblance non bornée ; modèle à classes latentes pour des réponses catégorielles ; choix de K par BIC ; classification probabiliste et entropie ; lien avec les k-moyennes et le processus de Dirichlet.
- **Démonstrations à écrire** : les formules de l'étape M pour μₖ et πₖ, dérivée par dérivée avec un multiplicateur de Lagrange pour Σ πₖ = 1.
- **Animation vectorielle** : des ellipses se déplacent et se déforment à chaque itération, les points changent graduellement de couleur.
- **Prérequis** : 88, 133.
- **Examens et cours visés** : Montréal STT 6515 ; Waterloo STAT 440.
- **État** : prévue.

### 177. Théorie des modèles linéaires mixtes : ML et REML, équations de Henderson, BLUP et tests à la frontière

- **Compétence visée** : dériver les estimateurs d'un modèle linéaire mixte et la loi des tests de composantes de variance.
- **Notions et formules** : y = X × β + Z × u + ε, V = Z × G × Zᵀ + R ; vraisemblance marginale ; β̂ = (Xᵀ × V⁻¹ × X)⁻¹ × Xᵀ × V⁻¹ × y ; REML comme vraisemblance des contrastes d'erreur ; équations du modèle mixte de Henderson ; BLUP û = G × Zᵀ × V⁻¹ × (y − X × β̂) et EBLUP ; rétrécissement ; test à la frontière et mélange de khi-deux (Self et Liang) ; lien avec la crédibilité de Bühlmann (Actuariel 89).
- **Démonstrations à écrire** : les équations de Henderson par maximisation de la densité conjointe de y et u ; le BLUP d'un modèle à un facteur comme prime de crédibilité.
- **Animation vectorielle** : les blocs des matrices X, Z, G et R s'assemblent en système de Henderson ; les estimations de groupes glissent vers la moyenne selon leur poids.
- **Prérequis** : 161, 101, 127.
- **Examens et cours visés** : Laval STT-7125 ; MAS-II B (approfondissement) ; Actuariel 89.
- **État** : prévue.

### 134. Modèles linéaires généralisés mixtes et modèles hiérarchiques

- **Compétence visée** : estimer un modèle linéaire généralisé à effets aléatoires et interpréter ses coefficients conditionnels et marginaux.
- **Notions et formules** : g(E(y | u)) = X × β + Z × u ; vraisemblance intégrée ; approximation de Laplace et quadrature de Gauss-Hermite ; quasi-vraisemblance pénalisée ; coefficients conditionnels et marginaux (atténuation) ; modèles hiérarchiques à plusieurs niveaux ; comparaison avec les équations d'estimation généralisées.
- **Démonstrations à écrire** : approximation de Laplace d'une intégrale ∫ e^(n × h(u)) du par un développement d'ordre 2 autour du maximum.
- **Animation vectorielle** : des courbes logistiques par groupe et leur moyenne marginale, plus aplatie.
- **Prérequis** : 177, 110, 111.
- **Examens et cours visés** : Laval STT-7125 ; Montréal STT 6516.
- **État** : prévue.

### 135. Graphes causaux : modèles structurels, critère de la porte dérobée et calcul do

- **Compétence visée** : représenter des hypothèses causales par un graphe et décider quelles variables ajuster pour identifier un effet.
- **Notions et formules** : graphe orienté acyclique ; modèle causal structurel ; d-séparation ; fourches, chaînes, collisionneurs et biais de collision ; critère de la porte dérobée et formule d'ajustement P(y | do(x)) = Σ_z P(y | x, z) × P(z) ; critère de la porte d'entrée ; règles du calcul do (idée) ; lien avec les résultats potentiels.
- **Démonstrations à écrire** : formule d'ajustement par la porte dérobée à partir de la factorisation du graphe.
- **Animation vectorielle** : les chemins du graphe s'allument et se bloquent quand on conditionne sur un nœud.
- **Prérequis** : 117, 118.
- **Examens et cours visés** : cursus de maîtrise ; premier cycle de doctorat.
- **État** : prévue.

### 136. Survie avancée : processus de comptage, modèles de fragilité et modèles multi-états

- **Compétence visée** : formuler l'analyse de survie par les processus de comptage, et modéliser hétérogénéité et transitions multiples.
- **Notions et formules** : processus de comptage N(t), intensité et martingale M(t) = N(t) − ∫ Y(s) × h(s) ds ; Nelson-Aalen et Cox dans ce cadre ; résidus de martingale ; modèles de fragilité (gamma) et dépendance ; modèles multi-états, intensités de transition, estimateur d'Aalen-Johansen ; événements récurrents.
- **Démonstrations à écrire** : Nelson-Aalen comme intégrale stochastique et sa variance par la variation prévisible de la martingale.
- **Animation vectorielle** : un diagramme d'états (sain, malade, décédé) dont les flèches s'épaississent selon les intensités.
- **Prérequis** : 165, 81 ; Probabilités 43.
- **Examens et cours visés** : Waterloo STAT 437 (approfondissement) ; Montréal STT 6510 ; Actuariel (modèles multi-états).
- **État** : prévue.

### 137. Séries temporelles avancées : modèles espace-état, mémoire longue et modèles non linéaires

- **Compétence visée** : estimer un modèle espace-état complet, reconnaître une mémoire longue et choisir un modèle non linéaire.
- **Notions et formules** : modèle espace-état linéaire gaussien, filtre et lisseur de Kalman, vraisemblance par décomposition de l'erreur de prévision ; mémoire longue, ARFIMA et paramètre d ; modèles à seuil (TAR) et à changement de régime markovien ; filtre particulaire (idée).
- **Démonstrations à écrire** : récurrences complètes du filtre de Kalman multivarié par conditionnement gaussien.
- **Animation vectorielle** : l'autocorrélation d'une mémoire longue décroît lentement face à celle d'un ARMA ; une série bascule entre deux régimes colorés.
- **Prérequis** : 79, 116.
- **Examens et cours visés** : Montréal STT 6615.
- **État** : prévue.

### 138. Statistique spatiale et spatio-temporelle

- **Compétence visée** : modéliser des données géostatistiques, surfaciques et de points, et leur évolution dans le temps.
- **Notions et formules** : processus gaussien spatial, covariance de Matérn ; krigeage universel ; modèles autorégressifs conditionnels pour des zones ; processus ponctuels, fonction K de Ripley ; modèles spatio-temporels séparables ; modèles hiérarchiques spatiaux.
- **Démonstrations à écrire** : équations du krigeage simple comme meilleure prédiction linéaire sans biais.
- **Animation vectorielle** : une carte de prédiction et sa carte d'incertitude se construisent autour des stations de mesure.
- **Prérequis** : 79, 134.
- **Examens et cours visés** : Waterloo STAT 436 (approfondissement) ; cursus de maîtrise.
- **État** : prévue.

### 139. Théorie de l'apprentissage : dimension de Vapnik-Tchervonenkis, bornes de généralisation et régularisation

- **Compétence visée** : borner l'écart entre erreur d'entraînement et erreur de généralisation, et relier ces bornes à la régularisation.
- **Notions et formules** : risque empirique et risque réel ; minimisation du risque empirique ; inégalité de Hoeffding et borne pour une classe finie ; dimension de Vapnik-Tchervonenkis et lemme de Sauer ; complexité de Rademacher ; minimisation du risque structurel ; marges et régularisation.
- **Démonstrations à écrire** : borne de généralisation pour une classe finie, √(ln(|H| ÷ δ) ÷ (2 × n)), par Hoeffding et la borne de l'union.
- **Animation vectorielle** : des points étiquetés de toutes les façons possibles, et les droites du plan qui les séparent ou non (dimension 3).
- **Prérequis** : 82 ; Probabilités 59.
- **Examens et cours visés** : premier cycle de doctorat.
- **État** : prévue.

### 140. Apprentissage profond pour le statisticien : incertitude, calibration et interprétabilité

- **Compétence visée** : quantifier l'incertitude d'un réseau, vérifier sa calibration et expliquer ses prédictions.
- **Notions et formules** : calibration et diagramme de fiabilité, erreur de calibration attendue ; mise à l'échelle par température ; ensembles profonds et abandon aléatoire à la prédiction ; prédiction conforme appliquée aux réseaux ; importance par permutation, valeurs de Shapley, gradients ; limites des explications.
- **Démonstrations à écrire** : axiomes des valeurs de Shapley et calcul exact sur un modèle à trois variables.
- **Animation vectorielle** : un diagramme de fiabilité dont les barres rejoignent la diagonale après mise à l'échelle.
- **Prérequis** : 90, 85.
- **Examens et cours visés** : cursus de maîtrise.
- **État** : prévue.

### 141. Théorie du bootstrap et rééchantillonnage avancé

- **Compétence visée** : justifier la validité du bootstrap, comprendre ses échecs et utiliser ses variantes avancées.
- **Notions et formules** : bootstrap comme principe de substitution ; validité par la méthode delta fonctionnelle (idée) ; précision au second ordre et développements d'Edgeworth ; bootstrap studentisé ; échec pour le maximum et sous-échantillonnage (m sur n) ; bootstrap sauvage et paramétrique ; bootstrap pour séries dépendantes.
- **Démonstrations à écrire** : l'échec du bootstrap pour le maximum d'une uniforme, P*(max* = max) → 1 − e⁻¹.
- **Animation vectorielle** : la loi bootstrap du maximum garde une masse fixe en un point au lieu de se lisser.
- **Prérequis** : 126, 65.
- **Examens et cours visés** : Montréal STT 6220.
- **État** : prévue.

### 142. Statistique computationnelle : algorithmes d'estimation à grande échelle (EM, gradient stochastique, optimisation convexe appliquée)

- **Compétence visée** : choisir et régler l'algorithme qui estime un modèle sur de grandes données.
- **Notions et formules** : EM et ses variantes (accélération, EM stochastique) ; descente de gradient stochastique et conditions de Robbins-Monro ; méthodes de gradient proximal et descente par coordonnées pour le lasso ; méthode des multiplicateurs à directions alternées (idée) ; quasi-Newton ; critères d'arrêt et diagnostic de convergence.
- **Démonstrations à écrire** : l'opérateur proximal de la norme L1 est le seuillage doux.
- **Animation vectorielle** : la descente par coordonnées avance le long des axes, le seuillage doux ramène les petits coefficients à zéro.
- **Prérequis** : 88, 90 ; Mathématiques 47.
- **Examens et cours visés** : Waterloo STAT 440 ; Montréal STT 6700.
- **État** : prévue.

### 178. Calcul sur données massives : calcul distribué, MapReduce et Spark, sous-échantillonnage (optionnelle)

- **Compétence visée** : calculer des statistiques et estimer des modèles sur des données qui ne tiennent pas dans la mémoire d'une machine.
- **Notions et formules** : limites de mémoire et de temps ; partitionnement des données ; principe MapReduce (projection, regroupement, réduction) ; Spark et tableaux distribués ; statistiques additives calculables par morceaux (sommes, sommes de carrés, Xᵀ × X) ; moyennes de modèles « diviser pour régner » ; sous-échantillonnage et bootstrap de petits sacs (idée).
- **Démonstrations à écrire** : la variance globale se reconstruit à partir des effectifs, moyennes et sommes de carrés des partitions.
- **Animation vectorielle** : un tableau se découpe en blocs envoyés à plusieurs machines, les résultats partiels remontent et se combinent.
- **Prérequis** : 95, 142.
- **Examens et cours visés** : Montréal IFT 6501 ; Laval GLO-4027.
- **État** : prévue.

### 179. Consultation statistique encadrée : entretien client, plan d'analyse, rapport et stage

- **Compétence visée** : mener de bout en bout une consultation réelle, de l'entretien au rapport, avec la rigueur attendue d'un stage de maîtrise.
- **Notions et formules** : préparer et conduire un entretien client ; reformuler la question et fixer le périmètre ; plan d'analyse écrit avant de voir les données ; calcul de taille d'échantillon pour un client ; choix et justification des méthodes ; rapport technique et résumé ; présentation orale ; éthique professionnelle et confidentialité ; trois cas réels commentés.
- **Démonstrations à écrire** : aucune ; cas commentés étape par étape.
- **Animation vectorielle** : la consultation se déroule sur une frise, chaque décision renvoyant à la vidéo de méthode qui la justifie.
- **Prérequis** : 121, 125 à 142.
- **Examens et cours visés** : Laval STT-7225 ; Montréal STT 6532, STT 6533 et STT 6911 (stage).
- **État** : prévue.

### 143. Mémoire de master : de la question de recherche à l'article

- **Compétence visée** : conduire un projet de recherche en statistique et le rédiger sous forme d'article.
- **Notions et formules** : choisir une question de recherche ; revue de littérature ; contribution méthodologique ou appliquée ; étude de simulation bien conçue (scénarios, nombre de répétitions, erreur de Monte-Carlo) ; application à des données réelles ; structure d'un article ; reproductibilité du code ; soutenance.
- **Démonstrations à écrire** : erreur de Monte-Carlo d'une étude de simulation, pour fixer le nombre de répétitions.
- **Animation vectorielle** : le plan de l'article se construit section par section.
- **Prérequis** : 125 à 142, 172 à 179.
- **Examens et cours visés** : Montréal STT 6902 ; mémoire des maîtrises de Laval.
- **État** : prévue.

## Bilan

- Volet baccalauréat : **133 vidéos**, dont 22 produites (1 à 16 et 31 à 36) et 21 ajoutées par le contrôle du 27/12/2026 (151 à 171).
- Volet master : **27 vidéos**, dont 8 ajoutées par le contrôle (172 à 179).
- Enseignées dans d'autres parcours : anciennes vidéos 17 à 30 (Probabilités 1 à 13, Mathématiques 5 à 10), 50, 66, 67 (Mathématiques), 68 et 69 (Probabilités 36 à 44).
