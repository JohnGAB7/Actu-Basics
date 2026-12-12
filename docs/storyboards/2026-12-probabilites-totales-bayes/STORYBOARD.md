# Storyboard manga — Probabilités totales et formule de Bayes

**Statut :** version de travail issue de la conversation du 11 décembre 2026 ; à relire et valider par JG avant production.  
**Durée indicative :** 9 min 10 s.  
**Public :** débutants francophones, public prioritaire Afrique francophone ; niveau baccalauréat et préparation graduelle à l'examen P de la Society of Actuaries.  
**Prérequis annoncés :** probabilité d'un événement, intersection de deux événements et probabilité conditionnelle.

## Principes de mise en scène

- Lina : étudiante africaine contemporaine, curieuse et active dans son apprentissage.
- Cubo : dé à six faces professeur, portant des lunettes ; calme, rigoureux et bienveillant.
- L'assureur « Actu-Basics Insurance » est fictif.
- Les exemples doivent parler à un public africain sans réduire les décors ou personnages à des clichés.
- Palette proposée : bleu profond, turquoise, ivoire et or doux.
- La voix off lit les répliques ; les formules apparaissent à l'écran.
- Ne pas prononcer de sigles dans la voix off ; écrire les nombres en toutes lettres. Les décimales sont lues chiffre par chiffre pour éviter les ambiguïtés de synthèse vocale.
- Une page à la fois, 2 à 4 cases par page, avec dessin, personnage et expression, bulle courte, formule éventuelle, réplique exacte de voix off et animation.
- Expressions disponibles : neutre, surprise, joie, sueur, décidée, réflexion.
- Maximum une onomatopée par page ; aucune n'est nécessaire dans cette version.

---

## Page 1 — Compétence visée (20 s)

**Cases : 2**

1. Lina devant un tableau de probabilités ; elle observe trois groupes d'assurés. Expression : réflexion.
2. Cubo apparaît avec un schéma reliant les groupes à un événement global. Expression : neutre.

**Bulle de Lina :** « Comment calculer une probabilité quand plusieurs groupes sont concernés ? »

**Voix off :** « Dans cette leçon, tu vas apprendre à calculer la probabilité d'un événement à partir de plusieurs groupes, puis à retrouver la probabilité d'un groupe quand l'événement est déjà observé. »

**Animation :** les trois groupes se séparent, puis convergent vers un événement commun.

## Page 2 — Situation concrète (25 s maximum)

**Cases : 3**

1. Une agence contemporaine d'Actu-Basics Insurance, assureur fictif. Lina consulte un tableau. Expression : curieuse.
2. Trois catégories d'usage apparaissent : déplacements personnels, livraisons, transport de passagers.
3. Cubo montre un dossier de sinistre. Expression : neutre.

**Bulle de Lina :** « Les sinistres ne sont peut-être pas aussi fréquents dans chaque groupe. »

**Voix off :** « Imagine un assureur fictif, Actu-Basics Insurance. Ses clients utilisent leurs véhicules pour des déplacements personnels, des livraisons ou le transport de passagers. Les risques diffèrent selon l'usage. Comment calculer le risque global ? »

**Animation :** les trois catégories apparaissent côte à côte, chacune avec une icône distincte.

## Page 3 — Définition formelle et formule des probabilités totales

**Cases : 3**

1. Cubo définit une partition de l'univers. Expression : neutre.
2. Les événements (B_1,ldots,B_n) apparaissent comme des régions disjointes couvrant tout l'univers.
3. La formule est révélée.

**Texte à l'écran :**

Une partition (B_1,ldots,B_n) de (Omega) vérifie :

[
B_icap B_j=arnothing quad (i
e j),
qquad igcup_{i=1}^{n}B_i=Omega.
]

Donc :

[
sum_{i=1}^{n}P(B_i)=1.
]

Pour tout événement (A), si (P(B_i)>0) pour chaque (i) :

[
oxed{P(A)=sum_{i=1}^{n}P(Amid B_i)P(B_i)}
]

**Bulle de Cubo :** « Les groupes couvrent tous les cas et ne se chevauchent pas. »

**Voix off :** « Une partition est un ensemble de groupes incompatibles deux à deux, dont la réunion couvre tout l'univers. Chaque groupe doit avoir une probabilité strictement positive pour définir la probabilité conditionnelle. La probabilité de A est la somme des probabilités de A dans chaque groupe, pondérées par la probabilité de ce groupe. »

**Animation :** les zones (B_i) remplissent progressivement (Omega), puis la formule se construit terme par terme.

## Page 4 — Démonstration animée

**Cases : 3**

1. Lina voit l'événement (A) découpé en intersections avec les groupes. Expression : surprise.
2. Cubo associe chaque intersection à une probabilité conditionnelle.
3. La somme finale apparaît. Expression de Cubo : neutre.

**Texte à l'écran :**

Puisque les (B_i) forment une partition :

[
A=igcup_{i=1}^{n}(Acap B_i)
]

Les intersections sont disjointes, donc :

[
P(A)=sum_{i=1}^{n}P(Acap B_i)
]

Or :

[
P(Acap B_i)=P(Amid B_i)P(B_i)
]

Ainsi :

[
oxed{P(A)=sum_{i=1}^{n}P(Amid B_i)P(B_i)}
]

**Bulle de Lina :** « On additionne les morceaux de A situés dans chaque groupe ! »

**Voix off :** « L'événement A se décompose en morceaux, un dans chaque groupe. Ces morceaux sont incompatibles : on peut donc additionner leurs probabilités. Puis on remplace chaque intersection par la probabilité conditionnelle correspondante, multipliée par la probabilité du groupe. C'est exactement la formule des probabilités totales. »

**Animation :** une zone A se découpe en bandes colorées ; chaque bande est remplacée par son produit pondéré.

## Page 5 — Intuition

**Cases : 3**

1. Cent assurés sont répartis en trois groupes. Lina observe le schéma. Expression : réflexion.
2. Les proportions 40, 35 et 25 sont affichées.
3. Les taux de sinistre 5 %, 8 % et 12 % apparaissent, puis les sinistres attendus se regroupent.

**Texte à l'écran :**

- Déplacements personnels : 40 assurés, taux de sinistre 5 %.
- Livraisons : 35 assurés, taux de sinistre 8 %.
- Transport de passagers : 25 assurés, taux de sinistre 12 %.

[
100=40+35+25
]

**Bulle de Cubo :** « Chaque taux compte selon la taille de son groupe. »

**Voix off :** « Sur cent assurés, quarante utilisent leur véhicule pour des déplacements personnels, trente-cinq pour des livraisons et vingt-cinq pour transporter des passagers. Les taux de sinistre sont respectivement de cinq, huit et douze pour cent. Le résultat global doit tenir compte à la fois du risque et du poids de chaque groupe. »

**Animation :** cent silhouettes se répartissent en trois groupes ; les sinistres de chaque groupe se colorent et convergent.

## Page 6 — Exemple résolu : probabilité globale d'un sinistre

**Cases : 4**

1. Présentation du premier groupe.
2. Présentation du deuxième groupe.
3. Présentation du troisième groupe.
4. Addition des contributions. Lina sourit.

**Texte à l'écran :**

Notons (C) l'événement « un assuré a un sinistre », et (P,L,T) les trois usages.

[
P(P)=0{,}40,quad P(L)=0{,}35,quad P(T)=0{,}25
]

[
P(Cmid P)=0{,}05,quad
P(Cmid L)=0{,}08,quad
P(Cmid T)=0{,}12
]

[
egin{aligned}
P(C)&=0{,}05	imes0{,}40\
&quad+0{,}08	imes0{,}35\
&quad+0{,}12	imes0{,}25\
&=0{,}020+0{,}028+0{,}030\
&=0{,}078=7{,}8%.
end{aligned}
]

**Bulle de Lina :** « Le risque global est de 7,8 % ! »

**Voix off :** « Pour les déplacements personnels, la contribution vaut zéro virgule zéro cinq fois zéro virgule quatre zéro, soit zéro virgule zéro deux zéro. Pour les livraisons, zéro virgule zéro huit fois zéro virgule trois cinq donne zéro virgule zéro deux huit. Pour le transport de passagers, zéro virgule un deux fois zéro virgule deux cinq donne zéro virgule zéro trois zéro. En additionnant : zéro virgule zéro sept huit, soit sept virgule huit pour cent. »

**Animation :** chaque produit s'affiche séparément avant l'addition ; le total est encadré.

## Page 7 — Formule de Bayes : retrouver le groupe

**Cases : 3**

1. Un sinistre est observé. Lina demande quel usage est le plus probable. Expression : réflexion.
2. Cubo inverse le sens de la question avec une flèche « groupe → sinistre » puis « sinistre → groupe ».
3. Formule et calcul.

**Texte à l'écran :**

[
P(Tmid C)=rac{P(Cmid T)P(T)}{P(C)}
]

[
P(Tmid C)=
rac{0{,}12	imes0{,}25}{0{,}078}
=rac{0{,}030}{0{,}078}
=rac{5}{13}
approx38{,}46%.
]

**Bulle de Cubo :** « On connaît le sinistre ; cherchons l'usage le plus probable. »

**Voix off :** « Nous savons maintenant qu'un sinistre a eu lieu. Quelle est la probabilité que le véhicule soit utilisé pour le transport de passagers ? On multiplie le taux de sinistre de ce groupe par son poids, puis on divise par le risque global. On obtient cinq treizièmes, soit environ trente-huit virgule quarante-six pour cent. »

**Animation :** le flux visuel s'inverse : au lieu de partir du groupe, il part du sinistre observé vers le groupe recherché.

## Page 8 — Exemple résolu : dossier signalé

**Cases : 4**

1. Un dossier est signalé, Lina regarde les catégories de risque. Expression : surprise.
2. Deux catégories : risque élevé (H), risque normal (N).
3. Calcul de la probabilité d'un signalement (F).
4. Application de Bayes.

**Texte à l'écran :**

[
P(H)=0{,}20,quad P(N)=0{,}80
]

[
P(Fmid H)=0{,}70,quad P(Fmid N)=0{,}10
]

[
P(F)=0{,}70	imes0{,}20+0{,}10	imes0{,}80
=0{,}14+0{,}08=0{,}22
]

[
P(Hmid F)=rac{0{,}70	imes0{,}20}{0{,}22}
=rac{0{,}14}{0{,}22}
=rac{7}{11}approx63{,}64%.
]

**Bulle de Lina :** « Un signalement augmente la probabilité d'un risque élevé. »

**Voix off :** « Vingt pour cent des dossiers sont classés à risque élevé et quatre-vingts pour cent à risque normal. Un signalement concerne soixante-dix pour cent des dossiers à risque élevé et dix pour cent des dossiers normaux. La probabilité globale d'un signalement vaut vingt-deux pour cent. Parmi les dossiers signalés, la probabilité d'être à risque élevé vaut sept onzièmes, soit environ soixante-trois virgule soixante-quatre pour cent. »

**Animation :** les deux groupes convergent vers « signalé » ; la part des dossiers élevés est mise en évidence.

## Page 9 — Erreur fréquente 1 : additionner les taux

**Cases : 3**

1. Lina additionne 5 %, 8 % et 12 %. Expression : décidée.
2. Tampon rouge « FAUX ! ».
3. Cubo montre la pondération correcte. Expression : neutre.

**Texte à l'écran :**

Raisonnement faux :

[
5%+8%+12%=25%
]

Correction :

[
0{,}05	imes0{,}40+
0{,}08	imes0{,}35+
0{,}12	imes0{,}25
=7{,}8%.
]

**Bulle de Cubo :** « Il faut pondérer chaque taux par le poids de son groupe. »

**Voix off :** « Attention : additionner directement les trois taux est faux. Chaque taux concerne une part différente des assurés. Il faut donc multiplier chaque taux par la proportion de son groupe, puis additionner les contributions. Le risque global est de sept virgule huit pour cent, et non de vingt-cinq pour cent. »

**Animation :** les taux seuls sont barrés ; les trois produits pondérés remplacent le calcul.

## Page 10 — Erreur fréquente 2 : inverser une conditionnelle

**Cases : 3**

1. Lina écrit (P(Tmid C)=P(Cmid T)). Expression : réflexion.
2. Tampon « FAUX ! ».
3. Cubo sépare les deux questions.

**Texte à l'écran :**

[
P(Tmid C)
e P(Cmid T)
]

[
P(Cmid T)=12%,qquad
P(Tmid C)approx38{,}46%.
]

**Bulle de Cubo :** « Savoir le risque dans un groupe n'est pas savoir le groupe après le sinistre. »

**Voix off :** « Ces deux probabilités ne répondent pas à la même question. Douze pour cent représente le risque de sinistre parmi les véhicules de transport de passagers. Trente-huit virgule quarante-six pour cent représente la probabilité d'appartenir à ce groupe sachant qu'un sinistre est survenu. Pour passer de l'une à l'autre, on utilise Bayes. »

**Animation :** deux flèches de sens opposé apparaissent ; chacune porte sa condition.

## Page 11 — Exercice gradué 1

**Cases : 3**

1. Énoncé affiché. Lina prend son crayon. Expression : décidée.
2. Pause de réflexion, compte à rebours visuel.
3. Correction pas à pas. Expression : joie.

**Énoncé à l'écran :**

Deux groupes représentent 40 % et 60 % des assurés. Leurs taux de sinistre sont respectivement de 5 % et 2 %. Calculer la probabilité globale d'un sinistre.

**Pause :** « Mets la vidéo en pause et essaie avant la correction. »

**Correction à l'écran :**

[
P(C)=0{,}05	imes0{,}40+0{,}02	imes0{,}60
]

[
P(C)=0{,}020+0{,}012=0{,}032=3{,}2%.
]

**Voix off :** « On multiplie cinq pour cent par quarante pour cent : zéro virgule zéro deux zéro. On multiplie deux pour cent par soixante pour cent : zéro virgule zéro un deux. On additionne : zéro virgule zéro trois deux, soit trois virgule deux pour cent. »

**Animation :** les deux contributions s'ajoutent à l'écran.

## Page 12 — Exercice gradué 2

**Cases : 4**

1. Énoncé avec deux groupes. Lina observe les données. Expression : réflexion.
2. Calcul de la probabilité globale.
3. Identification de la probabilité conditionnelle recherchée.
4. Correction complète. Lina sourit.

**Énoncé à l'écran :**

Le groupe A représente 20 % des assurés et son taux de sinistre est de 10 %. Le groupe B représente 80 % des assurés et son taux de sinistre est de 2 %. Sachant qu'un sinistre a eu lieu, calculer la probabilité que l'assuré appartienne au groupe A.

**Pause :** « Mets la vidéo en pause et essaie de résoudre les deux étapes. »

**Correction à l'écran :**

[
P(C)=0{,}10	imes0{,}20+0{,}02	imes0{,}80
]

[
P(C)=0{,}020+0{,}016=0{,}036
]

[
P(Amid C)=rac{0{,}10	imes0{,}20}{0{,}036}
=rac{0{,}020}{0{,}036}
=rac{5}{9}approx55{,}56%.
]

**Voix off :** « D'abord, calculons le risque global : zéro virgule un zéro fois zéro virgule deux zéro, plus zéro virgule zéro deux fois zéro virgule huit zéro. Cela donne zéro virgule zéro trois six. Ensuite, par Bayes, la probabilité d'être dans le groupe A sachant qu'un sinistre a eu lieu vaut zéro virgule zéro deux zéro divisé par zéro virgule zéro trois six, soit cinq neuvièmes, environ cinquante-cinq virgule cinquante-six pour cent. »

**Animation :** le dénominateur est calculé d'abord, puis le numérateur est mis en évidence.

## Page 13 — QCM de type examen P

**Cases : 4**

1. Énoncé à choix multiples ; Lina est concentrée. Expression : décidée.
2. Pause et chronomètre.
3. Calcul de la probabilité globale.
4. Calcul de Bayes et réponse C.

**Énoncé à l'écran :**

Trois groupes A, B et C représentent respectivement 20 %, 50 % et 30 % des assurés. Leurs taux de sinistre sont respectivement 8 %, 3 % et 1 %. Sachant qu'un sinistre a eu lieu, quelle est la probabilité que l'assuré appartienne au groupe A ?

A. 32 %  
B. 40 %  
C. 47,06 %  
D. 55 %  
E. 68 %

**Pause :** « Mets la vidéo en pause et choisis une seule réponse. »

**Correction à l'écran :**

[
P(S)=0{,}08	imes0{,}20+
0{,}03	imes0{,}50+
0{,}01	imes0{,}30
]

[
P(S)=0{,}016+0{,}015+0{,}003=0{,}034
]

[
P(Amid S)=rac{0{,}08	imes0{,}20}{0{,}034}
=rac{0{,}016}{0{,}034}
=rac{8}{17}approx47{,}06%.
]

**Réponse : C.**

**Voix off :** « La probabilité globale d'un sinistre vaut zéro virgule zéro trois quatre. Pour la probabilité d'appartenir au groupe A sachant qu'un sinistre a eu lieu, on divise zéro virgule zéro un six par zéro virgule zéro trois quatre. On obtient huit dix-septièmes, soit environ quarante-sept virgule zéro six pour cent. La bonne réponse est la proposition C. »

**Animation :** les trois contributions apparaissent séparément, puis la réponse C est révélée.

## Page 14 — À retenir et clôture (30 s)

**Cases : 3**

1. Lina récapitule la formule totale. Expression : joie.
2. Cubo récapitule Bayes. Expression : neutre.
3. Les deux personnages saluent le public. Expression : joie.

**Texte à l'écran :**

1. Probabilités totales : des groupes vers la probabilité globale.
2. Bayes : de l'événement observé vers la probabilité du groupe.
3. Toujours vérifier les poids, les conditionnelles et le sens de la question.

[
P(A)=sum_iP(Amid B_i)P(B_i)
]

[
P(B_kmid A)=rac{P(Amid B_k)P(B_k)}{P(A)}
]

**Voix off :** « À retenir : les probabilités totales combinent les risques de chaque groupe en tenant compte de leur poids. La formule de Bayes permet de retrouver la probabilité d'un groupe après avoir observé un événement. Et surtout, ne confonds jamais les deux sens d'une probabilité conditionnelle. À ton tour : pourquoi ne peut-on pas simplement inverser une probabilité conditionnelle ? Écris ta réponse en commentaire, clique sur j'aime, partage cette vidéo et abonne-toi pour la suite ! »

**Animation :** les deux formules apparaissent côte à côte, puis Lina et Cubo font un signe au public.

---

## Durée estimée

| Page | Durée |
|---|---:|
| 1 | 20 s |
| 2 | 25 s |
| 3 | 45 s |
| 4 | 45 s |
| 5 | 35 s |
| 6 | 50 s |
| 7 | 55 s |
| 8 | 55 s |
| 9 | 40 s |
| 10 | 40 s |
| 11 | 45 s |
| 12 | 50 s |
| 13 | 55 s |
| 14 | 30 s |
| **Total** | **550 s = 9 min 10 s** |

## Contrôles de conformité éditoriale à effectuer avant production

- Vérifier que les définitions formelles précèdent les explications intuitives.
- Conserver tous les détails des calculs à l'écran et dans la voix off.
- Confirmer le traitement des décimales par la voix de synthèse retenue.
- Confirmer que le vocabulaire est compréhensible pour un débutant.
- Faire relire les exemples et le QCM indépendamment.
- Adapter et produire l'édition anglaise correspondante avant publication bilingue.
- Ne pas confondre ce storyboard de travail avec une fiche de production validée.
