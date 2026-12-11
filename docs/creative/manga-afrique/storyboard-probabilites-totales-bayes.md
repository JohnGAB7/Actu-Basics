# Storyboard manga — Probabilités totales et formule de Bayes

**Durée cible :** 8 à 10 minutes (estimation de lecture : environ 9 min 45 s).  
**Langue :** français.  
**Public :** niveau baccalauréat, préparation à l'examen P de la Society of Actuaries.  
**Prérequis autorisés :** probabilité d'un événement, intersection, probabilité conditionnelle.  
**Personnages :** Lina (étudiante africaine de dix-huit ans) et Cubo (dé-professeur à lunettes).  
**Fil rouge :** Actu-Basics Assurance est un assureur fictif ; toutes les données sont inventées.

## Règles de production
- Reprendre la feuille de personnages de référence, mais conserver le dessin de production déterministe par le code.
- Encre bleu nuit `#0B1526`, papier blanc cassé `#F5F3EE`, jaune `#F2B134`, bleu `#3E7CB1`.
- Chaque page contient deux à quatre cases.
- Une bulle est courte ; toute information mathématique nécessaire figure également dans la voix off.
- La voix off prononce les nombres en toutes lettres et ne prononce aucun sigle.
- Chaque étape de calcul doit apparaître et être prononcée.
- Au plus une onomatopée par page.
- Les pauses d'exercices sont indiquées explicitement.
- Les catégories A et B sont incompatibles et couvrent tous les clients dans les exemples à deux catégories.

## Plan de durée

| Pages | Contenu | Durée indicative |
|---|---|---:|
| 1 | Compétence visée | 20 s |
| 2 | Situation concrète | 25 s |
| 3 | Définition, formule et démonstration | 70 s |
| 4 | Explication intuitive | 35 s |
| 5 à 7 | Trois exemples résolus | 160 s |
| 8 à 9 | Deux erreurs fréquentes | 80 s |
| 10 à 12 | Trois exercices gradués | 160 s |
| 13 | À retenir et invitation | 35 s |
| | **Total indicatif** | **9 min 45 s** |

---

## PAGE 1 — Compétence visée (20 s, 2 cases)

### Case 1 — Le défi
- **Dessin :** Lina avec son cahier, des points d'interrogation autour d'elle.
- **Personnage / expression :** Lina, réfléchie.
- **Bulle :** « Comment combiner plusieurs possibilités ? »
- **Formule :** aucune.
- **Voix off exacte :** « Aujourd'hui, Lina va découvrir deux outils fondamentaux des probabilités : la formule des probabilités totales et la formule de Bayes. »
- **Animation :** zoom progressif ; les points d'interrogation apparaissent.

### Case 2 — L'objectif
- **Dessin :** Cubo près d'un tableau où deux formules sont encore masquées.
- **Personnage / expression :** Cubo, joyeux.
- **Bulle :** « Deux formules, un même raisonnement ! »
- **Formule :** aucune.
- **Voix off exacte :** « À la fin de ce chapitre, tu sauras calculer la probabilité d'un événement à travers plusieurs cas possibles, puis retrouver la probabilité d'un cas lorsque cet événement est déjà observé. »
- **Animation :** deux symboles mathématiques apparaissent successivement.

## PAGE 2 — Situation concrète (25 s, 2 cases)

### Case 1 — L'assureur
- **Dessin :** Lina découvre un tableau de deux catégories de clients.
- **Personnage / expression :** Lina, surprise.
- **Bulle :** « Deux catégories de clients ? »
- **Formules :** (A=) client catégorie A ; (B=) client catégorie B.
- **Voix off exacte :** « Imaginons Actu-Basics Assurance, une compagnie fictive. Elle possède deux catégories de clients : la catégorie A et la catégorie B. »
- **Animation :** le nom fictif apparaît, puis l'écran se divise en deux catégories.

### Case 2 — La question
- **Dessin :** Cubo montre les données au tableau.
- **Personnage / expression :** Cubo, neutre.
- **Bulle :** « Quelle est la probabilité d'un sinistre ? »
- **Formules :**
  \[
  P(A)=0,70,\quad P(B)=0,30
  \]
  \[
  P(S\mid A)=0,02,\quad P(S\mid B)=0,06
  \]
  S : « le client déclare un sinistre ».
- **Voix off exacte :** « Soixante-dix pour cent des clients appartiennent à la catégorie A et trente pour cent à la catégorie B. Deux pour cent des clients A déclarent un sinistre, contre six pour cent des clients B. Quelle est la probabilité qu'un client choisi au hasard déclare un sinistre ? »
- **Animation :** les quatre données apparaissent une à une.

## PAGE 3 — Définition formelle, formule et démonstration (70 s, 3 cases)

### Case 1 — Définir les cas possibles
- **Dessin :** Cubo sépare le tableau en deux zones A et B qui couvrent tout l'ensemble.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « Chaque client appartient à un seul groupe ! »
- **Formules :**
  \[
  A\cap B=\varnothing,\qquad P(A)+P(B)=1
  \]
- **Voix off exacte :** « Avant de calculer, définissons deux événements qui représentent tous les cas possibles. Ils ne peuvent pas se produire simultanément : un client appartient soit à la catégorie A, soit à la catégorie B. Leurs probabilités additionnées valent un. Plus généralement, plusieurs événements qui se partagent tous les cas possibles, sans se chevaucher, constituent une partition. »
- **Animation :** les zones se colorent séparément ; leur réunion couvre le tableau.

### Case 2 — Définition et formule
- **Dessin :** deux flèches partent de A et B et convergent vers S.
- **Personnage / expression :** Cubo, neutre.
- **Bulle :** « Additionnons les chemins possibles ! »
- **Formules :**
  \[
  P(S)=P(S\cap A)+P(S\cap B)
  \]
  \[
  P(S\cap A)=P(S\mid A)P(A)
  \]
  \[
  P(S\cap B)=P(S\mid B)P(B)
  \]
  \[
  \boxed{P(S)=P(S\mid A)P(A)+P(S\mid B)P(B)}
  \]
- **Voix off exacte :** « La probabilité totale d'un événement est la somme des probabilités de ses différentes possibilités. Pour chaque possibilité, nous utilisons la probabilité conditionnelle et la probabilité de cette possibilité. Nous savons déjà que la probabilité conditionnelle est égale à la probabilité de l'intersection divisée par la probabilité de la condition. En réarrangeant cette relation, nous obtenons la probabilité de l'intersection. En additionnant les deux intersections, nous obtenons la formule des probabilités totales. »
- **Animation :** les flèches convergent ; les intersections se transforment en produits.

### Case 3 — Généralisation
- **Dessin :** plusieurs chemins numérotés convergent vers S.
- **Personnage / expression :** Cubo, joyeux.
- **Bulle :** « Même principe avec plusieurs catégories ! »
- **Formules :**
  \[
  P(S)=\sum_{i=1}^{n}P(S\mid A_i)P(A_i)
  \]
  \[
  \sum_{i=1}^{n}P(A_i)=1
  \]
- **Voix off exacte :** « Avec plusieurs catégories, le principe reste exactement le même. On calcule la contribution de chaque catégorie, puis on additionne toutes ces contributions. C'est la formule générale des probabilités totales. »
- **Animation :** les chemins apparaissent successivement et se réunissent dans la somme.

## PAGE 4 — Explication intuitive et découverte de Bayes (35 s, 2 cases)

### Case 1 — Changer de question
- **Dessin :** Lina regarde la colonne des sinistres.
- **Personnage / expression :** Lina, réfléchie.
- **Bulle :** « Et si le sinistre est déjà déclaré ? »
- **Formule :** (P(S)=3,2\%\).
- **Voix off exacte :** « Nous savons maintenant calculer la probabilité d'un sinistre. Mais imaginons une autre question : nous savons qu'un sinistre a été déclaré. Quelle est alors la probabilité que le client appartienne à la catégorie B ? Nous inversons notre question. »
- **Animation :** la caméra pivote des catégories vers les sinistres.

### Case 2 — La découverte de Bayes
- **Dessin :** Cubo retourne une carte avec une flèche S vers B.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « Observons d'abord, puis retrouvons l'origine ! »
- **Formule :**
  \[
  P(B\mid S)=\frac{P(S\mid B)P(B)}{P(S)}
  \]
- **Voix off exacte :** « La formule de Bayes permet de calculer la probabilité d'une catégorie sachant qu'un événement s'est produit. Nous utilisons la probabilité de cet événement dans la catégorie, multipliée par la probabilité de la catégorie, puis nous divisons par la probabilité totale de l'événement observé. »
- **Animation :** la flèche change de direction ; la catégorie devient l'inconnue recherchée.

## PAGE 5 — Exemple résolu 1 : probabilité totale (50 s, 3 cases)

**Question :** calculer la probabilité qu'un client déclare un sinistre.

### Case 1 — Données
- **Dessin :** Lina recopie les données A et B.
- **Personnage / expression :** Lina, neutre.
- **Bulle :** « Je connais les deux catégories ! »
- **Formules :**
  \[
  P(A)=0,70,\quad P(B)=0,30
  \]
  \[
  P(S\mid A)=0,02,\quad P(S\mid B)=0,06
  \]
- **Voix off exacte :** « Reprenons notre situation. Soixante-dix pour cent des clients sont dans la catégorie A et trente pour cent dans la catégorie B. Les probabilités de sinistre sont respectivement deux pour cent et six pour cent. »
- **Animation :** les données sont surlignées.

### Case 2 — Contributions
- **Dessin :** Cubo montre les deux chemins vers S.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « Calculons chaque chemin séparément ! »
- **Formules :**
  \[
  P(S\cap A)=0,02\times0,70=0,014
  \]
  \[
  P(S\cap B)=0,06\times0,30=0,018
  \]
- **Voix off exacte :** « Première étape : calculons la probabilité d'un sinistre dans la catégorie A. Nous multiplions zéro virgule zéro deux par zéro virgule sept. Nous obtenons zéro virgule zéro un quatre. Deuxième étape : pour la catégorie B, nous multiplions zéro virgule zéro six par zéro virgule trois. Nous obtenons zéro virgule zéro un huit. »
- **Animation :** les deux multiplications se déroulent ; chaque résultat apparaît au bout du chemin correspondant.

### Case 3 — Addition
- **Dessin :** Lina additionne ; Cubo valide.
- **Personnages / expressions :** Lina, joyeuse ; Cubo, joyeux.
- **Bulle :** « J'additionne les deux contributions ! »
- **Formules :**
  \[
  P(S)=0,014+0,018=0,032
  \]
  \[
  \boxed{P(S)=3,2\%}
  \]
- **Voix off exacte :** « Dernière étape : additionnons zéro virgule zéro un quatre et zéro virgule zéro un huit. Nous obtenons zéro virgule zéro trois deux, soit trois virgule deux pour cent. La probabilité qu'un client choisi au hasard déclare un sinistre est donc de trois virgule deux pour cent. »
- **Animation :** les deux chemins fusionnent ; le résultat apparaît en grand.

## PAGE 6 — Exemple résolu 2 : Bayes (50 s, 3 cases)

**Question :** sachant qu'un sinistre est déclaré, probabilité que le client appartienne à B.

### Case 1 — Inconnue
- **Dessin :** Lina observe une déclaration de sinistre.
- **Personnage / expression :** Lina, réfléchie.
- **Bulle :** « Je connais le sinistre, mais pas la catégorie ! »
- **Formule :** (P(B\mid S)=?\).
- **Voix off exacte :** « Maintenant, le sinistre est déjà déclaré. Nous cherchons la probabilité que le client appartienne à la catégorie B, sachant qu'il a déclaré un sinistre. C'est précisément une question de Bayes. »
- **Animation :** un point d'interrogation apparaît au-dessus de B.

### Case 2 — Numérateur
- **Dessin :** Cubo met en évidence la branche B vers S.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « Gardons uniquement la branche B ! »
- **Formules :**
  \[
  P(S\cap B)=P(S\mid B)P(B)
  \]
  \[
  =0,06\times0,30=0,018
  \]
- **Voix off exacte :** « Première étape : calculons la probabilité qu'un client appartienne à B et déclare un sinistre. Nous multiplions zéro virgule zéro six par zéro virgule trois. Nous obtenons zéro virgule zéro un huit. »
- **Animation :** la branche B s'illumine ; sa contribution apparaît.

### Case 3 — Division de Bayes
- **Dessin :** Cubo place le numérateur au-dessus du dénominateur ; Lina suit les étapes.
- **Personnages / expressions :** Cubo, neutre ; Lina, surprise puis joyeuse.
- **Bulle :** « Je divise par la probabilité totale ! »
- **Formules :**
  \[
  P(B\mid S)=\frac{0,018}{0,032}=0,5625
  \]
  \[
  \boxed{P(B\mid S)=56,25\%}
  \]
- **Voix off exacte :** « Deuxième étape : divisons zéro virgule zéro un huit par zéro virgule zéro trois deux. Nous obtenons zéro virgule cinq six deux cinq, soit cinquante-six virgule vingt-cinq pour cent. Ainsi, parmi les clients ayant déclaré un sinistre, la probabilité d'appartenir à la catégorie B est de cinquante-six virgule vingt-cinq pour cent. »
- **Animation :** la division est animée ; le résultat est encadré en jaune.

## PAGE 7 — Exemple résolu 3 : trois catégories (60 s, 3 cases)

Données synthétiques :

| Catégorie | Part | Probabilité de sinistre |
|---|---:|---:|
| Habitation H | 50 % | 1 % |
| Automobile A | 30 % | 4 % |
| Santé C | 20 % | 3 % |

**Question :** sachant qu'un sinistre a été déclaré, probabilité qu'il provienne d'un client automobile.

### Case 1 — Trois contributions
- **Dessin :** trois chemins H, A et C vers S.
- **Personnage / expression :** Lina, décidée.
- **Bulle :** « Trois chemins à calculer ! »
- **Formules :**
  \[
  P(S\cap H)=0,01\times0,50=0,005
  \]
  \[
  P(S\cap A)=0,04\times0,30=0,012
  \]
  \[
  P(S\cap C)=0,03\times0,20=0,006
  \]
- **Voix off exacte :** « Nous avons trois catégories. Pour l'habitation, nous multiplions zéro virgule zéro un par zéro virgule cinq, ce qui donne zéro virgule zéro zéro cinq. Pour l'automobile, zéro virgule zéro quatre multiplié par zéro virgule trois donne zéro virgule zéro un deux. Enfin, pour la santé, zéro virgule zéro trois multiplié par zéro virgule deux donne zéro virgule zéro zéro six. »
- **Animation :** les chemins s'allument successivement.

### Case 2 — Probabilité totale
- **Dessin :** Cubo rassemble les trois résultats.
- **Personnage / expression :** Cubo, neutre.
- **Bulle :** « Additionnons les trois résultats ! »
- **Formules :**
  \[
  P(S)=0,005+0,012+0,006=0,023
  \]
  \[
  \boxed{P(S)=2,3\%}
  \]
- **Voix off exacte :** « Nous additionnons maintenant zéro virgule zéro zéro cinq, zéro virgule zéro un deux et zéro virgule zéro zéro six. Le résultat est zéro virgule zéro deux trois, soit deux virgule trois pour cent. »
- **Animation :** les trois contributions fusionnent.

### Case 3 — Bayes
- **Dessin :** Lina pointe la branche automobile ; Cubo écrit la fraction.
- **Personnages / expressions :** Lina, réfléchie ; Cubo, décidé.
- **Bulle :** « Je cherche la part automobile parmi les sinistres ! »
- **Formules :**
  \[
  P(A\mid S)=\frac{0,04\times0,30}{0,023}
  =\frac{0,012}{0,023}
  \]
  \[
  =0,521739\ldots
  \]
  \[
  \boxed{P(A\mid S)\approx52,17\%}
  \]
- **Voix off exacte :** « Nous recherchons maintenant la probabilité automobile sachant qu'un sinistre a été déclaré. Nous prenons la contribution automobile, zéro virgule zéro un deux, et nous la divisons par la probabilité totale du sinistre, zéro virgule zéro deux trois. Le résultat est environ zéro virgule cinq deux un sept trois neuf, soit cinquante-deux virgule dix-sept pour cent. »
- **Animation :** le chemin automobile est mis en évidence ; la fraction se transforme en pourcentage.

## PAGE 8 — Erreur fréquente 1 : moyenne simple (40 s, 2 cases)

### Case 1 — Mauvais raisonnement
- **Dessin :** Lina additionne deux probabilités et divise par deux.
- **Personnage / expression :** Lina, surprise.
- **Bulle :** « Je fais la moyenne : deux plus six, divisé par deux ! »
- **Formule erronée :** \((2\%+6\%)/2=4\%\).
- **Tampon :** « FAUX ! »
- **Voix off exacte :** « Attention ! Première erreur fréquente : faire la moyenne simple des probabilités conditionnelles. Ici, Lina obtient quatre pour cent. Mais les deux catégories n'ont pas la même proportion de clients. »
- **Animation :** la moyenne apparaît, puis un tampon rouge s'abat.
- **Onomatopée :** « BAM ! »

### Case 2 — Correction
- **Dessin :** Cubo montre une grande colonne A de 70 % et une colonne B de 30 %.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « Il faut tenir compte des proportions ! »
- **Formules :**
  \[
  P(S)=0,70(0,02)+0,30(0,06)
  \]
  \[
  =0,014+0,018=0,032=3,2\%
  \]
- **Voix off exacte :** « La bonne méthode consiste à pondérer chaque probabilité conditionnelle par la proportion de sa catégorie. Nous obtenons trois virgule deux pour cent et non quatre pour cent. Une catégorie plus représentée doit contribuer davantage au calcul. »
- **Animation :** les colonnes prennent une taille proportionnelle à leur part ; les contributions apparaissent.

## PAGE 9 — Erreur fréquente 2 : inverser les conditionnelles (40 s, 2 cases)

### Case 1 — Confusion
- **Dessin :** Lina échange les deux probabilités sur le tableau.
- **Personnage / expression :** Lina, gênée avec une goutte de sueur.
- **Bulle :** « Donc P(B sachant S) = P(S sachant B) ? »
- **Formule erronée :** (P(B\mid S)=P(S\mid B)=6\%\).
- **Tampon :** « FAUX ! »
- **Voix off exacte :** « Deuxième erreur fréquente : confondre la probabilité d'un sinistre sachant que le client est en B, avec la probabilité d'être en B sachant qu'un sinistre est déclaré. Ces deux questions ne sont pas identiques. »
- **Animation :** les expressions apparaissent côte à côte ; une croix rouge les sépare.

### Case 2 — Correction
- **Dessin :** Cubo replace les événements dans le bon ordre et souligne le dénominateur.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « Respecte l'ordre et utilise Bayes ! »
- **Formules :**
  \[
  P(B\mid S)=\frac{P(S\mid B)P(B)}{P(S)}
  \]
  \[
  =\frac{0,06\times0,30}{0,032}
  =56,25\%
  \]
- **Voix off exacte :** « Pour corriger cette erreur, nous utilisons Bayes. Nous multiplions six pour cent par trente pour cent, puis nous divisons par trois virgule deux pour cent. Nous obtenons cinquante-six virgule vingt-cinq pour cent. Retiens bien : savoir qu'un événement s'est produit ne signifie pas connaître automatiquement la catégorie d'origine. »
- **Animation :** la fraction se construit ; le résultat apparaît.

## PAGE 10 — Exercice 1 : probabilités totales (45 s, 3 cases)

**Énoncé :** catégorie A : 80 % des clients, sinistre conditionnel 1 % ; catégorie B : 20 % des clients, sinistre conditionnel 4 %. Calculer la probabilité totale d'un sinistre.

### Case 1 — Données
- **Dessin :** Lina souligne les quatre données.
- **Personnage / expression :** Lina, réfléchie.
- **Bulle :** « Je dois calculer la probabilité totale ! »
- **Formules :** (P(A)=0,80), (P(B)=0,20), (P(S\mid A)=0,01), (P(S\mid B)=0,04).
- **Voix off exacte :** « Premier exercice. Une compagnie possède deux catégories de clients. Quatre-vingts pour cent sont en A, vingt pour cent en B. Les probabilités de sinistre sont respectivement un et quatre pour cent. Calcule la probabilité totale d'un sinistre. »
- **Animation :** les données sont surlignées.

### Case 2 — Pause
- **Dessin :** Lina tient son crayon au-dessus du cahier ; sablier.
- **Personnage / expression :** Lina, décidée.
- **Bulle :** « À toi de jouer ! »
- **Formule :** (P(S)=?\).
- **Voix off exacte :** « Mets la vidéo en pause et essaie de résoudre le problème avant de découvrir la correction. »
- **Animation :** sablier pendant cinq secondes ; écran figé.

### Case 3 — Correction
- **Dessin :** Cubo écrit les deux multiplications et leur somme.
- **Personnage / expression :** Cubo, joyeux.
- **Bulle :** « Multiplie, puis additionne ! »
- **Formules :**
  \[
  P(S)=0,01\times0,80+0,04\times0,20
  \]
  \[
  =0,008+0,008=0,016
  \]
  \[
  \boxed{P(S)=1,6\%}
  \]
- **Voix off exacte :** « Première multiplication : zéro virgule zéro un fois zéro virgule huit zéro donne zéro virgule zéro zéro huit. Deuxième multiplication : zéro virgule zéro quatre fois zéro virgule deux zéro donne également zéro virgule zéro zéro huit. Additionnons : zéro virgule zéro zéro huit plus zéro virgule zéro zéro huit donne zéro virgule zéro un six. La probabilité totale est donc de un virgule six pour cent. »
- **Animation :** les contributions se rejoignent dans l'addition.

## PAGE 11 — Exercice 2 : Bayes (50 s, 3 cases)

**Énoncé :** reprendre l'exercice précédent. Sachant qu'un sinistre a été déclaré, quelle est la probabilité que le client appartienne à B ?

### Case 1 — Inconnue
- **Dessin :** Lina observe un dossier de sinistre.
- **Personnage / expression :** Lina, réfléchie.
- **Bulle :** « Cette fois, je cherche la catégorie ! »
- **Formule :** (P(B\mid S)=?\).
- **Voix off exacte :** « Deuxième exercice. Nous savons qu'un sinistre a été déclaré. Quelle est la probabilité que le client appartienne à la catégorie B ? Identifie la formule appropriée. »
- **Animation :** le dossier s'ouvre ; l'inconnue apparaît.

### Case 2 — Pause
- **Dessin :** Cubo indique un tableau vide.
- **Personnage / expression :** Cubo, neutre.
- **Bulle :** « Quelle valeur dois-tu placer au numérateur ? »
- **Formule :** (P(B\mid S)=? / 0,016\).
- **Voix off exacte :** « Mets la vidéo en pause. Rappelle-toi que le numérateur doit représenter la probabilité qu'un client soit en B et déclare un sinistre. »
- **Animation :** pause de cinq secondes, puis le point d'interrogation apparaît au numérateur.

### Case 3 — Correction
- **Dessin :** Cubo écrit la contribution B puis effectue la division.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « La contribution de B divisée par le total ! »
- **Formules :**
  \[
  P(S\cap B)=0,04\times0,20=0,008
  \]
  \[
  P(B\mid S)=\frac{0,008}{0,016}=0,5
  \]
  \[
  \boxed{P(B\mid S)=50\%}
  \]
- **Voix off exacte :** « Calculons d'abord la probabilité d'être en B et de déclarer un sinistre. Nous multiplions zéro virgule zéro quatre par zéro virgule deux, ce qui donne zéro virgule zéro zéro huit. Ensuite, divisons zéro virgule zéro zéro huit par la probabilité totale, zéro virgule zéro un six. Nous obtenons zéro virgule cinq, soit cinquante pour cent. »
- **Animation :** fraction progressive, puis résultat.

## PAGE 12 — Exercice 3 : QCM type examen P (65 s, 4 cases)

**Énoncé :**
- 60 % des clients ont un contrat automobile A ; 40 % ont un contrat moto M.
- (P(S\mid A)=2\%\), (P(S\mid M)=5\%\).
- Sachant qu'un sinistre est déclaré, quelle est la probabilité que le contrat soit moto ?

### Case 1 — Présentation
- **Dessin :** Lina découvre une feuille d'examen avec cinq réponses.
- **Personnage / expression :** Lina, surprise.
- **Bulle :** « Un vrai QCM d'examen ! »
- **Formules :** (P(A)=0,60), (P(M)=0,40), (P(S\mid A)=0,02), (P(S\mid M)=0,05).
- **Voix off exacte :** « Troisième exercice, format examen P. Une compagnie possède des contrats automobile et moto. Soixante pour cent des clients ont un contrat automobile et quarante pour cent un contrat moto. Les probabilités de sinistre sont respectivement deux et cinq pour cent. Sachant qu'un sinistre a été déclaré, quelle est la probabilité que le contrat soit moto ? »
- **Animation :** données à gauche, réponses à droite.

### Case 2 — Propositions
- **Dessin :** Cubo présente une feuille avec les choix.
- **Personnage / expression :** Cubo, neutre.
- **Bulle :** « Une seule bonne réponse ! »
- **Choix :**
  - A : 20 %
  - B : 40 %
  - C : 50 %
  - D : 62,5 %
  - E : 80 %
- **Voix off exacte :** « Choisis parmi les cinq propositions : vingt pour cent, quarante pour cent, cinquante pour cent, soixante-deux virgule cinq pour cent ou quatre-vingts pour cent. »
- **Animation :** chaque proposition apparaît séparément.

### Case 3 — Pause examen
- **Dessin :** Lina réfléchit, crayon à la main ; chronomètre.
- **Personnage / expression :** Lina, décidée.
- **Bulle :** « Je dois trouver la bonne réponse ! »
- **Formule :** (P(M\mid S)=?\).
- **Voix off exacte :** « Mets la vidéo en pause. Identifie d'abord la probabilité totale d'un sinistre, puis applique la formule de Bayes. »
- **Animation :** chronomètre de dix secondes.

### Case 4 — Correction détaillée
- **Dessin :** Cubo résout ; la réponse D est entourée en jaune.
- **Personnage / expression :** Cubo, joyeux.
- **Bulle :** « La réponse correcte est D ! »
- **Formules :**
  \[
  P(S)=0,60(0,02)+0,40(0,05)
  =0,012+0,020=0,032
  \]
  \[
  P(S\cap M)=0,05\times0,40=0,020
  \]
  \[
  P(M\mid S)=\frac{0,020}{0,032}=0,625
  \]
  \[
  \boxed{P(M\mid S)=62,5\%}
  \]
- **Voix off exacte :** « Première étape : calculons la probabilité totale. Zéro virgule six zéro fois zéro virgule zéro deux donne zéro virgule zéro un deux. Zéro virgule quatre zéro fois zéro virgule zéro cinq donne zéro virgule zéro deux zéro. Leur somme vaut zéro virgule zéro trois deux. Deuxième étape : calculons la probabilité d'un contrat moto avec un sinistre. Zéro virgule zéro cinq fois zéro virgule quatre zéro donne zéro virgule zéro deux zéro. Troisième étape : appliquons Bayes. Nous divisons zéro virgule zéro deux zéro par zéro virgule zéro trois deux. Nous obtenons zéro virgule six deux cinq, soit soixante-deux virgule cinq pour cent. La bonne réponse est donc D ! »
- **Animation :** calcul étape par étape ; D est encadré en jaune.

## PAGE 13 — À retenir et invitation (35 s, 3 cases)

### Case 1 — Probabilités totales
- **Dessin :** Cubo montre plusieurs chemins convergeant vers un événement.
- **Personnage / expression :** Cubo, neutre.
- **Bulle :** « Plusieurs chemins, une probabilité totale ! »
- **Formule :**
  \[
  \boxed{P(S)=\sum_{i=1}^{n}P(S\mid A_i)P(A_i)}
  \]
- **Voix off exacte :** « Première chose à retenir : les probabilités totales permettent de calculer la probabilité d'un événement en additionnant les contributions de toutes les catégories possibles. »
- **Animation :** plusieurs chemins convergent.

### Case 2 — Bayes
- **Dessin :** Cubo retourne une flèche pour montrer que l'on recherche la catégorie sachant l'événement.
- **Personnage / expression :** Cubo, décidé.
- **Bulle :** « De l'événement vers sa catégorie ! »
- **Formule :**
  \[
  \boxed{P(A_j\mid S)=\frac{P(S\mid A_j)P(A_j)}{P(S)}}
  \]
- **Voix off exacte :** « Deuxième chose à retenir : Bayes permet de retrouver la probabilité d'une catégorie sachant qu'un événement s'est produit. On divise sa contribution par la probabilité totale de cet événement. »
- **Animation :** la flèche s'inverse ; la formule se construit.

### Case 3 — Conclusion
- **Dessin :** Lina et Cubo côte à côte devant un tableau.
- **Personnages / expressions :** Lina, joyeuse ; Cubo, joyeux.
- **Bulles :** Lina : « Maintenant, je comprends Bayes ! » Cubo : « À toi de pratiquer ! »
- **Voix off exacte :** « Troisième chose à retenir : ne confonds jamais la probabilité d'un événement sachant une catégorie avec la probabilité de cette catégorie sachant l'événement. Et toi, peux-tu expliquer la différence entre ces deux formules ? Écris ta réponse en commentaire ! Si cette leçon t'a aidé, pense à liker, partager cette vidéo avec tes amis, et surtout à t'abonner à Actu-Basics pour progresser ensemble en mathématiques et en actuariat ! »
- **Animation :** icônes J'aime, commentaire, partage et abonnement, puis écran final avec Lina et Cubo.

---

## Vérification indépendante des calculs du storyboard

### Exemples résolus

| Calcul | Résultat |
|---|---:|
| (0,70\times0,02) | 0,014 |
| (0,30\times0,06) | 0,018 |
| (0,014+0,018) | 0,032 = 3,2 % |
| (0,018/0,032) | 56,25 % |
| (0,01\times0,50) | 0,005 |
| (0,04\times0,30) | 0,012 |
| (0,03\times0,20) | 0,006 |
| (0,005+0,012+0,006) | 0,023 = 2,3 % |
| (0,012/0,023) | 52,1739… % |

### Exercices

| Exercice | Résultat |
|---|---:|
| Exercice 1 : (0,01\times0,80+0,04\times0,20) | 1,6 % |
| Exercice 2 : (0,008/0,016) | 50 % |
| Exercice 3 : (0,020/0,032) | 62,5 %, réponse D |

### Erreurs fréquentes
- Moyenne simple : 4 % est incorrect ; la probabilité pondérée est 3,2 %.
- Inversion : (P(S\mid B)=6\%\) n'est pas (P(B\mid S)), qui vaut 56,25 %.

Tous les résultats de ce storyboard sont cohérents avec les paramètres affichés. Les nombres prononcés en toutes lettres doivent être synchronisés avec les chiffres affichés à l'écran.
