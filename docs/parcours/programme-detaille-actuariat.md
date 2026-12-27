# Parcours actuariel : programme détaillé de chaque vidéo, dans l'ordre de visionnage

**Statut : programme détaillé écrit le 27/12/2026 à partir du plan `docs/parcours/parcours-actuariel-manga.md` (sections 2, 7, 8, 9 et 10) et du contrôle des programmes (`docs/parcours/controle-programmes-2026-12-27.md`).** Les volets baccalauréat et master sont validés par JG (DEC-133) ; les vidéos 106 à 127 et les étiquettes corrigées de la section 10 sont proposées et restent à confirmer par JG. Les vidéos 1 à 20 sont produites : leur fiche dit ce qu'elles contiennent, ce document ne les change pas. Les vidéos 21 à 26 sont en production dans un autre fil : leur titre ne change pas.

## Comment lire ce document

Chaque vidéo a sa fiche, dans l'ordre où l'étudiant la regarde (colonne « Place » du plan ; le volet baccalauréat d'abord, puis le volet master) :

- **Compétence visée** : ce que l'étudiant sait faire à la fin.
- **Notions et formules** : chaque concept est d'abord défini formellement, puis expliqué simplement (décision de JG du 29/11/2026). Notation actuarielle internationale ; toujours un signe × entre deux expressions (DEC-120).
- **Démonstrations à écrire** : écrites à la main à la craie, ligne par ligne, au rythme de la voix (DEC-119) ; aucune étape supposée connue, chaque passage est justifié sur place ou rattaché à la vidéo qui l'a montré (DEC-120) ; but visible dès le début, termes clés colorés, termes barrés quand ils s'annulent (DEC-124).
- **Animation vectorielle** : graphiques chiffrés, frises, régions et transformations tracés trait par trait (DEC-059, 061, 062), seulement là où l'animation sert la compréhension. Toute somme double ou intégrale double se construit à l'écran, balayée par bandes, et se calcule **dans les deux ordres** (DEC-133).
- **Prérequis** : vidéos du parcours, et des Parcours probabilités, statistique et mathématiques quand elles sont nommées.
- **Examens et cours visés** : numéro du sujet ou de l'objectif quand il est connu (SOA FM février 2027, FAM février 2027, ALTAM et ASTAM octobre 2026 ; CAS 2026-2027 ; ICA). « Université » signale une notion exigée par les baccalauréats agréés mais pas par un examen.
- **État** : produite, en production ou prévue.

Toutes les vidéos suivent la charte `00_STRATEGY/FORMAT_ETUDIANT.md` : salutations, question d'examen dans les 30 premières secondes, définitions, deux ou trois exemples résolus pas à pas, erreurs fréquentes, exercices gradués jusqu'au type examen avec énoncé complet d'abord (DEC-058), résumé, appel à l'action, titre de la vidéo suivante. Les exemples chiffrés se passent chez **Actu-Basics Assurance, entreprise fictive**, toujours annoncée comme telle (DEC-037).

Notation commune : $v = 1/(1+i)$, $d = i/(1+i)$, $\delta = \ln(1+i)$ ; ${}_tp_x$ probabilité qu'une personne d'âge $x$ survive $t$ ans, ${}_tq_x = 1 - {}_tp_x$ ; $\mu_x$ force de mortalité ; $K_x$ et $T_x$ durées de vie résiduelles entière et continue ; $S = X_1 + \dots + X_N$ charge totale.

# Volet baccalauréat

## Bloc 0 · Le métier et les produits d'assurance

### 1. Le métier d'actuaire : risque, contrat d'assurance et prime pure
- **Compétence visée** : expliquer ce que fait un actuaire et calculer la prime pure d'un contrat simple.
- **Notions et formules** : risque, aléa, contrat d'assurance ; « métier à l'envers » (la prime est fixée avant de connaître le coût) ; prime pure $= E[S]$ = fréquence × coût moyen ; lieux de travail de l'actuaire ; devenir actuaire (examens, titres).
- **Démonstrations à écrire** : prime pure d'un contrat à deux issues, $E[X] = p \times C$.
- **Animation vectorielle** : arbre des issues d'un contrat, barres de coût attendu.
- **Prérequis** : aucun.
- **Examens et cours visés** : Laval ACT-1000 ; modules SOA Pre-Actuarial Foundations ; Module ACIA 1 (environnement actuariel).
- **État** : produite (PR #155).

### 99. Les produits d'assurance vie : temporaire, vie entière, universelle, ajustable et mixte
- **Compétence visée** : reconnaître chaque produit d'assurance de personnes et dire ce qu'il garantit.
- **Notions et formules** : raison d'être de l'assurance de personnes, loi des grands nombres (renvoi à 11) ; temporaire, vie entière, universelle, ajustable, mixte ; valeurs de rachat et leurs usages (avance, libération, prolongation) ; participation aux bénéfices ; garanties complémentaires (exonération de primes, rente d'invalidité, mort et mutilation accidentelles, garantie d'assurabilité, prestations anticipées) ; maladies graves. La mécanique de la valeur de compte vient en 120.
- **Démonstrations à écrire** : aucune ; tableau comparatif construit ligne par ligne.
- **Animation vectorielle** : frise de la durée de couverture de chaque produit, courbe de la valeur de rachat.
- **Prérequis** : 1.
- **Examens et cours visés** : Laval ACT-1000 ; FAM sujet 7.
- **État** : prévue.

### 100. Le contrat d'assurance de personnes : parties, bénéficiaires, prise d'effet, exclusions et indemnisation
- **Compétence visée** : lire un contrat d'assurance de personnes et dire qui reçoit quoi, quand.
- **Notions et formules** : notions légales d'un contrat ; titulaire, assuré, bénéficiaire, intérêt assurable ; bénéficiaire révocable ou irrévocable ; proposition, entente conditionnelle, prise d'effet, délai de grâce, remise en vigueur, droit d'annulation ; exclusions (suicide, disparition, décès simultanés) ; pièces, délais, options de règlement, traitement fiscal ; modes de paiement de la prime.
- **Démonstrations à écrire** : aucune ; études de cas sur un contrat d'Actu-Basics Assurance (entreprise fictive).
- **Animation vectorielle** : frise d'un contrat (proposition, prise d'effet, délai de grâce, remise en vigueur).
- **Prérequis** : 99.
- **Examens et cours visés** : Laval ACT-1000 ; FAM sujet 7 (intérêt assurable).
- **État** : prévue.

### 101. Souscription : sélection, classification des risques, tarification et antisélection
- **Compétence visée** : expliquer pourquoi et comment un assureur classe les risques.
- **Notions et formules** : risque assurable, aversion au risque, assurabilité ; déclarations ; classes standard, majorée, refusée ; mortalité attendue d'une population et lien avec la prime ; antisélection et remèdes ; génétique et données massives. Le calcul d'une surprime vient en 107.
- **Démonstrations à écrire** : effet de l'antisélection sur la prime moyenne, avec deux classes et des proportions chiffrées.
- **Animation vectorielle** : population qui se répartit en classes, prime qui monte quand les bons risques partent.
- **Prérequis** : 1, 99, 100.
- **Examens et cours visés** : Laval ACT-1000.
- **État** : prévue.

### 102. Accident et maladie : invalidité, frais médicaux et maladies graves
- **Compétence visée** : décrire les garanties d'accident et maladie et lire leurs paramètres.
- **Notions et formules** : types de contrats ; invalidité (définition, délai de carence, durée des prestations, coordination) ; frais médicaux, dentaires, voyage ; maladies graves ; individuel contre collectif (transition vers 69).
- **Démonstrations à écrire** : prestation d'invalidité versée après un délai de carence, calcul chiffré.
- **Animation vectorielle** : frise d'un sinistre d'invalidité (carence, prestations, fin).
- **Prérequis** : 101.
- **Examens et cours visés** : Laval ACT-1000 ; FAM sujet 7.
- **État** : prévue.

### 103. Retraite et épargne au Canada : paliers, rentes assurées, REER, FERR et CELI
- **Compétence visée** : situer chaque pilier de la retraite au Canada et comparer les régimes enregistrés.
- **Notions et formules** : remplacement du revenu, paliers (régimes publics, régimes d'employeur, épargne personnelle) ; rentes viagère, certaine, réversible ; régime enregistré d'épargne-retraite, fonds enregistré de revenu de retraite, compte d'épargne libre d'impôt (plafonds, fiscalité). Sigles à l'écran, noms complets à la voix.
- **Démonstrations à écrire** : comparaison chiffrée d'un dépôt dans un régime enregistré et dans un compte libre d'impôt (même taux d'imposition).
- **Animation vectorielle** : trois paliers qui s'empilent, épargne qui grandit année après année.
- **Prérequis** : 3, 5 (rappel donné dans la vidéo), 99.
- **Examens et cours visés** : Laval ACT-1000 ; FAM sujet 7 (régimes à prestations et à cotisations définies, en introduction).
- **État** : prévue.

### 104. L'assurance de dommages et l'assurance automobile : régime public, régime privé et tarification
- **Compétence visée** : expliquer le fonctionnement de l'assurance de dommages et d'un tarif automobile.
- **Notions et formules** : principe indemnitaire, subrogation ; assurance, garantie et contrat d'entretien ; organismes du secteur ; au Québec, régime public des dommages corporels et régime privé des dommages matériels ; prime, équité, variables de tarification, relativités (prime = prime de base × relativité 1 × relativité 2 × …), enregistrement des taux. Le rééquilibrage des relativités vient en 114.
- **Démonstrations à écrire** : prime d'un conducteur par produit de relativités.
- **Animation vectorielle** : grille de relativités qui se remplit, barre de prime qui se multiplie.
- **Prérequis** : 1, 13 (rappel donné dans la vidéo).
- **Examens et cours visés** : Laval ACT-1000 ; Exam 6C A (régimes d'indemnisation automobile).
- **État** : prévue.

### 105. Assurance habitation et responsabilité civile
- **Compétence visée** : lire un contrat habitation et calculer une indemnité.
- **Notions et formules** : résidence, formules de base, étendue, tous risques ; exclusions, limitations, franchises, avenants ; valeur à neuf et valeur dépréciée ; variables de tarification ; responsabilité civile (Code civil, preuves, couverture, indemnités).
- **Démonstrations à écrire** : indemnité après franchise en valeur à neuf puis en valeur dépréciée.
- **Animation vectorielle** : objet dont la valeur baisse avec l'âge, franchise qui retranche une part du sinistre.
- **Prérequis** : 104.
- **Examens et cours visés** : Laval ACT-1000.
- **État** : prévue.

## Bloc A1 · Mathématiques financières (examen FM)

### 2. Intérêt simple et intérêt composé : faire grandir une somme
- **Compétence visée** : calculer la valeur acquise d'une somme sous intérêt simple et composé.
- **Notions et formules** : fonction d'accumulation $a(t)$ ; intérêt simple $a(t) = 1 + i \times t$ ; intérêt composé $a(t) = (1+i)^t$ ; taux effectif d'une période $i_n = (a(n) - a(n-1))/a(n-1)$.
- **Démonstrations à écrire** : $(1+i)^t$ par récurrence année après année.
- **Animation vectorielle** : droite (simple) et exponentielle (composé) tracées ensemble, écart qui se creuse.
- **Prérequis** : 1 ; Mathématiques (puissances, logarithme).
- **Examens et cours visés** : FM sujet 1 ; Laval ACT-1001.
- **État** : produite (PR #158).

### 3. Intérêt composé et annuités certaines
- **Compétence visée** : actualiser, utiliser le taux d'escompte et évaluer une annuité certaine.
- **Notions et formules** : $v = 1/(1+i)$, $d = i \times v$, $i - d = i \times d$ ; $a_{\overline{n}|} = (1 - v^n)/i$, $\ddot a_{\overline{n}|} = (1+i) \times a_{\overline{n}|}$, $s_{\overline{n}|} = ((1+i)^n - 1)/i$.
- **Démonstrations à écrire** : somme géométrique de $a_{\overline{n}|}$, multipliée par $(1 - v)$ pour la replier.
- **Animation vectorielle** : frise des flux ; chaque versement glisse vers la date 0 en rapetissant ; somme géométrique qui se replie.
- **Prérequis** : 2.
- **Examens et cours visés** : FM sujets 1 et 2 ; Laval ACT-1001.
- **État** : produite.

### 4. Taux nominaux et paiements mensuels
- **Compétence visée** : passer d'un taux nominal à un taux effectif et évaluer des paiements mensuels.
- **Notions et formules** : $1 + i = (1 + i^{(m)}/m)^m = (1 - d^{(m)}/m)^{-m} = e^{\delta}$ ; annuités payables m fois par an $a^{(m)}_{\overline{n}|} = (i / i^{(m)}) \times a_{\overline{n}|}$.
- **Démonstrations à écrire** : équivalence des taux par égalité des valeurs acquises sur un an.
- **Animation vectorielle** : année découpée en m sous-périodes, courbe de $i^{(m)}$ qui tend vers $\delta$.
- **Prérequis** : 3.
- **Examens et cours visés** : FM sujets 1 et 2.
- **État** : produite.

### 5. Perpétuités et annuités variables
- **Compétence visée** : évaluer une perpétuité et une annuité arithmétique ou géométrique.
- **Notions et formules** : $a_{\overline{\infty}|} = 1/i$ ; $(Ia)_{\overline{n}|} = (\ddot a_{\overline{n}|} - n \times v^n)/i$ ; $(Da)_{\overline{n}|} = (n - a_{\overline{n}|})/i$ ; annuité géométrique de raison $1+g$.
- **Démonstrations à écrire** : limite de $a_{\overline{n}|}$ quand $n \to \infty$ ; formule de $(Ia)_{\overline{n}|}$ par empilement d'annuités.
- **Animation vectorielle** : escalier des versements croissants découpé en annuités superposées.
- **Prérequis** : 3, 4.
- **Examens et cours visés** : FM sujet 2.
- **État** : produite.

### 6. Prêts, amortissement et taux de rendement
- **Compétence visée** : construire un tableau d'amortissement et trouver un taux de rendement.
- **Notions et formules** : versement $P = L / a_{\overline{n}|}$ ; solde prospectif $B_t = P \times a_{\overline{n-t}|}$ ; part d'intérêt $I_t = i \times B_{t-1}$, part de capital $P \times v^{n-t+1}$ ; taux de rendement interne.
- **Démonstrations à écrire** : égalité des soldes prospectif et rétrospectif.
- **Animation vectorielle** : barres empilées intérêt et capital qui s'échangent au fil des versements.
- **Prérequis** : 3, 4.
- **Examens et cours visés** : FM sujet 3.
- **État** : produite.

### 95. Mesurer le rendement d'un placement : TRI, VAN, taux pondéré en dollars et taux pondéré dans le temps
- **Compétence visée** : mesurer et comparer le rendement de placements par plusieurs méthodes.
- **Notions et formules** : équation du TRI $\sum_t C_t \times v^t = 0$, unicité (une seule alternance de signe) ; VAN ; TRI contre VAN ; taux de réinvestissement ; taux pondéré en dollars $i \approx I / (A + \sum_t C_t \times (1 - t))$ ; taux pondéré dans le temps $1 + i = \prod_k (F_k / (F_{k-1} + C_{k-1}))$ ; méthodes du portefeuille et de l'année d'investissement.
- **Démonstrations à écrire** : formule approchée du taux pondéré en dollars à partir de l'intérêt simple.
- **Animation vectorielle** : courbe de la VAN selon le taux, point où elle coupe zéro ; deux projets dont les courbes se croisent.
- **Prérequis** : 3, 6.
- **Examens et cours visés** : FM sujets 1 et 5 ; année d'investissement : Université (Laval ACT-1001), hors FM.
- **État** : prévue.

### 96. Refinancer un prêt : pénalité, dernier versement réduit ou majoré et fonds d'amortissement
- **Compétence visée** : refaire un tableau d'amortissement quand les termes changent et comparer deux offres.
- **Notions et formules** : soldes rétrospectif, prospectif et récursif $B_t = B_{t-1} \times (1+i) - P_t$ ; amortissement à capital constant, intérêts seuls ; dernier versement réduit (drop) ou majoré (balloon) ; refinancement avec ou sans pénalité financée ; fonds d'amortissement, coût annuel $L \times i + L / s_{\overline{n}|j}$.
- **Démonstrations à écrire** : montant du dernier versement réduit par le solde à la date $n-1$.
- **Animation vectorielle** : courbe du solde qui se brise au refinancement.
- **Prérequis** : 6.
- **Examens et cours visés** : FM sujet 3 (drop, balloon, refinancement) ; Laval ACT-1001.
- **État** : prévue.

### 7. Obligations et courbe des taux
- **Compétence visée** : évaluer une obligation et lire une courbe des taux.
- **Notions et formules** : prix $P = F \times r \times a_{\overline{n}|j} + C \times v_j^n$ ; formule prime-escompte $P = C + C \times (g - j) \times a_{\overline{n}|j}$ ; taux au comptant et taux à terme $(1 + s_2)^2 = (1 + s_1) \times (1 + f_{1,2})$.
- **Démonstrations à écrire** : formule prime-escompte à partir de la formule du prix.
- **Animation vectorielle** : courbe prix contre rendement, convexe et décroissante ; courbe des taux qui se tord.
- **Prérequis** : 3, 6.
- **Examens et cours visés** : FM sujets 4 et 5.
- **État** : produite.

### 97. Obligations remboursables par anticipation, obligations en série et effet de l'impôt
- **Compétence visée** : évaluer une obligation rachetable et amortir une prime ou un escompte.
- **Notions et formules** : valeur comptable, amortissement de la prime $(F \times r - C \times j) \times v^{n-t+1}$ ; prix entre deux coupons (cotation propre et coupon couru) ; obligation rachetable : prix au pire cas pour l'investisseur (date la plus proche si prime, la plus lointaine si escompte) ; formule de Makeham $P = K + (g/j) \times (C - K)$ ; effet de l'impôt.
- **Démonstrations à écrire** : formule de Makeham à partir du prix de chaque tranche.
- **Animation vectorielle** : tableau d'amortissement d'obligation ; prix selon chaque date de rachat, minimum surligné.
- **Prérequis** : 7.
- **Examens et cours visés** : FM sujet 4 (rachetables) ; prix entre deux coupons et impôt : Université (Laval ACT-1001), hors FM.
- **État** : prévue.

### 98. Évaluer une action : modèles de dividendes de Gordon et de Walter et structure financière d'une entreprise
- **Compétence visée** : évaluer une action par ses dividendes et lire la structure financière d'une entreprise.
- **Notions et formules** : $P_0 = \sum_{t \ge 1} D_t \times v^t$ ; Gordon $P_0 = D_1 / (k - g)$, $k > g$ ; modèle à deux phases ; Walter ; dette, capitaux propres, levier ; positions longues et courtes sur une action et un contrat à terme.
- **Démonstrations à écrire** : formule de Gordon par la perpétuité géométrique (renvoi à 5).
- **Animation vectorielle** : dividendes qui croissent et s'actualisent ; diagramme de profit d'une position longue et courte.
- **Prérequis** : 5, 7.
- **Examens et cours visés** : Laval ACT-1001 ; VEE Comptabilité et finance.
- **État** : prévue.

## Bloc A2 · Probabilités du risque

### 8. Probabilités conditionnelles et formule de Bayes
- **Compétence visée** : réviser une probabilité après l'arrivée d'un sinistre.
- **Notions et formules** : $P(A \mid B) = P(A \cap B)/P(B)$ ; probabilités totales $P(B) = \sum_k P(B \mid A_k) \times P(A_k)$ ; Bayes $P(A_k \mid B) = P(B \mid A_k) \times P(A_k) / P(B)$.
- **Démonstrations à écrire** : Bayes à partir de deux écritures de $P(A_k \cap B)$.
- **Animation vectorielle** : arbre pondéré, carré découpé en surfaces proportionnelles.
- **Prérequis** : 1 ; Probabilités (bases).
- **Examens et cours visés** : SOA P ; Laval ACT-1002.
- **État** : produite.

### 9. Nombre de sinistres : binomiale et Poisson
- **Compétence visée** : modéliser un nombre de sinistres et calculer sa moyenne et sa variance.
- **Notions et formules** : binomiale $P(N = k) = \binom{n}{k} \times p^k \times (1-p)^{n-k}$, $E[N] = n \times p$, $\mathrm{Var}(N) = n \times p \times (1-p)$ ; Poisson $P(N = k) = e^{-\lambda} \times \lambda^k / k!$, $E[N] = \mathrm{Var}(N) = \lambda$.
- **Démonstrations à écrire** : espérance de Poisson par la série de l'exponentielle.
- **Animation vectorielle** : diagrammes en bâtons qui se déforment quand $n$ grandit et $p$ diminue.
- **Prérequis** : 8.
- **Examens et cours visés** : SOA P ; FAM sujet 2.
- **État** : produite.

### 10. Montant d'un sinistre : lois continues
- **Compétence visée** : lire densité, survie et quantile d'un montant de sinistre.
- **Notions et formules** : $f$, $F$, $S(x) = 1 - F(x)$, quantile $\pi_p = F^{-1}(p)$ ; exponentielle $S(x) = e^{-x/\theta}$ ; Pareto $S(x) = (\theta/(x + \theta))^{\alpha}$.
- **Démonstrations à écrire** : $E[X] = \int_0^{\infty} S(x)\,dx$ pour une variable positive, par intégration par parties.
- **Animation vectorielle** : aire sous la survie qui se remplit ; queues exponentielle et Pareto comparées.
- **Prérequis** : 9 ; Mathématiques (intégrales).
- **Examens et cours visés** : SOA P ; FAM sujet 2.
- **État** : produite.

### 11. Mutualisation et loi des grands nombres
- **Compétence visée** : expliquer pourquoi le coût moyen d'un grand portefeuille devient prévisible.
- **Notions et formules** : $E[\bar X] = \mu$, $\mathrm{Var}(\bar X) = \sigma^2/n$ ; loi des grands nombres ; théorème central limite ; corrélation positive qui limite la mutualisation.
- **Démonstrations à écrire** : variance de la moyenne de $n$ risques indépendants, puis corrélés.
- **Animation vectorielle** : histogramme de la moyenne qui se resserre quand $n$ grandit.
- **Prérequis** : 9, 10 ; Probabilités 12.
- **Examens et cours visés** : SOA P ; Laval ACT-1002.
- **État** : produite.

### 12. Fréquence, sévérité et charge totale
- **Compétence visée** : calculer la moyenne et la variance d'une charge totale.
- **Notions et formules** : $E[S] = E[N] \times E[X]$ ; $\mathrm{Var}(S) = E[N] \times \mathrm{Var}(X) + \mathrm{Var}(N) \times E[X]^2$ ; Poisson composé $\mathrm{Var}(S) = \lambda \times E[X^2]$ ; approximation normale.
- **Démonstrations à écrire** : les deux formules par espérance et variance totales.
- **Animation vectorielle** : somme aléatoire de barres ; loi de S qui se lisse.
- **Prérequis** : 11 ; Probabilités 13.
- **Examens et cours visés** : FAM sujet 2 ; SOA P.
- **État** : produite.

### 13. Prime pure, franchise et prime commerciale
- **Compétence visée** : tarifer un contrat avec franchise, plafond et chargements.
- **Notions et formules** : paiement par perte $(X - d)_+$ ; $E[(X - d)_+] = E[X] - E[X \wedge d]$ ; plafond $X \wedge u$ ; prime commerciale = prime pure / (1 − taux de chargement) ; ratios de sinistres et de frais.
- **Démonstrations à écrire** : $X = (X \wedge d) + (X - d)_+$ et sa conséquence sur l'espérance.
- **Animation vectorielle** : graphe du paiement qui se plie à la franchise et au plafond.
- **Prérequis** : 12.
- **Examens et cours visés** : FAM sujet 1 ; Laval ACT-1002.
- **État** : produite.

### 14. Estimer une loi de sinistres : la méthode des moments
- **Compétence visée** : estimer les paramètres d'une loi de sinistres par les moments.
- **Notions et formules** : égaler moments théoriques et empiriques ; biais, division par $n - 1$ ; loi gamma $\hat\alpha = \bar x^2 / s^2$, $\hat\theta = s^2 / \bar x$.
- **Démonstrations à écrire** : estimateurs de la gamma à partir de $E[X] = \alpha \times \theta$ et $\mathrm{Var}(X) = \alpha \times \theta^2$.
- **Animation vectorielle** : densité ajustée qui se pose sur l'histogramme.
- **Prérequis** : 10.
- **Examens et cours visés** : FAM sujet 3 ; VEE Statistique mathématique.
- **État** : produite.

### 15. Le maximum de vraisemblance
- **Compétence visée** : estimer un paramètre par le maximum de vraisemblance.
- **Notions et formules** : $L(\theta) = \prod_i f(x_i; \theta)$, log-vraisemblance, score ; Pareto ; information de Fisher et variance asymptotique.
- **Démonstrations à écrire** : estimateur de l'exponentielle $\hat\theta = \bar x$ par annulation du score.
- **Animation vectorielle** : courbe de log-vraisemblance et son sommet ; courbure qui donne la précision.
- **Prérequis** : 14.
- **Examens et cours visés** : FAM sujet 3 ; ASTAM sujet 4.
- **État** : produite.

### 16. Intervalles de confiance : quelle précision pour une fréquence ?
- **Compétence visée** : construire un intervalle de confiance et choisir une taille d'échantillon.
- **Notions et formules** : intervalle normal $\hat\lambda \pm z \times \sqrt{\hat\lambda / n}$ ; Student ; taille d'échantillon.
- **Démonstrations à écrire** : intervalle de Poisson à partir du théorème central limite.
- **Animation vectorielle** : intervalles répétés qui couvrent ou ratent la vraie valeur.
- **Prérequis** : 15.
- **Examens et cours visés** : ASTAM sujet 4 ; VEE Statistique mathématique.
- **État** : produite.

### 17. La loi colle-t-elle aux données ? Tests d'adéquation
- **Compétence visée** : juger si une loi ajustée convient.
- **Notions et formules** : khi-deux $\sum (O - E)^2 / E$ ; Kolmogorov-Smirnov $D = \max |F_n(x) - F(x)|$ ; AIC ; diagramme quantile-quantile.
- **Démonstrations à écrire** : calcul pas à pas de la statistique du khi-deux et de ses degrés de liberté.
- **Animation vectorielle** : fonction de répartition empirique en escalier et écart maximal surligné.
- **Prérequis** : 15, 16.
- **Examens et cours visés** : ASTAM sujet 4 ; SRM.
- **État** : produite.

## Bloc A3 · Mortalité et valeurs actuelles

### 18. Force de mortalité et espérance de vie
- **Compétence visée** : lire une table, calculer survies et espérances de vie.
- **Notions et formules** : ${}_tp_x = \exp(-\int_0^t \mu_{x+s}\,ds)$ ; table $l_x$, $d_x$ ; Makeham $\mu_x = A + B \times c^x$ ; $\mathring e_x = \int_0^{\infty} {}_tp_x\,dt$, $e_x = \sum_{k \ge 1} {}_kp_x$ ; répartition uniforme des décès.
- **Démonstrations à écrire** : survie à partir de la force de mortalité par l'équation différentielle.
- **Animation vectorielle** : courbe $l_x$ qui descend, aire sous ${}_tp_x$ qui donne l'espérance.
- **Prérequis** : 10 ; Mathématiques 17.
- **Examens et cours visés** : FAM sujet 8 ; MAS-I A.
- **État** : produite.

### 19. Valeur actuelle d'une assurance
- **Compétence visée** : calculer la valeur actuelle d'un capital différé, d'une temporaire et d'une vie entière.
- **Notions et formules** : ${}_nE_x = v^n \times {}_np_x$ ; $A_x = \sum_{k \ge 0} v^{k+1} \times {}_kp_x \times q_{x+k}$ ; $A^1_{x:\overline{n}|}$ ; $A_{x:\overline{n}|} = A^1_{x:\overline{n}|} + {}_nE_x$ ; second moment au taux doublé.
- **Démonstrations à écrire** : récurrence $A_x = v \times q_x + v \times p_x \times A_{x+1}$.
- **Animation vectorielle** : frise des âges, chaque probabilité de décès pondérée et actualisée.
- **Prérequis** : 3, 18.
- **Examens et cours visés** : FAM sujet 9.
- **État** : produite.

### 20. Rentes viagères
- **Compétence visée** : évaluer une rente viagère due, immédiate ou différée.
- **Notions et formules** : $\ddot a_x = \sum_{k \ge 0} v^k \times {}_kp_x$ ; $\ddot a_x = (1 - A_x)/d$ ; $a_x = \ddot a_x - 1$ ; rente différée ${}_{n|}\ddot a_x = {}_nE_x \times \ddot a_{x+n}$.
- **Démonstrations à écrire** : $\ddot a_x = (1 - A_x)/d$ à partir de $\ddot a_{\overline{K+1}|} = (1 - v^{K+1})/d$.
- **Animation vectorielle** : versements qui s'arrêtent au décès ; pont entre rente et assurance.
- **Prérequis** : 19.
- **Examens et cours visés** : FAM sujet 9.
- **État** : produite.

## Bloc A1 fin · Terminer l'examen FM

### 21. Duration de Macaulay et duration modifiée : mesurer la sensibilité aux taux
- **Compétence visée** : mesurer la sensibilité d'une valeur actuelle à une variation de taux.
- **Notions et formules** : $D_{Mac} = \sum_t t \times C_t \times v^t / P$ ; $D_{mod} = D_{Mac} \times v$ ; $\Delta P \approx -D_{mod} \times P \times \Delta i$ ; approximation fondée sur la duration de Macaulay $P(i') \approx P(i) \times ((1+i)/(1+i'))^{D_{Mac}}$.
- **Démonstrations à écrire** : $D_{mod} = -P'(i)/P(i)$ par dérivation terme à terme.
- **Animation vectorielle** : flux posés sur une balance, point d'équilibre en $D_{Mac}$ ; tangente à la courbe prix-rendement.
- **Prérequis** : 7 ; Mathématiques 5.
- **Examens et cours visés** : FM sujet 5.
- **État** : en production.

### 22. Convexité et approximation de la variation de valeur actuelle
- **Compétence visée** : améliorer l'approximation de la variation de prix par la convexité.
- **Notions et formules** : $C = P''(i)/P(i)$ ; $\Delta P / P \approx -D_{mod} \times \Delta i + (C/2) \times (\Delta i)^2$ ; convexité de Macaulay.
- **Démonstrations à écrire** : développement de Taylor à l'ordre deux.
- **Animation vectorielle** : tangente puis parabole qui épouse la courbe prix-rendement.
- **Prérequis** : 21 ; Mathématiques 6.
- **Examens et cours visés** : FM sujet 5.
- **État** : en production.

### 23. Adossement des flux et immunisation : Redington et immunisation complète
- **Compétence visée** : construire un portefeuille d'actifs qui protège un passif contre les variations de taux.
- **Notions et formules** : Redington : $PV_A = PV_L$, $PV'_A = PV'_L$, $PV''_A > PV''_L$ ; immunisation complète (actifs de part et d'autre de chaque passif) ; adossement exact.
- **Démonstrations à écrire** : surplus minimum local au taux initial par les trois conditions.
- **Animation vectorielle** : courbe du surplus en fonction du taux, minimum à zéro au taux initial.
- **Prérequis** : 22.
- **Examens et cours visés** : FM sujet 5 (note FM-24-17).
- **État** : en production.

### 24. Swaps de taux d'intérêt : taux de swap et valeur de marché
- **Compétence visée** : calculer un taux de swap et la valeur d'un swap en cours.
- **Notions et formules** : taux de swap $R = (1 - P(0,n)) / \sum_t P(0,t)$ avec $P(0,t) = (1 + s_t)^{-t}$ ; swap différé ; valeur de marché après une variation de la courbe.
- **Démonstrations à écrire** : égalité des valeurs actuelles des deux jambes.
- **Animation vectorielle** : deux jambes de flux, fixe et variable, qui s'équilibrent.
- **Prérequis** : 7.
- **Examens et cours visés** : Université (Laval ACT-1001, Montréal ACT 2243), FSA INV ; hors FM 2027 (étiquette corrigée).
- **État** : en production.

### 25. Les déterminants des taux d'intérêt : inflation, risque de défaut, liquidité et politique monétaire
- **Compétence visée** : expliquer ce qui fixe le niveau et la forme de la courbe des taux.
- **Notions et formules** : relation de Fisher $1 + i = (1 + r) \times (1 + \pi)$ ; prime de défaut, prime de liquidité, prime de terme ; taux directeur.
- **Démonstrations à écrire** : taux réel exact à partir de la relation de Fisher, puis approximation $r \approx i - \pi$.
- **Animation vectorielle** : taux nominal décomposé en couches empilées.
- **Prérequis** : 4.
- **Examens et cours visés** : Université (Laval ACT-1001, Montréal ACT 2243), FSA INV ; FM 2027 sujet 1 pour la seule définition du taux réel.
- **État** : en production.

### 26. Problèmes de synthèse type examen FM
- **Compétence visée** : résoudre en temps limité des problèmes mêlant les cinq sujets de FM.
- **Notions et formules** : reprise de 2 à 7, 21 à 23, 95 à 97 ; méthode de lecture d'un énoncé, frise systématique, contrôle par ordre de grandeur. Problèmes sur 24 et 25 marqués « hors FM 2027 ».
- **Démonstrations à écrire** : chaque solution écrite ligne par ligne, avec renvoi à la vidéo de la formule.
- **Animation vectorielle** : frises des flux de chaque problème.
- **Prérequis** : 2 à 7, 21 à 25.
- **Examens et cours visés** : FM sujets 1 à 5.
- **État** : en production.

### 121. Laboratoire 1 en tableur et en R : mathématiques financières
- **Compétence visée** : refaire en Excel puis en R les calculs de FM et les contrôler.
- **Notions et formules** : tableau d'amortissement, prix et valeur comptable d'une obligation, TRI par valeur cible (Excel) et `uniroot` (R), duration, convexité, test de Redington d'un portefeuille ; comparaison avec un calcul à la main.
- **Démonstrations à écrire** : aucune ; chaque formule de cellule rattachée à la formule de la vidéo d'origine.
- **Animation vectorielle** : graphique de la VAN selon le taux tracé à partir du tableau.
- **Prérequis** : 26, 95 à 97 ; Statistique 93 ; Parcours Excel.
- **Examens et cours visés** : UQAM ACT2035, Montréal ACT 3282 ; Capstone ICA (réponses en Excel ou en R).
- **État** : prévue.

## Bloc A3 et A4 · Assurance vie (FAM, partie vie)

### 27. Âges fractionnaires : répartition uniforme des décès et force constante
- **Compétence visée** : calculer une survie à un âge non entier sous deux hypothèses.
- **Notions et formules** : répartition uniforme ${}_sq_x = s \times q_x$, $\mu_{x+s} = q_x / (1 - s \times q_x)$ ; force constante ${}_sp_x = (p_x)^s$ ; sous répartition uniforme $\bar A_x = (i/\delta) \times A_x$ ; approximations d'accélération des sinistres $\bar A_x \approx (1+i)^{1/2} \times A_x$ et $A^{(m)}_x \approx (1+i)^{(m-1)/(2m)} \times A_x$.
- **Démonstrations à écrire** : $\bar A_x = (i/\delta) \times A_x$ en découpant chaque année et en intégrant sur la fraction.
- **Animation vectorielle** : $l_x$ entre deux âges entiers, droite (uniforme) et exponentielle (force constante).
- **Prérequis** : 18, 19.
- **Examens et cours visés** : FAM sujets 8 et 9.
- **État** : prévue.

### 28. Tables sélectes et tables ultimes
- **Compétence visée** : lire une table sélecte et calculer avec la période de sélection.
- **Notions et formules** : $q_{[x]+t}$, période de sélection, passage à la table ultime $q_{x+t}$ ; effet de la sélection sur les primes.
- **Démonstrations à écrire** : ${}_2p_{[x]} = p_{[x]} \times p_{[x]+1}$ et lecture en diagonale de la table.
- **Animation vectorielle** : table sélecte où le chemin de lecture se dessine en diagonale puis descend la colonne ultime.
- **Prérequis** : 27.
- **Examens et cours visés** : FAM sujet 8.
- **État** : prévue.

### 29. Primes nettes : principe d'équivalence, primes annuelles et fractionnées
- **Compétence visée** : calculer une prime nette par le principe d'équivalence.
- **Notions et formules** : $E[\text{VA prestations}] = E[\text{VA primes}]$ ; $P_x = A_x / \ddot a_x$ ; primes fractionnées $P^{(m)} = A / \ddot a^{(m)}$ ; $P_x = d \times A_x / (1 - A_x)$.
- **Démonstrations à écrire** : $P_x = d \times A_x / (1 - A_x)$ à partir de $\ddot a_x = (1 - A_x)/d$ (vidéo 20).
- **Animation vectorielle** : balance des valeurs actuelles qui s'équilibre.
- **Prérequis** : 19, 20.
- **Examens et cours visés** : FAM sujet 10.
- **État** : prévue.

### 106. Rentes et assurances fractionnées : les approximations de Woolhouse
- **Compétence visée** : approcher une rente payable m fois par an et en mesurer l'erreur.
- **Notions et formules** : Woolhouse à deux termes $\ddot a^{(m)}_x \approx \ddot a_x - (m-1)/(2m)$ ; à trois termes $\ddot a^{(m)}_x \approx \ddot a_x - (m-1)/(2m) - ((m^2-1)/(12 \times m^2)) \times (\delta + \mu_x)$ ; temporaire $\ddot a^{(m)}_{x:\overline{n}|} \approx \ddot a^{(m)}_x - {}_nE_x \times \ddot a^{(m)}_{x+n}$ ; répartition uniforme : $\ddot a^{(m)}_x = \alpha(m) \times \ddot a_x - \beta(m)$.
- **Démonstrations à écrire** : formule d'Euler-Maclaurin appliquée à $g(t) = v^t \times {}_tp_x$, terme par terme, $g'(0) = -(\delta + \mu_x)$.
- **Animation vectorielle** : escalier des versements mensuels contre versements annuels, aires qui se compensent.
- **Prérequis** : 20, 27, 29.
- **Examens et cours visés** : FAM sujet 9 ; ALTAM 2b.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 30. Variable de perte, prime au percentile et primes brutes avec frais
- **Compétence visée** : étudier la perte de l'assureur et tarifer avec frais.
- **Notions et formules** : ${}_0L = v^{K+1} - P \times \ddot a_{\overline{K+1}|}$ ; $\mathrm{Var}({}_0L) = (1 + P/d)^2 \times ({}^2A_x - A_x^2)$ ; prime au percentile, principe du percentile de portefeuille ; prime brute avec frais initiaux et récurrents ; covariance de deux valeurs actuelles, par exemple $\mathrm{Cov}(Z_1, Z_2) = -A^1_{x:\overline{n}|} \times {}_nE_x$ pour une temporaire et un capital différé.
- **Démonstrations à écrire** : variance de la perte en réécrivant ${}_0L$ comme fonction affine de $v^{K+1}$.
- **Animation vectorielle** : loi de la perte, seuil du percentile qui glisse.
- **Prérequis** : 29.
- **Examens et cours visés** : FAM sujets 9 et 10.
- **État** : prévue.

### 31. Provisions mathématiques : méthodes prospective et rétrospective
- **Compétence visée** : calculer la provision d'un contrat à une date donnée.
- **Notions et formules** : prospective ${}_tV = A_{x+t} - P \times \ddot a_{x+t}$ ; rétrospective ; ${}_tV = 1 - \ddot a_{x+t} / \ddot a_x$ (vie entière) ; provision brute.
- **Démonstrations à écrire** : égalité prospective et rétrospective sous le principe d'équivalence.
- **Animation vectorielle** : courbe de la provision au fil des années, frise coupée à la date t.
- **Prérequis** : 30.
- **Examens et cours visés** : FAM sujet 10.
- **État** : prévue.

### 107. Risque aggravé et provisions nettes modifiées
- **Compétence visée** : tarifer un risque aggravé et calculer une provision nette modifiée.
- **Notions et formules** : majoration d'âge ($x$ remplacé par $x + k$) ; ajout constant $\mu'_{x+t} = \mu_{x+t} + c$, donc ${}_tp'_x = e^{-c \times t} \times {}_tp_x$ ; multiple constant $q'_x = k \times q_x$ ; prime nivelée modifiée $\alpha$ puis $\beta$ ; prime temporaire d'un an (Full Preliminary Term) : $\alpha = v \times q_x$, $\beta = P_{x+1}$ pour une vie entière ; zillmérisation.
- **Démonstrations à écrire** : ajout constant à la force de mortalité équivaut à calculer au taux $\delta + c$ pour un capital différé.
- **Animation vectorielle** : courbes de survie standard et aggravée ; provision modifiée qui démarre à zéro et rejoint la provision nette.
- **Prérequis** : 31, 101.
- **Examens et cours visés** : FAM sujets 10c et 10e.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 32. Récurrence des provisions, profit annuel et équation de Thiele
- **Compétence visée** : faire avancer une provision d'une année et analyser le profit.
- **Notions et formules** : $({}_tV + P_t - E_t) \times (1+i) = q_{x+t} \times S + p_{x+t} \times {}_{t+1}V$ ; profit d'une année ; Thiele $\frac{d}{dt}\,{}_tV = \delta \times {}_tV + P - \mu_{x+t} \times (S - {}_tV)$ ; résolution par Euler.
- **Démonstrations à écrire** : Thiele comme limite de la récurrence sur un pas $h$ qui tend vers 0.
- **Animation vectorielle** : flux d'une année (prime, intérêt, décès, provision) en barres ; champ de pentes de Thiele.
- **Prérequis** : 31 ; Mathématiques 17.
- **Examens et cours visés** : FAM sujet 10 ; ALTAM 2.
- **État** : prévue.

### 33. Contrats sur deux têtes : vie conjointe et dernier survivant
- **Compétence visée** : évaluer un contrat qui dépend de deux vies.
- **Notions et formules** : ${}_tp_{xy} = {}_tp_x \times {}_tp_y$ (indépendance) ; ${}_tp_{\overline{xy}} = {}_tp_x + {}_tp_y - {}_tp_{xy}$ ; $A_{xy} + A_{\overline{xy}} = A_x + A_y$ ; formulation par modèle à plusieurs états ; dépendance des durées de vie (choc commun).
- **Démonstrations à écrire** : identité $A_{xy} + A_{\overline{xy}} = A_x + A_y$ par $\min + \max = $ somme.
- **Animation vectorielle** : carré des durées $(T_x, T_y)$, régions $T_x < T_y$ et $T_x > T_y$ balayées par bandes ; probabilité $P(T_x < T_y)$ calculée dans les deux ordres d'intégration.
- **Prérequis** : 20.
- **Examens et cours visés** : FAM ; ALTAM 3.
- **État** : prévue.

### 34. Modèles à plusieurs états et décréments multiples
- **Compétence visée** : évaluer un contrat dans un modèle de Markov à plusieurs états.
- **Notions et formules** : intensités $\mu^{ij}_{x}$ ; ${}_tp^{ii}_x = \exp(-\int_0^t \sum_{j \ne i} \mu^{ij}_{x+s}\,ds)$ ; Kolmogorov progressives $\frac{d}{dt}\,{}_tp^{ij}_x = \sum_{k \ne j} ({}_tp^{ik}_x \times \mu^{kj}_{x+t} - {}_tp^{ij}_x \times \mu^{jk}_{x+t})$ ; décréments multiples, ${}_tp^{(\tau)}_x$.
- **Démonstrations à écrire** : équation de Kolmogorov par le bilan sur $[t, t+h]$.
- **Animation vectorielle** : diagramme d'états avec flèches dont l'épaisseur suit l'intensité ; probabilités qui coulent d'un état à l'autre.
- **Prérequis** : 32 ; Mathématiques 18.
- **Examens et cours visés** : FAM ; ALTAM 1 et 2.
- **État** : prévue.

### 108. Estimer un modèle à plusieurs états : intensités de transition et tables à décréments associées
- **Compétence visée** : estimer des intensités à partir de données et passer d'une table à décréments multiples aux tables simples.
- **Notions et formules** : intensités constantes par morceaux ; $L = \prod_{i \ne j} (\mu^{ij})^{d_{ij}} \times e^{-\mu^{ij} \times \tau_i}$ ; $\hat\mu^{ij} = d_{ij} / \tau_i$ ; $\mathrm{Var}(\hat\mu^{ij}) \approx d_{ij} / \tau_i^2$ ; Chapman-Kolmogorov discret $P(t, t+2) = P(t, t+1) \times P(t+1, t+2)$ ; tables associées : $p'^{(j)}_x = (p^{(\tau)}_x)^{q^{(j)}_x / q^{(\tau)}_x}$ sous répartition uniforme des décréments.
- **Démonstrations à écrire** : estimateur $\hat\mu = d / \tau$ par annulation de la dérivée de la log-vraisemblance.
- **Animation vectorielle** : lignes de vie qui changent d'état, temps d'exposition empilés ; produit de matrices de transition.
- **Prérequis** : 15, 34 ; Statistique 86 ; Mathématiques 18.
- **Examens et cours visés** : ALTAM 1g, 1h, 1i.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 109. Soins de longue durée et résidences de soins continus (CCRC)
- **Compétence visée** : tarifer une assurance soins de longue durée dans un modèle à états.
- **Notions et formules** : états autonome, soins légers, soins lourds, décès ; Kolmogorov résolues par Euler ; primes payées dans l'état autonome, prestations dans les états de soins ; provisions d'états et Thiele multi-états ; résidences de soins continus : contrats de type A (tout compris), B (modifié) et C (à l'acte) ; hétérogénéité de la mortalité.
- **Démonstrations à écrire** : équation de Thiele de l'état autonome, écrite flux par flux.
- **Animation vectorielle** : diagramme à quatre états qui se remplit ; courbes des provisions d'états.
- **Prérequis** : 34, 108 ; Mathématiques 17.
- **Examens et cours visés** : ALTAM 1b, 2c, 2d.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 60. Produits dérivés : contrats à terme, options et parité call-put
- **Compétence visée** : décrire un contrat à terme et une option, et utiliser la parité call-put.
- **Notions et formules** : prix à terme $F_{0,T} = S_0 \times e^{r \times T}$ ; gains $(S_T - K)_+$ et $(K - S_T)_+$ ; parité $C - P = S_0 - K \times e^{-r \times T}$ ; positions longues et courtes, stratégies simples.
- **Démonstrations à écrire** : parité par deux portefeuilles qui valent la même chose à l'échéance (absence d'arbitrage).
- **Animation vectorielle** : diagrammes de gain qui se plient au prix d'exercice ; deux portefeuilles qui se superposent.
- **Prérequis** : 7.
- **Examens et cours visés** : FAM sujet 6 ; finance actuarielle I.
- **État** : prévue (placée avant 35 depuis le contrôle du 27/12/2026).

### 61. Évaluer une option : le modèle binomial
- **Compétence visée** : évaluer une option par un arbre binomial.
- **Notions et formules** : $u$, $d$, probabilité risque neutre $q = (e^{r \times h} - d)/(u - d)$ ; portefeuille de réplication $\Delta = (C_u - C_d)/(S \times (u - d))$ ; arbre à plusieurs pas ; option américaine.
- **Démonstrations à écrire** : prix par réplication, puis identité avec l'espérance risque neutre actualisée.
- **Animation vectorielle** : arbre qui pousse pas à pas, valeurs remontées de droite à gauche.
- **Prérequis** : 60.
- **Examens et cours visés** : FAM sujet 6 ; finance actuarielle I.
- **État** : prévue.

### 62. Le modèle de Black-Scholes et les grecques
- **Compétence visée** : évaluer une option européenne par Black-Scholes et la couvrir en delta.
- **Notions et formules** : $C = S_0 \times N(d_1) - K \times e^{-r \times T} \times N(d_2)$, $d_1 = (\ln(S_0/K) + (r + \sigma^2/2) \times T)/(\sigma \times \sqrt{T})$, $d_2 = d_1 - \sigma \times \sqrt{T}$ ; delta, gamma, thêta, véga ; couverture delta.
- **Démonstrations à écrire** : limite de l'arbre binomial quand le pas tend vers 0 (esquisse écrite) ; la démonstration par les équations différentielles stochastiques est en Probabilités 46.
- **Animation vectorielle** : prix de l'option selon $S$, tangente dont la pente est delta.
- **Prérequis** : 61 ; démonstration : Probabilités 46.
- **Examens et cours visés** : FAM sujet 6 ; finance actuarielle II.
- **État** : prévue.

### 35. Problèmes de synthèse type FAM, partie vie
- **Compétence visée** : résoudre en temps limité les problèmes de la partie vie de FAM.
- **Notions et formules** : reprise de 18 à 20, 27 à 34, 106, 107 ; options (60 à 62) et produits (99 à 103) ; méthode : choisir la variable aléatoire, écrire la frise, vérifier par récurrence.
- **Démonstrations à écrire** : chaque solution ligne par ligne, avec renvoi à la vidéo d'origine.
- **Animation vectorielle** : frises et diagrammes d'états de chaque problème.
- **Prérequis** : 18 à 20, 27 à 34, 60 à 62, 99 à 103.
- **Examens et cours visés** : FAM sujets 6 à 10.
- **État** : prévue.

## Bloc A5 à A7 · Assurance non-vie (FAM, partie non-vie, et Exam 5)

### 36. Lois de sinistres de l'assureur : familles, queues, mélanges et transformations
- **Compétence visée** : choisir et transformer une loi de sévérité selon sa queue.
- **Notions et formules** : paramètre d'échelle, de forme ; gamma, lognormale, Weibull, Pareto, Burr ; transformations par multiplication, puissance, exponentiation ; mélanges $f(x) = \int f(x \mid \theta) \times \pi(\theta)\,d\theta$ ; raccordement (splicing) ; existence des moments ; fonction d'excès moyen $e(d) = E[X - d \mid X > d]$, taux de panne.
- **Démonstrations à écrire** : mélange exponentiel-gamma qui donne une Pareto.
- **Animation vectorielle** : queues tracées en échelle logarithmique qui se séparent ; densité mélangée qui se compose.
- **Prérequis** : 10 ; Probabilités 18, 22.
- **Examens et cours visés** : FAM sujet 2 ; ASTAM 1 ; MAS-I A.
- **État** : prévue.

### 37. Par perte ou par paiement : effet d'une franchise sur la fréquence et la sévérité
- **Compétence visée** : distinguer variable par perte et par paiement et ajuster la fréquence.
- **Notions et formules** : $Y^L = (X - d)_+$ ; $Y^P = X - d \mid X > d$ ; $E[Y^P] = E[(X-d)_+]/S(d)$ ; franchise ordinaire et franchise disparaissante ; fréquence des paiements $\nu = S(d)$, nombre de paiements de Poisson $\lambda \times S(d)$ ; ratio d'élimination des pertes et inflation (introduits, détaillés en 110).
- **Démonstrations à écrire** : $E[Y^P] = E[(X - d)_+]/S(d)$ par la définition conditionnelle.
- **Animation vectorielle** : densité tronquée à $d$ qui se renormalise ; flux de pertes filtré par la franchise.
- **Prérequis** : 13, 36.
- **Examens et cours visés** : FAM sujet 1 ; ASTAM 3.
- **État** : prévue.

### 110. Limites accrues, facteurs de franchise, ratio d'élimination des pertes et inflation
- **Compétence visée** : mesurer l'effet d'une franchise, d'une limite et de l'inflation sur le coût d'un contrat.
- **Notions et formules** : $LER(d) = E[X \wedge d]/E[X]$ ; inflation $r$ : $E[((1+r) \times X) \wedge u] = (1+r) \times E[X \wedge u/(1+r)]$ ; facteur de limites accrues $ILF(L) = E[X \wedge L]/E[X \wedge B]$ ; facteur de franchise ; coassurance $\alpha$ et perte maximale couverte $\alpha \times (u - d)$ ; ordre d'application.
- **Démonstrations à écrire** : la formule d'inflation par changement de variable dans $E[\min(\cdot, u)]$.
- **Animation vectorielle** : aire sous la survie découpée en tranches (sous la franchise, couverte, au-delà de la limite) ; tranches qui glissent avec l'inflation.
- **Prérequis** : 37.
- **Examens et cours visés** : FAM 1c ; ASTAM 3b, 3c ; CAS Exam 5 A.4.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 38. Lois de fréquence des classes (a, b, 0) et (a, b, 1)
- **Compétence visée** : reconnaître une loi de fréquence par sa récurrence.
- **Notions et formules** : $p_k / p_{k-1} = a + b/k$ ; Poisson ($a = 0$), binomiale ($a < 0$), binomiale négative ($a > 0$) ; classes tronquée en zéro et modifiée en zéro $p^M_k = ((1 - p^M_0)/(1 - p_0)) \times p_k$.
- **Démonstrations à écrire** : valeurs de $a$ et $b$ pour la Poisson et la binomiale négative.
- **Animation vectorielle** : graphe de $k \times p_k / p_{k-1}$ contre $k$, droite dont la pente révèle la loi.
- **Prérequis** : 9.
- **Examens et cours visés** : FAM sujet 2 ; ASTAM 2.
- **État** : prévue.

### 39. Modèle collectif : loi composée, récurrence de Panjer et approximations
- **Compétence visée** : calculer la loi d'une charge totale, collective ou individuelle.
- **Notions et formules** : Panjer $g_k = \frac{1}{1 - a \times f_0} \times \sum_{j=1}^{k} (a + b \times j/k) \times f_j \times g_{k-j}$ ; convolution ; modèle individuel $S = \sum_{i=1}^n X_i$ ; approximations normale et lognormale ; prime stop-loss $E[(S - d)_+]$.
- **Démonstrations à écrire** : récurrence de Panjer pour la Poisson composée à partir de la fonction génératrice des probabilités.
- **Animation vectorielle** : barres de $g_k$ qui apparaissent une à une, chaque terme de la somme surligné.
- **Prérequis** : 12, 38 ; Probabilités 33.
- **Examens et cours visés** : FAM sujet 2 ; ASTAM 2.
- **État** : prévue.

### 111. Discrétiser une loi de sévérité avant la récurrence de Panjer
- **Compétence visée** : remplacer une sévérité continue par une loi discrète pour appliquer Panjer.
- **Notions et formules** : pas $h$ ; arrondi $f_0 = F(h/2)$, $f_j = F(j \times h + h/2) - F(j \times h - h/2)$ ; appariement local du premier moment : masses aux deux bornes de chaque intervalle qui gardent masse et moyenne ; erreur selon $h$.
- **Démonstrations à écrire** : les deux équations (masse, moment) de l'appariement local, résolues sur un intervalle.
- **Animation vectorielle** : densité découpée en tranches qui se ramassent en bâtons ; pas $h$ qui se resserre.
- **Prérequis** : 39.
- **Examens et cours visés** : ASTAM 2b.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 112. Simulation stochastique actuarielle : charge totale, réassurance et provisions par Monte-Carlo
- **Compétence visée** : simuler un portefeuille et en tirer primes et quantiles avec leur erreur.
- **Notions et formules** : tirer $N$, puis $X_1, \dots, X_N$ par inversion $X = F^{-1}(U)$ ; $\hat E[S] = \frac{1}{R} \times \sum_r S_r$, erreur standard $s / \sqrt{R}$ ; quantile empirique ; prime stop-loss simulée ; graine et reproductibilité ; variables antithétiques ; comparaison avec Panjer (39, 111).
- **Démonstrations à écrire** : intervalle de confiance de l'estimateur de Monte-Carlo par le théorème central limite.
- **Animation vectorielle** : histogramme de $S$ qui se construit tirage après tirage, intervalle qui se resserre en $1/\sqrt{R}$.
- **Prérequis** : 39, 111 ; Statistique 61, 96, 97.
- **Examens et cours visés** : Université (Laval ACT-2001) ; ASTAM 2 ; PA.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 40. Réassurance et prime stop-loss
- **Compétence visée** : répartir un sinistre entre assureur et réassureur et tarifer un traité.
- **Notions et formules** : but de la réassurance, types de traités ; quote-part $\alpha \times X$ ; excédent de sinistre $(X - M)_+$ ; stop-loss sur la charge $E[(S - d)_+] = E[S] - E[S \wedge d]$ ; formule par interpolation entre deux points de la grille.
- **Démonstrations à écrire** : prime stop-loss pour une charge discrète, $E[(S - d)_+] = \sum_{s > d} (s - d) \times P(S = s)$, puis par récurrence sur $d$.
- **Animation vectorielle** : sinistre coupé en deux couches de couleurs différentes ; courbe de la prime stop-loss en fonction de $d$.
- **Prérequis** : 39.
- **Examens et cours visés** : FAM sujets 1 et 2 ; Laval ACT-1000 (réassurance de base).
- **État** : prévue.

### 41. Crédibilité de fluctuation limitée
- **Compétence visée** : décider quel poids donner à l'expérience d'un assuré.
- **Notions et formules** : crédibilité totale $n \ge (z_{(1+p)/2}/k)^2 \times (\sigma^2/\mu^2)$, cas de Poisson $n_0 = (z/k)^2$ ; crédibilité partielle $Z = \sqrt{n/n_F}$ ; prime $Z \times \bar X + (1 - Z) \times M$.
- **Démonstrations à écrire** : seuil de crédibilité totale par l'approximation normale.
- **Animation vectorielle** : curseur $Z$ entre l'expérience et la prime collective.
- **Prérequis** : 12 ; Probabilités 12.
- **Examens et cours visés** : FAM sujet 4 ; MAS-II A ; CAS Exam 5 A.
- **État** : prévue.

### 42. Crédibilité bayésienne et crédibilité de Bühlmann
- **Compétence visée** : calculer une prime bayésienne et la prime de Bühlmann.
- **Notions et formules** : loi a posteriori, prime bayésienne $E[\mu(\Theta) \mid X]$ ; Poisson-gamma ; Bühlmann $Z = n/(n + k)$, $k = E[\mathrm{Var}(X \mid \Theta)]/\mathrm{Var}(E[X \mid \Theta])$ ; crédibilité exacte des familles conjuguées.
- **Démonstrations à écrire** : $Z = n/(n+k)$ par minimisation de l'erreur quadratique d'un estimateur linéaire.
- **Animation vectorielle** : a priori et a posteriori qui se déplacent ; parabole de l'erreur et son minimum.
- **Prérequis** : 41 ; Probabilités 13, 18.
- **Examens et cours visés** : ASTAM 5 ; MAS-II A ; CAS Exam 5 A (étiquette corrigée : pas FAM).
- **État** : prévue.

### 43. Crédibilité de Bühlmann-Straub et estimation empirique
- **Compétence visée** : appliquer Bühlmann avec des expositions inégales et estimer ses paramètres.
- **Notions et formules** : $Z_i = m_i/(m_i + k)$ ; estimateurs non paramétriques de $\mu$, $v$, $a$ ; Bayes empirique semi-paramétrique (Poisson : $\hat v = \hat\mu$) ; équilibrage de la moyenne collective.
- **Démonstrations à écrire** : estimateur sans biais de $v$ dans le cas équilibré.
- **Animation vectorielle** : tableau groupes × années qui se réduit en moyennes, poids $Z_i$ en barres.
- **Prérequis** : 42.
- **Examens et cours visés** : ASTAM 5 ; MAS-II A ; CAS Exam 5 A (étiquette corrigée : pas FAM).
- **État** : prévue.

### 44. Tarification non-vie : exposition, tendance, développement et prime indiquée
- **Compétence visée** : calculer une prime indiquée à partir de données historiques.
- **Notions et formules** : bases d'exposition ; tendance exponentielle $(1 + t)^{\text{durée}}$ ; développement à l'ultime ; méthode de la prime pure $(\text{sinistres} + \text{frais fixes})/(1 - V - Q)$ par exposition ; méthode du ratio de sinistres ; ratio de sinistres attendu. Les données détaillées viennent en 113.
- **Démonstrations à écrire** : identité des deux méthodes quand les données sont cohérentes.
- **Animation vectorielle** : frise des périodes d'expérience et de la période future, flèche de tendance entre leurs milieux.
- **Prérequis** : 13, 39.
- **Examens et cours visés** : FAM sujet 5 ; CAS Exam 5 A.
- **État** : prévue.

### 113. Préparer les données de tarification : années, mise au niveau des primes et indication de taux
- **Compétence visée** : préparer primes et sinistres d'une ligne avant le calcul d'une indication.
- **Notions et formules** : années civile, de police, d'accident, de déclaration ; primes souscrites, acquises, en vigueur ; mise au niveau des taux actuels par la méthode du parallélogramme et par extension des primes ; audit de prime ; frais fixes et variables, profit et aléas ; indication $(LR + F)/(1 - V - Q) - 1$ ; quatre principes de tarification de la CAS.
- **Démonstrations à écrire** : facteur de mise au niveau par aires des parallélogrammes.
- **Animation vectorielle** : carré temps × date d'effet balayé par bandes diagonales ; aires sous chaque niveau de taux calculées en découpant le carré dans un sens puis dans l'autre.
- **Prérequis** : 44.
- **Examens et cours visés** : FAM sujet 5 ; CAS Exam 5 A.1 à A.3.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 114. Différentiels de classification, relativités et rééquilibrage
- **Compétence visée** : réviser une grille de relativités sans changer le niveau global de prime.
- **Notions et formules** : relativité de classe ; méthode de la prime pure et méthode du ratio de sinistres pour les relativités ; effet de compensation (off-balance) $= \sum_c w_c \times R^{\text{ancien}}_c / \sum_c w_c \times R^{\text{nouveau}}_c$ ; rééquilibrage (balancing back) de la prime de base ; franchises et limites dans la grille.
- **Démonstrations à écrire** : facteur de rééquilibrage par égalité des primes totales avant et après.
- **Animation vectorielle** : grille dont les cases changent de hauteur, prime totale gardée constante.
- **Prérequis** : 110, 113.
- **Examens et cours visés** : ASTAM 6e ; CAS Exam 5 A.4.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 45. Provisionnement : triangle de développement et Chain Ladder
- **Compétence visée** : estimer les sinistres ultimes et la provision par Chain Ladder.
- **Notions et formules** : triangle $C_{i,j}$ ; facteurs $\hat f_j = \sum_i C_{i,j+1} / \sum_i C_{i,j}$ ; facteur à l'ultime $\prod_{k \ge j} \hat f_k$ ; provision = ultime − payé ; méthode du ratio de sinistres attendu.
- **Démonstrations à écrire** : facteur moyen pondéré comme moyenne des facteurs individuels pondérée par $C_{i,j}$.
- **Animation vectorielle** : triangle qui se complète diagonale par diagonale.
- **Prérequis** : 44.
- **Examens et cours visés** : FAM sujet 5 ; CAS Exam 5 B.
- **État** : prévue.

### 46. Bornhuetter-Ferguson et Cape Cod
- **Compétence visée** : estimer une provision avec un ratio a priori.
- **Notions et formules** : BF $U = C + (1 - 1/f) \times P \times ELR$ ; Cape Cod : $ELR = \sum C_i / \sum (P_i / f_i)$ ; crédibilité implicite de BF.
- **Démonstrations à écrire** : BF comme moyenne pondérée de Chain Ladder et du ratio attendu, poids $1/f$.
- **Animation vectorielle** : barre de l'ultime séparée en payé, part attendue non déclarée.
- **Prérequis** : 45.
- **Examens et cours visés** : FAM sujet 5 ; CAS Exam 5 B.2.
- **État** : prévue.

### 115. Provisionnement : sinistres en suspens, Berquist-Sherman, Benktander et facteur de queue
- **Compétence visée** : appliquer les autres méthodes de l'Exam 5 et choisir entre elles.
- **Notions et formules** : facteur de queue (ajustement d'une courbe aux facteurs) ; diagnostics (ratios payé sur déclaré, fréquences de règlement) ; développement des sinistres en suspens ; ajustements de Berquist-Sherman des provisions dossier par dossier et de la vitesse de règlement ; Benktander $U_{GB} = C + (1 - 1/f) \times U_{BF}$ ; fréquence-sévérité déterministe.
- **Démonstrations à écrire** : Benktander comme second pas d'une itération de BF, et limite Chain Ladder.
- **Animation vectorielle** : facteurs de développement prolongés par une courbe ; itérations qui convergent vers Chain Ladder.
- **Prérequis** : 46.
- **Examens et cours visés** : CAS Exam 5 B.1, B.2.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 116. Frais de règlement, sauvetage et subrogation, réassurance et contrôle réel contre attendu
- **Compétence visée** : compléter une provision par les frais, les recouvrements et la réassurance, puis la contrôler.
- **Notions et formules** : frais imputables (ALAE) et non imputables (ULAE), sigles à l'écran seulement ; méthode classique du ratio payé sur payé pour les frais non imputables ; triangles de sauvetage et de subrogation ; provisions brutes, cédées, nettes ; contrôle réel contre attendu entre deux évaluations.
- **Démonstrations à écrire** : provision des frais non imputables par la méthode classique, étape par étape.
- **Animation vectorielle** : barre de provision décomposée en couches (sinistres, frais, recouvrements, part cédée).
- **Prérequis** : 115.
- **Examens et cours visés** : CAS Exam 5 B.3.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 47. Estimer avec des données tronquées et censurées
- **Compétence visée** : écrire la vraisemblance de données tronquées, censurées ou groupées.
- **Notions et formules** : troncature à gauche $f(x)/S(d)$ ; censure à droite $S(u)$ ; données groupées $F(c_j) - F(c_{j-1})$ ; Kaplan-Meier (rappel) ; estimateur de l'exponentielle avec censure.
- **Démonstrations à écrire** : estimateur de l'exponentielle tronquée et censurée, $\hat\theta = \sum (x_i - d_i)/\text{nombre de valeurs non censurées}$.
- **Animation vectorielle** : axe des montants avec zones tronquées et censurées ombrées.
- **Prérequis** : 15, 37.
- **Examens et cours visés** : FAM sujet 3 ; ASTAM 4 ; MAS-I B.
- **État** : prévue.

### 48. Problèmes de synthèse type FAM, partie non-vie
- **Compétence visée** : résoudre en temps limité les problèmes non-vie de FAM.
- **Notions et formules** : reprise de 36 à 47, 110, 113 ; options (60 à 62).
- **Démonstrations à écrire** : chaque solution ligne par ligne, avec renvoi.
- **Animation vectorielle** : graphes de paiement et triangles de chaque problème.
- **Prérequis** : 36 à 47, 60 à 62, 110.
- **Examens et cours visés** : FAM sujets 1 à 6.
- **État** : prévue.

## Bloc après FAM · ASTAM et ALTAM

### 49. Mesures de risque : VaR, TVaR et valeurs extrêmes
- **Compétence visée** : calculer VaR et TVaR et juger une mesure de risque.
- **Notions et formules** : $VaR_p(X) = \pi_p$ ; $TVaR_p(X) = E[X \mid X > \pi_p] = \pi_p + e(\pi_p)$ ; propriétés d'une mesure cohérente (invariance par translation, homogénéité positive, sous-additivité, monotonie) ; VaR non sous-additive ; Pareto généralisée et valeurs extrêmes (renvoi à Statistique 89).
- **Démonstrations à écrire** : $TVaR_p = \frac{1}{1-p} \times \int_p^1 VaR_u\,du$ pour une loi continue.
- **Animation vectorielle** : densité avec le quantile qui glisse et la queue ombrée ; aire sous la fonction quantile.
- **Prérequis** : 36 ; Statistique 89.
- **Examens et cours visés** : FAM sujet 2 ; ASTAM 1 ; CAS Exam 9.
- **État** : prévue.

### 50. Théorie de la ruine : modèle de Cramér-Lundberg et coefficient d'ajustement
- **Compétence visée** : mesurer la probabilité de ruine d'un assureur.
- **Notions et formules** : surplus $U(t) = u + c \times t - S(t)$ ; chargement de sécurité $\theta$ ; coefficient d'ajustement $R$ solution de $\lambda + c \times R = \lambda \times M_X(R)$ ; inégalité de Lundberg $\psi(u) \le e^{-R \times u}$ ; cas exponentiel exact $\psi(u) = \frac{1}{1+\theta} \times e^{-\theta \times u/((1+\theta) \times \mu)}$.
- **Démonstrations à écrire** : coefficient d'ajustement pour des sinistres exponentiels.
- **Animation vectorielle** : trajectoires du surplus qui montent et chutent, part qui passe sous zéro.
- **Prérequis** : 39 ; Probabilités 39.
- **Examens et cours visés** : Université (Laval ACT-7117 en master, cours de théorie du risque) ; MAS-I A (processus de Poisson).
- **État** : prévue.

### 51. Choisir un modèle de sinistres : vraisemblance, AIC, BIC et validation
- **Compétence visée** : comparer plusieurs modèles ajustés et en retenir un.
- **Notions et formules** : test du rapport de vraisemblance $2 \times (\ell_1 - \ell_0) \sim \chi^2$ ; AIC $= -2 \times \ell + 2 \times p$ ; BIC $= -2 \times \ell + p \times \ln n$ ; graphiques de diagnostic ; estimation bayésienne des lois de sévérité, fréquence et charge.
- **Démonstrations à écrire** : statistique du rapport de vraisemblance pour une exponentielle contre une gamma.
- **Animation vectorielle** : tableau de critères qui se remplit et classe les modèles.
- **Prérequis** : 17, 47.
- **Examens et cours visés** : ASTAM 4.
- **État** : prévue.

### 52. Tarifer avec des modèles linéaires généralisés
- **Compétence visée** : construire un tarif multiplicatif par un modèle linéaire généralisé.
- **Notions et formules** : famille exponentielle, lien logarithmique $\ln \mu_i = \beta_0 + \sum_j \beta_j \times x_{ij}$, relativités $e^{\beta_j}$ ; décalage (offset) $\ln(\text{exposition})$ ; Poisson pour la fréquence, gamma pour la sévérité, Tweedie pour la prime pure ; déviance.
- **Démonstrations à écrire** : relativité multiplicative $e^{\beta_j}$ à partir du lien logarithmique.
- **Animation vectorielle** : grille de relativités issue des coefficients, barres qui se multiplient.
- **Prérequis** : 44 ; Statistique 58, 59.
- **Examens et cours visés** : CAS Exam 5 A (lecture de modèles linéaires généralisés), Exam 8 ; MAS-I C ; PA.
- **État** : prévue.

### 53. Incertitude des provisions : modèle de Mack et bootstrap
- **Compétence visée** : mesurer l'incertitude d'une provision Chain Ladder.
- **Notions et formules** : hypothèses de Mack $E[C_{i,j+1} \mid C_{i,j}] = f_j \times C_{i,j}$, $\mathrm{Var}(C_{i,j+1} \mid C_{i,j}) = \sigma_j^2 \times C_{i,j}$ ; erreur quadratique de prédiction ; bootstrap des résidus.
- **Démonstrations à écrire** : estimateur sans biais de $f_j$ sous les hypothèses de Mack.
- **Animation vectorielle** : distribution de la provision bootstrap qui se construit.
- **Prérequis** : 46 ; Statistique 61.
- **Examens et cours visés** : ASTAM 6 ; CAS Exam 7.
- **État** : prévue.

### 117. Provisionnement statistique : Poisson, Poisson surdispersé, fréquence-sévérité et méthode bayésienne
- **Compétence visée** : poser un modèle statistique de provision et en tirer une erreur de prédiction.
- **Notions et formules** : incréments $X_{i,j} \sim$ Poisson$(\alpha_i \times \beta_j)$ ; estimation par maximum de vraisemblance égale à Chain Ladder ; Poisson surdispersé $\mathrm{Var}(X_{i,j}) = \phi \times E[X_{i,j}]$ ; modèle linéaire généralisé avec effets ligne et colonne ; fréquence-sévérité stochastique ; méthode bayésienne avec a priori sur le ratio attendu, lien avec BF.
- **Démonstrations à écrire** : égalité des ultimes Poisson et Chain Ladder sur un triangle 3 × 3 (sommes par ligne et par colonne).
- **Animation vectorielle** : triangle où les sommes par ligne puis par colonne se calculent dans les deux ordres et donnent les mêmes ultimes.
- **Prérequis** : 52, 53 ; Statistique 58, 70.
- **Examens et cours visés** : ASTAM 6a, 6b ; CAS Exam 7.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 118. Mortalité d'expérience : exposition, Nelson-Aalen, graduation et rapport réel sur attendu
- **Compétence visée** : construire une table d'expérience à partir des données d'un portefeuille.
- **Notions et formules** : exposition centrale $E^c_x$ et initiale ; $\hat\mu_x = d_x / E^c_x$, $\hat q_x \approx 1 - e^{-\hat\mu_x}$ ; Nelson-Aalen $\hat H(t) = \sum_{t_j \le t} d_j / r_j$, $\hat S(t) = e^{-\hat H(t)}$ ; graduation (Whittaker-Henderson, Gompertz-Makeham ajusté) ; tests de signes et de lissage ; rapport réel sur attendu $\sum d_x / \sum E_x \times q^{\text{std}}_x$ ; hétérogénéité.
- **Démonstrations à écrire** : $\hat\mu = d / E^c$ comme estimateur du maximum de vraisemblance à force constante (renvoi à 108).
- **Animation vectorielle** : taux bruts en points qui sautent, courbe graduée qui les lisse ; escalier de Nelson-Aalen.
- **Prérequis** : 18, 28, 47 ; Statistique 80.
- **Examens et cours visés** : Université (Waterloo ACTSC 454) ; ALTAM 1a.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 54. Tables prospectives et amélioration de la mortalité : le modèle de Lee-Carter
- **Compétence visée** : projeter la mortalité future par le modèle de Lee-Carter.
- **Notions et formules** : $\ln m_{x,t} = a_x + b_x \times k_t + \varepsilon_{x,t}$, contraintes $\sum_x b_x = 1$, $\sum_t k_t = 0$ ; estimation par décomposition en valeurs singulières ; $k_t$ marche aléatoire avec dérive ; échelles d'amélioration ; tables par génération.
- **Démonstrations à écrire** : $\hat a_x = $ moyenne en $t$ de $\ln m_{x,t}$, conséquence de $\sum_t k_t = 0$.
- **Animation vectorielle** : surface $\ln m_{x,t}$ en perspective qui tourne ; projection de $k_t$ avec cône d'incertitude.
- **Prérequis** : 28, 118.
- **Examens et cours visés** : Université, master (Waterloo ACTSC 454) ; étiquette corrigée : pas ALTAM.
- **État** : prévue.

### 55. Profit testing : flux, marges et valeur actuelle des profits
- **Compétence visée** : faire un profit test d'un contrat vie.
- **Notions et formules** : profit par contrat en vigueur $Pr_t = ({}_{t-1}V + P - E) \times (1+i) - q \times S - p \times {}_tV$ ; signature de profit $\Pi_t = {}_{t-1}p_x \times Pr_t$ ; vecteur de profit ; VAN au taux de rendement exigé ; TRI ; marge de profit ; provisions fixées par profit testing (mise à zéro des profits négatifs).
- **Démonstrations à écrire** : passage du vecteur de profit à la signature de profit.
- **Animation vectorielle** : barres de profit annuelles, positives puis négatives, cumul actualisé.
- **Prérequis** : 32.
- **Examens et cours visés** : ALTAM 4.
- **État** : prévue.

### 119. Gains par source et délai de récupération actualisé
- **Compétence visée** : expliquer l'écart entre profit réel et profit attendu, source par source.
- **Notions et formules** : gain total $= ({}_{t-1}V + P - E') \times (1 + i') - q' \times (S + E'_S) - p' \times {}_tV$ moins le gain attendu ; décomposition intérêt, frais, mortalité, rachats ; dépendance à l'ordre d'attribution ; délai de récupération actualisé : premier $m$ tel que $\sum_{t \le m} \Pi_t \times v^t \ge 0$.
- **Démonstrations à écrire** : somme des gains par source égale au gain total, en changeant une hypothèse à la fois.
- **Animation vectorielle** : diagramme en cascade du gain total, une marche par source, dans deux ordres d'attribution.
- **Prérequis** : 32, 55.
- **Examens et cours visés** : ALTAM 4b, 4c.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 120. Assurance vie universelle : valeur de compte, types A et B et garanties de non-déchéance
- **Compétence visée** : faire avancer la valeur de compte d'un contrat de vie universelle et en tester la rentabilité.
- **Notions et formules** : $AV_t = (AV_{t-1} + P_t - E_t - CoI_t) \times (1 + i^c_t)$ ; coût de l'assurance $CoI_t = q^*_{x+t-1} \times v_q \times NAR_t$ ; type A : capital $FA$ constant, $NAR = FA - AV_t$ ; type B : capital $FA + AV_t$, $NAR = FA$ ; corridor ; valeur de rachat $AV_t - SC_t$ ; garantie de non-déchéance et sa provision ; profit test sous meilleure estimation et sous stress.
- **Démonstrations à écrire** : récurrence de type A résolue pour $AV_t$, le $NAR$ dépendant de $AV_t$.
- **Animation vectorielle** : compte qui se remplit (primes, intérêt) et se vide (frais, coût de l'assurance) ; capital décès des types A et B tracés ensemble.
- **Prérequis** : 55, 99, 119.
- **Examens et cours visés** : ALTAM 6 ; Laval ACT-1000.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 122. Laboratoire 2 en tableur et en R : vie et non-vie
- **Compétence visée** : construire en Excel et en R les modèles vie et non-vie et les documenter.
- **Notions et formules** : table de mortalité, primes, provisions récursives ; profit test complet ; triangle, Chain Ladder, BF ; simulation d'une charge totale ; contrôle des fichiers (sommes de contrôle, tests unitaires simples), documentation.
- **Démonstrations à écrire** : aucune ; chaque calcul relié à la formule de sa vidéo.
- **Animation vectorielle** : graphiques produits par le code (provision, signature de profit, triangle complété).
- **Prérequis** : 46, 55, 112, 120 ; Statistique 93, 94.
- **Examens et cours visés** : UQAM ACT3035, Montréal ACT 3282 ; Capstone ICA ; CAS PCPA.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 56. Mathématiques des régimes de retraite : prestations définies, salaires et coût normal
- **Compétence visée** : calculer le passif actuariel et le coût normal d'un régime de retraite.
- **Notions et formules** : taux de remplacement ; régimes salaire final, moyenne de carrière, moyenne de carrière revalorisée ; taux de cotisation d'un régime à cotisations définies pour un taux cible ; table de service, échelle de salaires $s_y / s_x$ ; droits acquis, sortie anticipée ; méthodes des unités de crédit projetées (PUC) et traditionnelles (TUC).
- **Démonstrations à écrire** : coût normal PUC égal à la valeur actuelle de la prestation acquise dans l'année.
- **Animation vectorielle** : carrière en frise, prestation qui se construit année de service après année.
- **Prérequis** : 34.
- **Examens et cours visés** : ALTAM 5 ; FAM sujet 7.
- **État** : prévue.

### 57. Rentes variables et garanties : les options cachées dans les contrats
- **Compétence visée** : évaluer et couvrir une garantie de rente variable.
- **Notions et formules** : garanties minimales au décès, à l'échéance, de revenu, de retrait (GMDB, GMMB, GMIB, GMWB, sigles à l'écran) ; GMMB comme option de vente $E^Q[e^{-r \times T} \times (G - F_T)_+] \times {}_Tp_x$ ; couverture delta ; coût du rééquilibrage en temps discret ; profit test des contrats indiciels.
- **Démonstrations à écrire** : valeur d'une GMMB par Black-Scholes (renvoi à 62).
- **Animation vectorielle** : fonds qui fluctue et plancher garanti ; couverture qui se rééquilibre par marches.
- **Prérequis** : 55, 61.
- **Examens et cours visés** : ALTAM 7.
- **État** : prévue.

### 58. Problèmes de synthèse type ALTAM
- **Compétence visée** : réussir les questions écrites d'ALTAM.
- **Notions et formules** : reprise de 32 à 34, 55 à 57, 106, 108, 109, 118 à 120 ; réponses rédigées et justifiées.
- **Démonstrations à écrire** : chaque solution rédigée comme à l'examen.
- **Animation vectorielle** : diagrammes d'états et frises des problèmes.
- **Prérequis** : 32 à 34, 54 à 57, 106, 108, 109, 119, 120.
- **Examens et cours visés** : ALTAM sujets 1 à 7.
- **État** : prévue.

### 59. Problèmes de synthèse type ASTAM
- **Compétence visée** : réussir les questions écrites d'ASTAM.
- **Notions et formules** : reprise de 41 à 43, 47, 49 à 53, 110, 111, 114, 117.
- **Démonstrations à écrire** : chaque solution rédigée comme à l'examen.
- **Animation vectorielle** : graphes de paiement, triangles et densités des problèmes.
- **Prérequis** : 41 à 43, 47, 49 à 53, 110, 111, 114, 117.
- **Examens et cours visés** : ASTAM sujets 1 à 6.
- **État** : prévue.

## Bloc finance actuarielle (suite)

### 63. Couvrir un risque de marché : couverture delta et adossement dynamique
- **Compétence visée** : couvrir une option ou une garantie et mesurer l'erreur de couverture.
- **Notions et formules** : portefeuille $\Delta \times S + B$ ; rééquilibrage à chaque pas ; erreur de couverture en temps discret ; gamma et coût de couverture ; adossement dynamique actif-passif.
- **Démonstrations à écrire** : valeur du portefeuille de couverture sur un pas, écart à l'option au second ordre (gamma).
- **Animation vectorielle** : trajectoire de l'action, delta qui suit, erreur cumulée qui grandit quand le pas s'allonge.
- **Prérequis** : 62.
- **Examens et cours visés** : finance actuarielle II ; ALTAM 7.
- **État** : prévue.

## Bloc solvabilité, cadre canadien, retraite et assurance collective

### 64. Capital et solvabilité : capital économique et agrégation des risques
- **Compétence visée** : calculer un capital requis et agréger des risques.
- **Notions et formules** : capital économique $= VaR_{99,5\%}$ ou $TVaR$ de la perte ; agrégation par matrice de corrélation $\sqrt{\sum_{i,j} \rho_{ij} \times C_i \times C_j}$ ; diversification ; copules (renvoi à Statistique 76).
- **Démonstrations à écrire** : formule d'agrégation à partir de la variance d'une somme de pertes normales.
- **Animation vectorielle** : blocs de capital qui s'emboîtent, gain de diversification visible.
- **Prérequis** : 49 ; Statistique 76.
- **Examens et cours visés** : Université (mathématiques de la solvabilité) ; CAS Exam 9 C, D.
- **État** : prévue.

### 65. IFRS 17 : mesurer un contrat d'assurance et sa marge sur services contractuels
- **Compétence visée** : mesurer un groupe de contrats selon IFRS 17.
- **Notions et formules** : flux de trésorerie d'exécution, ajustement pour risque non financier, marge sur services contractuels (CSM), unités de couverture ; approche par répartition des primes ; contrats déficitaires.
- **Démonstrations à écrire** : déroulement de la marge sur services contractuels d'une année à l'autre.
- **Animation vectorielle** : bilan d'un contrat en blocs empilés qui se libèrent au fil des périodes.
- **Prérequis** : 31, 45.
- **Examens et cours visés** : CAS Exam 6C C ; pratique.
- **État** : prévue.

### 66. Le cadre canadien : TSAV, TCM et normes de l'Institut canadien des actuaires
- **Compétence visée** : situer les exigences canadiennes de capital et le rôle de l'actuaire désigné.
- **Notions et formules** : test de suffisance du capital des sociétés d'assurance vie (TSAV) et test du capital minimal (TCM), sigles à l'écran ; ratio total ; tests de résistance, examen de la santé financière (FCT), ORSA ; opinion de l'actuaire désigné ; réserves pour tremblement de terre ; Facility Association, régimes de répartition des risques, régimes publics d'indemnisation automobile ; Loi sur les sociétés d'assurances ; normes de pratique de l'ICA.
- **Démonstrations à écrire** : ratio de capital sur un bilan simplifié d'Actu-Basics Assurance (entreprise fictive).
- **Animation vectorielle** : capital disponible contre capital requis, jauge du ratio.
- **Prérequis** : 64.
- **Examens et cours visés** : CAS Exam 6C A, B, C ; pratique.
- **État** : prévue.

### 67. Gestion des risques d'entreprise et ORSA
- **Compétence visée** : décrire un cadre de gestion des risques d'entreprise.
- **Notions et formules** : cartographie des risques, appétit et tolérance, indicateurs, trois lignes de défense ; évaluation interne des risques et de la solvabilité (ORSA) ; scénarios et tests de résistance.
- **Démonstrations à écrire** : aucune ; scénario de résistance chiffré sur Actu-Basics Assurance (entreprise fictive).
- **Animation vectorielle** : carte fréquence × gravité des risques qui se remplit.
- **Prérequis** : 64.
- **Examens et cours visés** : pratique ; CAS Exam 9 D ; Waterloo ACTSC 445.
- **État** : prévue.

### 68. Régimes de retraite au Canada : capitalisation, solvabilité et IAS 19
- **Compétence visée** : lire une évaluation de régime de retraite canadien.
- **Notions et formules** : évaluation de capitalisation (continuité) et de solvabilité ; déficit, amortissement des déficits ; IAS 19 (obligation au titre des prestations définies) ; méthodes de coût (renvoi à 56).
- **Démonstrations à écrire** : paiement spécial d'amortissement d'un déficit par une annuité (renvoi à 3).
- **Animation vectorielle** : actif et passif du régime au fil des années, déficit comblé par versements.
- **Prérequis** : 56.
- **Examens et cours visés** : Université (cours de retraite) ; FSA RET (introduction).
- **État** : prévue.

### 69. Assurance collective : invalidité, santé et assurance vie de groupe
- **Compétence visée** : tarifer un contrat collectif et utiliser l'expérience du groupe.
- **Notions et formules** : tarification collective par manuel et par expérience ; provisions d'invalidité ; crédibilité appliquée au groupe ; renouvellement.
- **Démonstrations à écrire** : prime de renouvellement mêlant expérience et manuel par crédibilité (renvoi à 41).
- **Animation vectorielle** : barres manuel, expérience et prime retenue.
- **Prérequis** : 34, 44.
- **Examens et cours visés** : Université (assurance collective) ; FSA GH (introduction).
- **État** : prévue.

## Bloc économie, comptabilité et finance (VEE)

### 70. Microéconomie pour l'actuaire : offre, demande, assurance et sélection adverse
- **Compétence visée** : appliquer la microéconomie aux marchés d'assurance.
- **Notions et formules** : offre, demande, équilibre, élasticité ; utilité espérée, aversion au risque, prime maximale $u(w - G) = E[u(w - X)]$ ; sélection adverse, aléa moral.
- **Démonstrations à écrire** : prime maximale d'un assuré à utilité exponentielle.
- **Animation vectorielle** : courbe d'utilité concave, corde et écart qui donne la prime de risque.
- **Prérequis** : 1.
- **Examens et cours visés** : VEE Économie.
- **État** : prévue.

### 71. Macroéconomie : inflation, croissance, taux directeurs et cycle
- **Compétence visée** : relier les grandeurs macroéconomiques aux taux et aux sinistres.
- **Notions et formules** : produit intérieur brut (sigle à l'écran), inflation, chômage ; politique monétaire et taux directeur ; cycle ; effet sur les taux d'intérêt et les coûts de sinistres.
- **Démonstrations à écrire** : aucune ; calcul d'un taux réel (renvoi à 25).
- **Animation vectorielle** : séries chronologiques tracées point par point.
- **Prérequis** : 25.
- **Examens et cours visés** : VEE Économie.
- **État** : prévue.

### 72. Comptabilité : lire le bilan et le compte de résultat d'un assureur
- **Compétence visée** : lire les états financiers d'un assureur.
- **Notions et formules** : actif, passif, capitaux propres ; provisions techniques ; produits et charges ; ratio combiné $=$ ratio de sinistres $+$ ratio de frais.
- **Démonstrations à écrire** : ratio combiné et résultat technique d'Actu-Basics Assurance (entreprise fictive).
- **Animation vectorielle** : bilan en deux colonnes qui s'équilibre.
- **Prérequis** : 1.
- **Examens et cours visés** : VEE Comptabilité et finance.
- **État** : prévue.

### 73. Finance d'entreprise : coût du capital, modèle d'évaluation des actifs financiers et choix d'investissement
- **Compétence visée** : choisir un investissement à l'aide du coût du capital.
- **Notions et formules** : coût moyen pondéré du capital $= w_D \times r_D \times (1 - \tau) + w_E \times r_E$ ; modèle d'évaluation des actifs financiers $E[R_i] = r_f + \beta_i \times (E[R_M] - r_f)$ ; VAN d'un projet.
- **Démonstrations à écrire** : $\beta_i = \mathrm{Cov}(R_i, R_M)/\mathrm{Var}(R_M)$ comme pente de régression.
- **Animation vectorielle** : droite de marché des titres, titres placés au-dessus ou en dessous.
- **Prérequis** : 6, 72.
- **Examens et cours visés** : VEE Comptabilité et finance.
- **État** : prévue.

### 123. Théorie du portefeuille et investissements : Markowitz, frontière efficiente et couverture
- **Compétence visée** : construire un portefeuille efficient et couvrir un risque de prix ou de change.
- **Notions et formules** : $E[R_p] = \sum_i w_i \times E[R_i]$ ; $\sigma_p^2 = w_1^2 \times \sigma_1^2 + w_2^2 \times \sigma_2^2 + 2 \times w_1 \times w_2 \times \rho \times \sigma_1 \times \sigma_2$ ; portefeuille de variance minimale ; frontière efficiente ; droite de marché des capitaux, ratio de Sharpe $(E[R_p] - r_f)/\sigma_p$ ; efficience des marchés ; ratio de couverture $h^* = \rho \times \sigma_S / \sigma_F$ ; risque de change.
- **Démonstrations à écrire** : poids du portefeuille de variance minimale à deux actifs par dérivation.
- **Animation vectorielle** : nuage de portefeuilles qui dessine la frontière ; droite tangente issue de $r_f$.
- **Prérequis** : 60, 73.
- **Examens et cours visés** : Université (Laval ACT-1006, ACT-2011 ; Montréal ACT 2243, ACT 3253 ; Waterloo ACTSC 372) ; FSA INV 101.
- **État** : prévue (ajout du contrôle du 27/12/2026).

## Bloc pratique et métier

### 74. Projet de tarification sur données en Python ou en R
- **Compétence visée** : mener un projet de tarification de bout en bout et le rendre comme au Capstone.
- **Notions et formules** : nettoyage, exploration, modèle linéaire généralisé de fréquence et de sévérité, validation, grille de tarif ; rendu en R et en Excel, rapport écrit.
- **Démonstrations à écrire** : aucune ; chaque choix de modèle justifié.
- **Animation vectorielle** : graphiques d'exploration et de validation produits par le code.
- **Prérequis** : 52 ; Statistique 93, 94.
- **Examens et cours visés** : PA, ATPA ; Capstone ICA (section court terme) ; CAS PCPA (projet).
- **État** : prévue.

### 75. Professionnalisme, déontologie et communication de l'actuaire
- **Compétence visée** : appliquer les règles de déontologie à un cas concret.
- **Notions et formules** : règles de déontologie de l'ICA, normes de pratique, conflit d'intérêts, confidentialité, qualification, divulgation.
- **Démonstrations à écrire** : aucune ; trois cas résolus.
- **Animation vectorielle** : arbre de décision d'un cas de déontologie.
- **Prérequis** : 1.
- **Examens et cours visés** : SOA APC ; CAS cours de professionnalisme ; Module ACIA 1.
- **État** : prévue.

### 124. Communication actuarielle : note technique, rapport et présentation à un non-spécialiste
- **Compétence visée** : rédiger un rapport actuariel clair et présenter un résultat à un non-spécialiste.
- **Notions et formules** : public, objectif, message principal d'abord ; structure (résumé, données, hypothèses, méthodes, résultats, limites, sensibilités) ; note de tarification ; lettre d'opinion ; un chiffre, un graphique, une incertitude ; normes sur les communications actuarielles (ICA, ASOP 41).
- **Démonstrations à écrire** : aucune ; réécriture commentée du rapport de la vidéo 74.
- **Animation vectorielle** : graphique trop chargé qui se simplifie étape par étape.
- **Prérequis** : 74, 75.
- **Examens et cours visés** : Module ACIA 1 ; FSA DMAC ; SOA FAP ; CAS Exam 5 B.3 ; SFU ACMA 360W.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 125. Préparer le Capstone de l'ICA et le PCPA de la CAS : projet long terme et méthode de l'examen ouvert
- **Compétence visée** : réussir un examen ouvert avec rendu en R, en Excel et en texte.
- **Notions et formules** : format du Capstone (section commune de 4 h, section spécialisée de 2 h, court terme ou long terme) ; format du PCPA (examen de 2 h, projet de deux semaines) ; projet long terme : prime, provision et profit test d'un contrat d'Actu-Basics Assurance (entreprise fictive) ; gestion du temps, documentation, hypothèses justifiées.
- **Démonstrations à écrire** : aucune ; corrigé commenté d'une épreuve type.
- **Animation vectorielle** : minuterie de l'épreuve et plan de réponse qui se construit.
- **Prérequis** : 74, 122, 124.
- **Examens et cours visés** : Capstone ICA ; CAS PCPA.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 76. Projet de fin de parcours : le contrat d'épargne-pension de Marvette, de la tarification à la solvabilité
- **Compétence visée** : réunir tout le parcours sur un seul contrat.
- **Notions et formules** : épargne-pension de 100 € par mois de 30 à 65 ans à 4 % (fil rouge, DEC-020) chez Actu-Basics Assurance (entreprise fictive) : valeur acquise, rente, prime, provision, profit test, capital, IFRS 17, rapport.
- **Démonstrations à écrire** : chaque étape écrite avec renvoi à la vidéo d'origine.
- **Animation vectorielle** : frise de vie du contrat qui réunit les animations du parcours.
- **Prérequis** : 1 à 75 et 95 à 125.
- **Examens et cours visés** : synthèse du baccalauréat.
- **État** : prévue.

# Volet master : actuariat avancé

### 77. Ordres stochastiques et comparaison des risques
- **Compétence visée** : comparer deux risques par un ordre stochastique.
- **Notions et formules** : dominance stochastique $F_X(t) \ge F_Y(t)$ pour tout $t$ ; ordre stop-loss $E[(X-d)_+] \le E[(Y-d)_+]$ ; ordre convexe ; lien avec les primes et l'aversion au risque.
- **Démonstrations à écrire** : ordre convexe à moyennes égales équivaut à l'ordre stop-loss.
- **Animation vectorielle** : fonctions de répartition qui ne se croisent pas ; courbes de primes stop-loss emboîtées.
- **Prérequis** : 49 ; Probabilités 28.
- **Examens et cours visés** : maîtrise (Laval ACT-7117).
- **État** : prévue.

### 78. Dépendance des risques en assurance : copules, agrégation et risque systémique
- **Compétence visée** : modéliser la dépendance entre risques et agréger avec une copule.
- **Notions et formules** : théorème de Sklar $F(x,y) = C(F_X(x), F_Y(y))$ ; copules gaussienne, de Student, de Clayton, de Gumbel ; dépendance de queue ; comonotonie ; agrégation par simulation.
- **Démonstrations à écrire** : borne comonotone de la VaR d'une somme.
- **Animation vectorielle** : nuages de points sur le carré unité qui se déforment d'une copule à l'autre ; probabilité d'un coin du carré calculée par double intégrale dans les deux ordres.
- **Prérequis** : 64 ; Statistique 76.
- **Examens et cours visés** : maîtrise (Laval ACT-7120) ; CAS Exam 9 C.
- **État** : prévue.

### 79. Mortalité stochastique : modèle de Cairns-Blake-Dowd et risque de longévité
- **Compétence visée** : modéliser le risque de longévité et en mesurer l'effet sur une rente.
- **Notions et formules** : $\mathrm{logit}\,q_{x,t} = \kappa^{(1)}_t + \kappa^{(2)}_t \times (x - \bar x)$ ; projection des $\kappa$ ; risque de longévité systématique contre idiosyncratique ; obligations de longévité.
- **Démonstrations à écrire** : variance d'un portefeuille de rentes : la part idiosyncratique diminue en $1/n$, pas la part systématique.
- **Animation vectorielle** : éventail de trajectoires de mortalité ; surface âge × année en perspective.
- **Prérequis** : 54 ; Statistique 137.
- **Examens et cours visés** : maîtrise ; FSA ILA, RET (introduction).
- **État** : prévue.

### 80. Évaluation cohérente avec le marché des passifs d'assurance et des options cachées
- **Compétence visée** : évaluer un passif d'assurance sous une mesure risque neutre.
- **Notions et formules** : mesure risque neutre, numéraire ; garanties de taux, options de rachat ; marge de risque ; évaluation par simulation.
- **Démonstrations à écrire** : valeur d'une garantie de taux comme option sur obligation.
- **Animation vectorielle** : scénarios risque neutre en éventail, valeur moyenne actualisée qui converge.
- **Prérequis** : 57, 62 ; Probabilités 54.
- **Examens et cours visés** : maîtrise ; FSA ILA, CFE.
- **État** : prévue.

### 81. Solvabilité II : meilleure estimation, formule standard et modèle interne
- **Compétence visée** : calculer le capital de solvabilité requis selon la formule standard.
- **Notions et formules** : meilleure estimation, marge de risque (coût du capital de 6 %) ; capital de solvabilité requis $= VaR_{99,5\%}$ sur un an ; modules et matrice de corrélation ; modèle interne.
- **Démonstrations à écrire** : marge de risque par la méthode du coût du capital.
- **Animation vectorielle** : pyramide des modules qui s'agrègent.
- **Prérequis** : 64, 80.
- **Examens et cours visés** : maîtrise (masters européens) ; titre CERA.
- **État** : prévue.

### 82. Générateurs de scénarios économiques et gestion actif-passif stochastique
- **Compétence visée** : projeter actif et passif sous des scénarios économiques.
- **Notions et formules** : générateur réaliste et risque neutre ; modèles de taux, d'actions, d'inflation ; projection du surplus ; stratégies d'investissement.
- **Démonstrations à écrire** : cohérence d'un générateur risque neutre par le test de martingale.
- **Animation vectorielle** : faisceau de scénarios ; distribution du surplus à l'horizon.
- **Prérequis** : 23, 83.
- **Examens et cours visés** : maîtrise ; FSA CP 351 (introduction).
- **État** : prévue.

### 83. Modèles de taux d'intérêt : Vasicek, Cox-Ingersoll-Ross, Hull-White et modèle de marché
- **Compétence visée** : évaluer des obligations et des options de taux dans un modèle de taux court.
- **Notions et formules** : Vasicek $dr = a \times (b - r)\,dt + \sigma\,dW$ ; Cox-Ingersoll-Ross $dr = a \times (b - r)\,dt + \sigma \times \sqrt{r}\,dW$ ; prix affine $P(t,T) = A(t,T) \times e^{-B(t,T) \times r_t}$ ; Hull-White calé sur la courbe ; modèle de marché (formule de Black).
- **Démonstrations à écrire** : $B(t,T) = (1 - e^{-a \times (T-t)})/a$ dans Vasicek.
- **Animation vectorielle** : trajectoires de taux qui reviennent vers $b$ ; courbe des taux qui se forme.
- **Prérequis** : 62 ; théorie : Probabilités 55.
- **Examens et cours visés** : maîtrise (Laval ACT-7120) ; FSA INV 201.
- **État** : prévue.

### 84. Risque de crédit et dérivés de crédit
- **Compétence visée** : évaluer un risque de défaut et un contrat d'échange sur défaut.
- **Notions et formules** : modèle structurel de Merton ; modèle à intensité, survie $e^{-\int \lambda\,ds}$ ; écart de crédit $\approx \lambda \times (1 - R)$ ; contrat d'échange sur défaut.
- **Démonstrations à écrire** : écart de crédit d'une obligation zéro-coupon à intensité constante.
- **Animation vectorielle** : valeur de l'entreprise qui touche la barrière de défaut.
- **Prérequis** : 83 ; Probabilités 52.
- **Examens et cours visés** : maîtrise ; FSA INV, CFE.
- **État** : prévue.

### 85. Réassurance avancée et transfert alternatif de risque : obligations catastrophe et titrisation
- **Compétence visée** : comparer réassurance et transfert vers les marchés.
- **Notions et formules** : traités en couches, reconstitutions ; obligation catastrophe, déclencheurs indemnitaire, indiciel, paramétrique ; risque de base ; titrisation.
- **Démonstrations à écrire** : prime d'une couche par la courbe d'excès (renvoi à 110).
- **Animation vectorielle** : tour de couches qui absorbe un sinistre catastrophe.
- **Prérequis** : 40, 49.
- **Examens et cours visés** : maîtrise ; CAS Exam 9 A.
- **État** : prévue.

### 86. Assurance des catastrophes naturelles et modélisation des événements extrêmes
- **Compétence visée** : lire un modèle de catastrophe et ses courbes de dépassement.
- **Notions et formules** : modules aléa, vulnérabilité, financier ; table des événements ; courbe de probabilité de dépassement, période de retour ; perte annuelle moyenne.
- **Démonstrations à écrire** : perte annuelle moyenne comme aire sous la courbe de dépassement.
- **Animation vectorielle** : courbe de dépassement tracée, aire qui se remplit.
- **Prérequis** : 85 ; Statistique 89.
- **Examens et cours visés** : maîtrise (UQAM) ; CAS Exam 9 A.
- **État** : prévue.

### 126. Changement climatique et risques émergents
- **Compétence visée** : intégrer le climat et les risques émergents dans la tarification, les provisions et le capital.
- **Notions et formules** : risques physiques et de transition ; scénarios climatiques ; non-stationnarité : paramètres de valeurs extrêmes qui dépendent du temps, $\mu(t) = \mu_0 + \mu_1 \times t$ ; périodes de retour qui changent ; tests de résistance climatiques ; cyber, pandémie.
- **Démonstrations à écrire** : période de retour d'un même seuil avant et après une tendance.
- **Animation vectorielle** : courbe de dépassement qui se déplace avec le temps.
- **Prérequis** : 86 ; Statistique 89.
- **Examens et cours visés** : maîtrise (UQAM, liste de l'ICA) ; CAS Exam 9 A.
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 87. Tarification par apprentissage automatique : modèles de boosting, réseaux et équité
- **Compétence visée** : construire et contrôler un tarif par apprentissage automatique.
- **Notions et formules** : boosting de gradient avec perte de Poisson et décalage ; réseaux de neurones ; validation croisée ; interprétabilité ; équité et variables protégées.
- **Démonstrations à écrire** : pas de boosting comme descente de gradient sur la déviance de Poisson.
- **Animation vectorielle** : arbres successifs qui corrigent les résidus.
- **Prérequis** : 52 ; Statistique 84, 140.
- **Examens et cours visés** : maîtrise (Laval ACT-3114 puis maîtrise) ; MAS-II C ; ATPA.
- **État** : prévue.

### 88. Provisionnement stochastique avancé : modèles bayésiens et modèles individuels de sinistres
- **Compétence visée** : estimer une provision par un modèle bayésien ou ligne à ligne.
- **Notions et formules** : modèles bayésiens hiérarchiques de triangles ; échantillonnage de Gibbs ; modèles individuels (déclaration, règlement, montants).
- **Démonstrations à écrire** : loi a posteriori conjuguée d'un ratio attendu.
- **Animation vectorielle** : chaînes de simulation qui se stabilisent ; distribution de la provision.
- **Prérequis** : 53, 117 ; Statistique 132.
- **Examens et cours visés** : maîtrise (Laval ACT-7121) ; CAS Exam 7.
- **État** : prévue.

### 89. Crédibilité avancée : modèles hiérarchiques et lien avec les modèles mixtes
- **Compétence visée** : relier la crédibilité aux modèles mixtes et l'appliquer à plusieurs niveaux.
- **Notions et formules** : modèle hiérarchique de Jewell ; crédibilité de régression (Hachemeister) ; meilleur prédicteur linéaire sans biais d'un modèle mixte.
- **Démonstrations à écrire** : prime de Bühlmann comme prédicteur d'un modèle à effet aléatoire.
- **Animation vectorielle** : arbre des niveaux (portefeuille, classe, assuré) et poids qui descendent.
- **Prérequis** : 43 ; Statistique 134.
- **Examens et cours visés** : maîtrise (Laval ACT-7121) ; MAS-II B.
- **État** : prévue.

### 127. Tarification par expérience et tarification individuelle
- **Compétence visée** : ajuster la prime d'un grand assuré à sa propre expérience.
- **Notions et formules** : facteur d'expérience $M = (Z \times A + (1 - Z) \times E)/E$ ; divisions primaire et excédentaire ; plans rétrospectifs (prime de base, facteur de conversion, minimum et maximum) ; franchises de grands comptes ; tarification en excédent par facteurs de limites accrues ; classification avancée.
- **Démonstrations à écrire** : prime rétrospective d'un assuré, bornée par le minimum et le maximum.
- **Animation vectorielle** : prime rétrospective en fonction des pertes, droite écrêtée en bas et en haut.
- **Prérequis** : 43, 89, 110.
- **Examens et cours visés** : CAS Exam 8 (tarification par classification et individuelle).
- **État** : prévue (ajout du contrôle du 27/12/2026).

### 90. Santé et invalidité : modèles multi-états avancés
- **Compétence visée** : modéliser l'invalidité avec retour et durée.
- **Notions et formules** : modèle semi-markovien (intensités qui dépendent de la durée dans l'état) ; provisions d'invalidité ; estimation (renvoi à 108).
- **Démonstrations à écrire** : provision d'un invalide en fonction de la durée écoulée.
- **Animation vectorielle** : diagramme valide-invalide-décès avec horloge de durée.
- **Prérequis** : 34, 108 ; Statistique 136.
- **Examens et cours visés** : maîtrise ; FSA CP 321 (introduction).
- **État** : prévue.

### 91. Retraite : financement stochastique et gestion actif-passif d'un régime
- **Compétence visée** : choisir une politique de financement et d'investissement d'un régime.
- **Notions et formules** : cotisations et déficits stochastiques ; distribution du ratio de capitalisation ; stratégies d'investissement axées sur le passif.
- **Démonstrations à écrire** : récurrence du surplus avec amortissement des écarts.
- **Animation vectorielle** : éventail du ratio de capitalisation.
- **Prérequis** : 68, 82.
- **Examens et cours visés** : maîtrise ; FSA RET.
- **État** : prévue.

### 92. Gestion des risques d'entreprise avancée : allocation du capital et appétit pour le risque
- **Compétence visée** : allouer le capital entre lignes et fixer un appétit pour le risque.
- **Notions et formules** : allocation d'Euler $C_i = E[X_i \mid S > VaR_p(S)]$ pour la TVaR ; rendement ajusté du risque ; appétit et limites.
- **Démonstrations à écrire** : somme des allocations d'Euler égale au capital total.
- **Animation vectorielle** : capital total découpé en parts par ligne.
- **Prérequis** : 67, 78.
- **Examens et cours visés** : maîtrise ; titre CERA ; CAS Exam 9 D.
- **État** : prévue.

### 93. Projet de science des données actuarielle sur un vrai jeu de données public
- **Compétence visée** : mener un projet actuariel complet sur des données réelles publiques.
- **Notions et formules** : question, données, modèles (52, 87, 88), validation, communication (124).
- **Démonstrations à écrire** : aucune ; chaque choix justifié.
- **Animation vectorielle** : graphiques issus du code.
- **Prérequis** : 87, 88.
- **Examens et cours visés** : maîtrise (projet) ; ATPA.
- **État** : prévue.

### 94. Mémoire de master en actuariat
- **Compétence visée** : choisir un sujet, faire une revue de littérature et rédiger un mémoire.
- **Notions et formules** : question de recherche, revue, méthode, résultats, discussion ; reproductibilité.
- **Démonstrations à écrire** : aucune.
- **Animation vectorielle** : plan du mémoire qui se construit.
- **Prérequis** : 77 à 93, 126, 127.
- **Examens et cours visés** : maîtrise (mémoire ou projet).
- **État** : prévue.

## Récapitulatif

- Volet baccalauréat : 107 vidéos (1 à 76, 95 à 125), dont 20 produites (1 à 20) et 6 en production (21 à 26).
- Volet master : 20 vidéos (77 à 94, 126, 127).
- Total : 127 vidéos. Ordre de visionnage : celui de ce document.
