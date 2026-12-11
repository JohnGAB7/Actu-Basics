# Revue pédagogique — Probabilité conditionnelle (capsule Lina & Cubo)

Date : 2026-12-11  
Périmètre : script fourni dans la conversation (18 répliques), destiné à un public niveau baccalauréat visant l'examen P de la Society of Actuaries.  
Statut : **revue ChatGPT réalisée ; proposition éditoriale à intégrer/adapter par Claude ; aucune validation de production ou publication par JG n'est présumée.**

## 1. Verdict

Les deux calculs sont mathématiquement corrects :
- sachant que le résultat est pair : probabilité d'obtenir un six = **1/3** ;
- sachant que le résultat est au moins cinq : probabilité d'obtenir un six = **1/2**.

La formule est correcte sous la condition P(B) > 0. Aucun sigle n'a besoin d'être prononcé. Les principaux ajustements concernent la précision de la définition et de l'interprétation de l'univers conditionné, ainsi que l'affichage détaillé des divisions.

## 2. Problèmes relevés et corrections exactes

### Réplique 4 — définition incomplète
**Original :** « Définition. Soit B un événement de probabilité non nulle. »  
**Problème :** A intervient à la réplique suivante sans avoir été introduit.  
**Correction :** « Soient A et B deux événements, avec B de probabilité non nulle. »  
**Écran :** P(B) > 0.

### Réplique 6 — intuition imprécise
**Original :** « L'idée : B est arrivé, donc on oublie les autres résultats. »  
**Problème :** les issues ne sont pas supprimées de l'univers mathématique ; on restreint l'observation aux issues compatibles avec B.  
**Correction :** « L'idée : puisque B est réalisé, on ne considère plus que les résultats compatibles avec B. »

### Réplique 7 — notation de l'univers
**Original :** « L'univers rétrécit à deux, quatre et six. »  
**Écran original :** Ω = {1,…,6} se réduit à B = {2,4,6}.  
**Problème :** formulation susceptible de laisser croire que l'univers Ω change.  
**Correction voix :** « Notre nouvel ensemble de résultats possibles est deux, quatre et six. »  
**Écran :** afficher séparément Ω = {1,2,3,4,5,6}, puis B = {2,4,6}, avec l'annotation « On se place désormais dans B ».

### Réplique 10 — étape de calcul à rendre explicite
**Original :** « Donc un sixième divisé par un demi : un sixième fois deux, deux sixièmes, soit un tiers. »  
**Problème :** calcul exact, mais la règle de division par une fraction gagnerait à être visible.  
**Correction voix :** « Un sixième divisé par un demi, c'est un sixième multiplié par deux. Cela donne deux sixièmes, soit un tiers. »  
**Écran séquentiel :**
P(A|B) = (1/6)/(1/2)  
= (1/6) × (2/1)  
= 2/6 = 1/3.

### Réplique 13 — distinguer probabilité conjointe et conditionnelle
**Original :** « Un sixième, c'est P de A inter B : on a oublié que le résultat est pair. »  
**Problème :** le raisonnement est juste, mais la distinction entre probabilité conjointe et probabilité conditionnelle mérite d'être formulée précisément.  
**Correction :** « Un sixième, c'est la probabilité d'obtenir un six et un résultat pair, avant de tenir compte de l'information. Il faut encore diviser par la probabilité de B. »  
**Écran :** P(A∩B)=1/6 ; P(A|B)=1/3.

### Réplique 16 — détailler le second calcul
**Original :** « Un sixième divisé par un tiers : un sixième fois trois, trois sixièmes, soit un demi. »  
**Problème :** résultat exact ; montrer explicitement l'inverse de la fraction.  
**Correction :** « Un sixième divisé par un tiers, c'est un sixième multiplié par trois. On obtient trois sixièmes, soit un demi. »  
**Écran séquentiel :**
P(A|B) = (1/6)/(1/3)  
= (1/6) × (3/1)  
= 3/6 = 1/2.

### Réplique 17 — formulation de synthèse
**Original :** « À retenir : P de A sachant B égale P de A inter B, divisé par P de B. On se place dans B, puis on recompte. »  
**Amélioration facultative :** « À retenir : la probabilité de A sachant B, c'est la probabilité de A et B divisée par celle de B. On se place dans B, puis on recompte. »

## 3. Référence mathématique vérifiée

### Exemple 1 — résultat pair

Ω = {1,2,3,4,5,6}  
A = {6} ; B = {2,4,6}  
P(B) = 3/6 = 1/2  
A∩B = {6} ; P(A∩B) = 1/6

P(A|B) = (1/6)/(1/2) = (1/6) × 2 = 2/6 = **1/3**.

### Exemple 2 — résultat au moins cinq

A = {6} ; B = {5,6}  
P(B) = 2/6 = 1/3  
A∩B = {6} ; P(A∩B) = 1/6

P(A|B) = (1/6)/(1/3) = (1/6) × 3 = 3/6 = **1/2**.

## 4. Contrôle de la voix off

Le principe « aucun sigle prononcé » est respecté dans le script fourni. Les notations restent à l'écran et sont lues en toutes lettres :
- P(A) : « probabilité de A » ;
- P(A|B) : « probabilité de A sachant B » ;
- P(A∩B) : « probabilité de A inter B ».

Ne pas demander à la synthèse vocale de lire Ω ; garder ce symbole à l'écran.

## 5. Suggestions de mise en scène

1. **Le filtre de Cubo :** lorsque Cubo annonce « pair », les faces 1, 3 et 5 s'estompent ; 2, 4 et 6 restent visibles. Il s'agit d'une restriction des issues considérées, non d'une modification de Ω.
2. **L'erreur de Lina :** Lina répond spontanément « un sixième ! ». Cubo la corrige en séparant visuellement P(A∩B)=1/6 et P(A|B)=1/3.
3. **Le défi chronométré :** pour « au moins cinq », faire apparaître 5 et 6, laisser trois secondes de réflexion, puis faire sélectionner 6 parmi les deux issues possibles.

## 6. Recommandations de production et points d'attention

- La capsule de 90 secondes est un format court ; elle ne remplit pas à elle seule le format étudiant complet défini dans 00_STRATEGY/FORMAT_ETUDIANT.md (compétence, prérequis, définition, démonstration utile, 2–3 exemples, erreurs fréquentes et exercices gradués). La traiter comme une capsule d'introduction/short ou extrait, et la relier à une leçon plus complète.
- Vérifier le classement exact dans le programme probabilités et les prérequis : l'exemple suppose la maîtrise des événements, de l'univers, de l'intersection et des probabilités équiprobables.
- Le dépôt demande des éditions FR et EN simultanées pour les productions concernées. Prévoir une adaptation anglaise fidèle, non une traduction littérale, lorsque le contenu sera intégré à une fiche de production.
- Aucun statut « validé par JG », aucune mise en production ni publication n'est attribué par cette revue.
- Utiliser les assets ACTU-BASICS officiels et respecter la charte ; ne pas générer une approximation du logo.
- Conserver les animations au service de l'explication et afficher les calculs ligne par ligne.

## 7. Conclusion de relecture

Aucune erreur mathématique bloquante n'a été trouvée. Corrections prioritaires : introduire A avant la formule ; reformuler l'idée de restriction à B ; distinguer la probabilité conjointe de la conditionnelle ; détailler les divisions par 1/2 et 1/3. Le script peut ensuite servir de base à une capsule courte, sous réserve de l'intégration au programme, de l'adaptation bilingue et de la revue de production.

---
Document de revue éditoriale, pas une fiche de production exécutable.