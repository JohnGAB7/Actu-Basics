# Version vidéo muette — Probabilités totales et formule de Bayes

**Livrable :** scénario visuel prêt à animer, sans voix off et sans narration audio.  
**Public :** débutants francophones, priorité Afrique francophone.  
**Personnages :** Lina et Cubo.  
**Entreprise d'exemple :** Actu-Basics Assurance, assureur explicitement fictif.  
**Statut :** version de travail à relire et valider par JG avant rendu.  
**Durée indicative totale :** 7 min 05 s (425 secondes, pauses comprises selon le minutage proposé).

## Règle absolue de cette version

- Aucune voix off, aucun dialogue parlé, aucune narration audio.
- La vidéo doit fonctionner entièrement sans son : expressions, gestes, bulles, cartouches, schémas, formules et transitions portent tout le sens.
- Les bulles contiennent des phrases courtes, comme dans un manga. Les définitions, données et calculs sont présentés dans des cartouches ou tableaux lisibles.
- Ne pas transformer les bulles en paragraphes longs. Découper les explications en plusieurs apparitions visuelles.
- Pas de musique, bruitage ou effet sonore requis. Les animations peuvent être accompagnées plus tard d'une piste audio, mais cette piste est hors périmètre.
- Ne pas afficher de sous-titres de voix off : il n'y a pas de voix off dans cette version.
- Toutes les formules doivent être composées en rendu mathématique lisible, jamais en code LaTeX brut.
- Le texte doit rester lisible sur smartphone. Une seule idée mathématique principale par écran.
- Les nombres, unités et notations doivent rester identiques dans les bulles, les cartouches et les calculs.

## Direction de réalisation

- Format master : 16:9 horizontal, composition pensée pour être recadrable en 9:16 sans perdre les formules essentielles.
- Style : manga pédagogique original, moderne et sobre.
- Palette de travail : bleu profond, turquoise, ivoire et or doux.
- Lina incarne les questions de l'apprenant ; Cubo guide et formalise.
- Prévoir des pauses visuelles suffisantes après chaque question et chaque formule.
- Transitions simples : apparition, surlignage, déplacement de cartes, découpage de diagrammes.
- Aucun texte décoratif qui concurrence les mathématiques.

---

## Séquence 1 — L'objectif

**Durée indicative : 12 s**

**Visuel :** fond ivoire. Lina entre dans le cadre, devant trois groupes d'assurés représentés par trois ensembles de silhouettes. Cubo apparaît à côté d'un tableau.

**Bulle Lina :** « Comment trouver un risque global à partir de plusieurs groupes ? »

**Cartouche titre :** « Probabilités totales et formule de Bayes »

**Cartouche objectif :** « Calculer une probabilité globale… puis retrouver le groupe le plus probable. »

**Animation :** les trois groupes apparaissent successivement ; une flèche les relie à un résultat commun.

**Texte à conserver à l'écran :** titre et objectif pendant au moins 3 secondes.

## Séquence 2 — La situation

**Durée indicative : 18 s**

**Visuel :** agence contemporaine d'Actu-Basics Assurance. Un cartouche discret précise : « Assureur fictif ». Lina examine trois dossiers illustrés.

**Bulles Lina :**
- « Certains utilisent leur véhicule pour leurs déplacements personnels… »
- « D'autres font des livraisons… »
- « Et d'autres transportent des passagers. »

**Cartouches catégories :**
- « Déplacements personnels »
- « Livraisons »
- « Transport de passagers »

**Bulle Cubo :** « Les risques peuvent être différents selon l'usage. »

**Animation :** les trois dossiers se rangent en trois colonnes distinctes.

## Séquence 3 — Les groupes forment une partition

**Durée indicative : 28 s**

**Visuel :** Cubo dessine un grand rectangle représentant l'univers (Omega), puis le divise en régions (B_1,B_2,ldots,B_n).

**Bulle Cubo :** « Chaque cas appartient à un seul groupe. »

**Cartouche 1 :** « Deux groupes différents ne se chevauchent pas. »

[
B_icap B_j=arnothingquad (i
e j)
]

**Cartouche 2 :** « Ensemble, les groupes couvrent tous les cas possibles. »

[
igcup_{i=1}^{n}B_i=Omega
]

**Cartouche 3 :** « Leurs probabilités totalisent 1. »

[
sum_{i=1}^{n}P(B_i)=1
]

**Animation :** les zones se colorent l'une après l'autre, sans chevauchement, jusqu'à remplir tout (Omega).

## Séquence 4 — La formule des probabilités totales

**Durée indicative : 24 s**

**Visuel :** Lina regarde un événement (A) qui traverse le schéma de partition. Cubo isole les morceaux de (A) dans chaque groupe.

**Bulle Lina :** « On peut découper A selon les groupes ? »

**Bulle Cubo :** « Exactement. Puis on additionne les morceaux. »

**Formule centrale :**

[
P(A)=sum_{i=1}^{n}P(Amid B_i)P(B_i)
]

**Cartouche de lecture :** « Risque dans le groupe × poids du groupe, puis somme des groupes. »

**Petit cartouche de rigueur :** « On suppose (P(B_i)>0) pour définir chaque (P(Amid B_i)). »

**Animation :** chaque morceau de (A) s'illumine ; la formule apparaît terme par terme.

## Séquence 5 — Comprendre l'intuition avec 100 assurés

**Durée indicative : 22 s**

**Visuel :** cent silhouettes se répartissent en trois groupes.

**Cartouches :**
- « 40 — déplacements personnels »
- « 35 — livraisons »
- « 25 — transport de passagers »

[
100=40+35+25
]

**Bulle Lina :** « Les groupes n'ont pas la même taille ! »

**Cartouches de taux :**
- « 5 % de sinistres »
- « 8 % de sinistres »
- « 12 % de sinistres »

**Bulle Cubo :** « Le poids de chaque groupe compte aussi. »

**Animation :** les silhouettes sont réparties en trois colonnes proportionnelles ; les taux apparaissent au-dessus de chaque colonne.

## Séquence 6 — Exemple 1 : calculer le risque global

**Durée indicative : 38 s**

**Visuel :** tableau à trois lignes. Lina suit les opérations du doigt.

| Usage | Poids du groupe | Taux de sinistre |
|---|---:|---:|
| Personnel | 0,40 | 0,05 |
| Livraisons | 0,35 | 0,08 |
| Passagers | 0,25 | 0,12 |

**Bulle Cubo :** « Multiplie chaque taux par le poids de son groupe. »

**Calcul animé, une ligne à la fois :**

[
0{,}05	imes0{,}40=0{,}020
]

[
0{,}08	imes0{,}35=0{,}028
]

[
0{,}12	imes0{,}25=0{,}030
]

**Bulle Lina :** « Maintenant, j'additionne les trois contributions ! »

[
0{,}020+0{,}028+0{,}030=0{,}078
]

[
oxed{P(C)=0{,}078=7{,}8%}
]

**Bulle Cubo :** « Le risque global de sinistre est de 7,8 %. »

**Animation :** les trois contributions se rassemblent dans une jauge globale. Garder le résultat final visible 4 secondes.

## Séquence 7 — Changer de question : formule de Bayes

**Durée indicative : 28 s**

**Visuel :** un dossier de sinistre est placé au centre. Les trois catégories d'usage apparaissent derrière lui.

**Bulle Lina :** « Si un sinistre a eu lieu, quel usage est le plus probable ? »

**Bulle Cubo :** « Cette fois, on part de l'événement observé pour retrouver le groupe. »

**Cartouche :** « Probabilités totales : groupe → événement »

**Cartouche :** « Bayes : événement observé → groupe »

**Formule centrale :**

[
P(B_kmid A)=rac{P(Amid B_k)P(B_k)}{P(A)}
]

**Animation :** la flèche du schéma s'inverse ; le sinistre observé devient le point de départ.

## Séquence 8 — Exemple 2 : retrouver l'usage après un sinistre

**Durée indicative : 38 s**

**Visuel :** Cubo met en évidence la catégorie « transport de passagers ».

**Cartouche données :**

[
P(T)=0{,}25,quad P(Cmid T)=0{,}12
]

[
P(C)=0{,}078
]

**Bulle Lina :** « Je cherche la probabilité d'être dans T sachant C. »

**Calcul en trois apparitions :**

[
P(Tmid C)=rac{P(Cmid T)P(T)}{P(C)}
]

[
=rac{0{,}12	imes0{,}25}{0{,}078}
=rac{0{,}030}{0{,}078}
]

[
=rac{5}{13}approx38{,}46%
]

**Bulle Cubo :** « Parmi les sinistres, environ 38,46 % concernent ce groupe. »

**Animation :** le numérateur est surligné, puis le dénominateur, puis le résultat. Garder le résultat final visible 4 secondes.

## Séquence 9 — Exemple 3 : un dossier signalé

**Durée indicative : 42 s**

**Visuel :** deux piles de dossiers, « risque élevé » et « risque normal ».

**Cartouches données :**

[
P(H)=0{,}20,quad P(N)=0{,}80
]

[
P(Fmid H)=0{,}70,quad P(Fmid N)=0{,}10
]

**Bulle Lina :** « Le dossier est signalé. Quelle est la probabilité qu'il soit à risque élevé ? »

**Étape 1 — Probabilité d'un signalement :**

[
P(F)=0{,}70	imes0{,}20+0{,}10	imes0{,}80
]

[
P(F)=0{,}14+0{,}08=0{,}22
]

**Étape 2 — Formule de Bayes :**

[
P(Hmid F)=rac{0{,}70	imes0{,}20}{0{,}22}
]

[
=rac{0{,}14}{0{,}22}
=rac{7}{11}approx63{,}64%
]

**Bulle Cubo :** « Parmi les dossiers signalés, environ 63,64 % sont à risque élevé. »

**Animation :** les deux piles convergent vers la pile « signalé » ; la part correspondant à (H) est mise en évidence.

## Séquence 10 — Erreur fréquente : additionner les taux

**Durée indicative : 22 s**

**Visuel :** Lina écrit sur un tableau :

[
5%+8%+12%=25%
]

Un tampon rouge apparaît : **FAUX !**

**Bulle Lina :** « J'ai additionné les trois taux… »

**Bulle Cubo :** « Mais les groupes n'ont pas le même poids ! »

**Correction affichée :**

[
0{,}05	imes0{,}40+
0{,}08	imes0{,}35+
0{,}12	imes0{,}25
=7{,}8%
]

**Animation :** le calcul erroné est barré ; les poids sont ajoutés devant chaque taux.

## Séquence 11 — Erreur fréquente : inverser les conditionnelles

**Durée indicative : 22 s**

**Visuel :** Lina échange les deux expressions sur un tableau.

[
P(Tmid C)=P(Cmid T)
]

Tampon rouge : **FAUX !**

**Bulle Cubo :** « Ce ne sont pas les mêmes questions. »

**Comparaison affichée :**

[
P(Cmid T)=12%
]

« Risque de sinistre dans le groupe T »

[
P(Tmid C)approx38{,}46%
]

« Probabilité d'être dans le groupe T après un sinistre »

**Bulle Lina :** « Pour inverser la condition, j'utilise Bayes ! »

**Animation :** deux flèches de sens opposés apparaissent avec les deux formulations.

## Séquence 12 — Exercice 1 : probabilité globale

**Durée indicative : 28 s**

**Visuel :** écran d'exercice, Lina tend un feutre au spectateur.

**Cartouche énoncé :** « Deux groupes représentent 40 % et 60 % des assurés. Leurs taux de sinistre sont 5 % et 2 %. Quelle est la probabilité globale d'un sinistre ? »

**Bulle Lina :** « À toi de jouer ! »

**Cartouche pause :** « PAUSE — Essaie avant de révéler la correction. »

**Correction révélée après une pause de 5 secondes :**

[
P(C)=0{,}05	imes0{,}40+0{,}02	imes0{,}60
]

[
=0{,}020+0{,}012=0{,}032
]

[
oxed{P(C)=3{,}2%}
]

**Bulle Cubo :** « N'oublie pas de pondérer chaque taux. »

## Séquence 13 — Exercice 2 : probabilité après observation

**Durée indicative : 36 s**

**Visuel :** deux groupes A et B apparaissent.

**Cartouche énoncé :** « A représente 20 % des assurés avec 10 % de sinistres. B représente 80 % des assurés avec 2 % de sinistres. Sachant qu'un sinistre a eu lieu, quelle est la probabilité que l'assuré appartienne à A ? »

**Bulle Lina :** « Je calcule d'abord le risque global. »

**Cartouche pause :** « PAUSE — Résous les deux étapes. »

**Correction :**

[
P(C)=0{,}10	imes0{,}20+0{,}02	imes0{,}80
]

[
P(C)=0{,}020+0{,}016=0{,}036
]

[
P(Amid C)=rac{0{,}10	imes0{,}20}{0{,}036}
]

[
=rac{0{,}020}{0{,}036}
=rac{5}{9}approx55{,}56%
]

**Bulle Cubo :** « La réponse est environ 55,56 %. »

## Séquence 14 — QCM de type examen P

**Durée indicative : 42 s**

**Visuel :** Lina devant un écran d'examen. Les cinq réponses apparaissent une à une.

**Cartouche énoncé :** « A, B et C représentent respectivement 20 %, 50 % et 30 % des assurés. Leurs taux de sinistre sont 8 %, 3 % et 1 %. Sachant qu'un sinistre a eu lieu, quelle est la probabilité que l'assuré appartienne à A ? »

**Choix affichés :**

- A. 32 %
- B. 40 %
- C. 47,06 %
- D. 55 %
- E. 68 %

**Bulle Lina :** « Choisis une seule réponse ! »

**Cartouche pause :** « PAUSE — 20 secondes pour répondre. »

**Correction :**

[
P(S)=0{,}08	imes0{,}20+
0{,}03	imes0{,}50+
0{,}01	imes0{,}30
]

[
P(S)=0{,}016+0{,}015+0{,}003=0{,}034
]

[
P(Amid S)=rac{0{,}016}{0{,}034}
=rac{8}{17}approx47{,}06%
]

**Réponse encadrée : C. 47,06 %.**

**Bulle Cubo :** « La bonne réponse est C. »

## Séquence 15 — Synthèse et clôture

**Durée indicative : 25 s**

**Visuel :** Lina et Cubo côte à côte. Deux grandes cartes récapitulatives apparaissent.

**Carte 1 :** « Probabilités totales : des groupes vers le résultat global. »

[
P(A)=sum_iP(Amid B_i)P(B_i)
]

**Carte 2 :** « Bayes : de l'événement observé vers le groupe. »

[
P(B_kmid A)=rac{P(Amid B_k)P(B_k)}{P(A)}
]

**Bulle Lina :** « Je sais maintenant calculer le risque global et retrouver le groupe ! »

**Bulle Cubo :** « Vérifie toujours le sens de la probabilité conditionnelle. »

**Cartouche final :** « Et toi, quelle différence fais-tu entre (P(Amid B)) et (P(Bmid A)) ? »

**Cartouche appel à l'action :** « Réponds en commentaire • Aime • Partage • Abonne-toi »

**Animation :** les deux formules restent côte à côte ; fondu final sur le titre ACTU-BASICS.

---

## Tableau de contrôle des résultats affichés

| Séquence | Résultat attendu |
|---|---:|
| 6 — Risque global principal | 7,8 % |
| 8 — (P(Tmid C)) | 38,46 % |
| 9 — (P(Hmid F)) | 63,64 % |
| 10 — Erreur d'addition | 25 % faux ; 7,8 % correct |
| 12 — Exercice 1 | 3,2 % |
| 13 — Exercice 2 | 55,56 % |
| 14 — QCM | C : 47,06 % |

## Consignes de remise à Claude

1. Utiliser ce fichier comme base du montage muet ; ne pas réintroduire de voix off ni de dialogue audio dans cette version.
2. Préserver les bulles, cartouches, formules et temps de lecture. Les textes doivent être corrigés avant le rendu final.
3. Vérifier indépendamment tous les calculs et la lisibilité des formules.
4. Préparer un projet vidéo avec pistes audio vides ou désactivées, et conserver les textes à l'écran dans des calques éditables.
5. Fournir un export muet de prévisualisation et les sources éditables du montage.
6. Préparer séparément une version de travail destinée à recevoir une voix off ultérieure : ne pas incruster ni synchroniser de narration tant que JG ne l'a pas demandée.
7. Ne pas publier, fusionner, modifier le moteur ou toucher aux fiches validées sans validation explicite de JG.
8. Nom de l'assureur : **Actu-Basics Assurance** dans cette édition française (**Actu-Basics Insurance** en anglais, DEC-037), explicitement fictif.

## Livrables attendus de la phase vidéo muette

- Un export vidéo sans audio.
- Le projet source éditable avec calques de texte distincts.
- Les assets graphiques originaux de Lina et Cubo, séparés du montage.
- Une liste des textes écran exportable pour la future adaptation voix off.
- Une vérification finale du rendu mobile et desktop.

**Important :** ce document est un scénario de réalisation, pas un fichier vidéo rendu.