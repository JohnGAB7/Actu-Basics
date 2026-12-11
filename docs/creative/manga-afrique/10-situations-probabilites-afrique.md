# Dix situations contextualisées — probabilités conditionnelles, totales et Bayes

**Public :** apprenants du baccalauréat aux examens d'actuariat.  
**Périmètre :** situations fictives, contextualisées dans différents environnements africains contemporains.  
**Important :** aucun chiffre ci-dessous ne décrit une population, un pays, une entreprise ou une pratique réelle.

Chaque exemple présente deux questions : une probabilité totale et une probabilité inverse calculée avec Bayes. Les événements complémentaires sont supposés couvrir tous les cas de la situation.

## 1. Marché — qualité des mangues

Aïcha s'approvisionne auprès de deux fournisseurs.

| Donnée | Fournisseur A | Fournisseur B |
|---|---:|---:|
| Part de l'approvisionnement | 60 % | 40 % |
| Probabilité d'une mangue de bonne qualité | 90 % | 70 % |

On note Q : « la mangue est de bonne qualité ».

**Probabilité totale :**

\[
P(Q)=0,90\times0,60+0,70\times0,40
=0,54+0,28=0,82.
\]

Donc **P(Q) = 82 %**.

**Bayes :** sachant que la mangue est de bonne qualité, probabilité qu'elle vienne de A :

\[
P(A\mid Q)=\frac{0,90\times0,60}{0,82}
=\frac{0,54}{0,82}\approx0,6585366.
\]

Donc **P(A | Q) ≈ 65,85 %**.

## 2. Transport urbain — retard

Samuel choisit un bus ou un taxi collectif.

| Donnée | Bus B | Taxi collectif T |
|---|---:|---:|
| Part des trajets | 70 % | 30 % |
| Probabilité de retard | 20 % | 10 % |

On note R : « arriver en retard ».

\[
P(R)=0,70\times0,20+0,30\times0,10
=0,14+0,03=0,17.
\]

Donc **P(R) = 17 %**.

\[
P(B\mid R)=\frac{0,70\times0,20}{0,17}
=\frac{0,14}{0,17}\approx0,8235294.
\]

Donc **P(B | R) ≈ 82,35 %**.

## 3. Téléphonie mobile — connexion fiable

Fatou utilise l'un de deux opérateurs fictifs.

| Donnée | Opérateur A | Opérateur B |
|---|---:|---:|
| Part des utilisateurs | 50 % | 50 % |
| Probabilité d'une connexion fiable | 95 % | 85 % |

On note F : « connexion fiable ».

\[
P(F)=0,50\times0,95+0,50\times0,85
=0,475+0,425=0,90.
\]

Donc **P(F) = 90 %**.

\[
P(A\mid F)=\frac{0,50\times0,95}{0,90}
=\frac{0,475}{0,90}\approx0,5277778.
\]

Donc **P(A | F) ≈ 52,78 %**.

## 4. Tontine — remboursement à temps

Une association fictive examine deux groupes de membres. Les catégories sont définies uniquement pour cet exercice ; elles ne décrivent pas les pratiques réelles des tontines.

| Donnée | Groupe A (salariés) | Groupe B (indépendants) |
|---|---:|---:|
| Part des membres | 40 % | 60 % |
| Probabilité de rembourser à temps | 98 % | 90 % |

On note R : « remboursement effectué à temps ».

\[
P(R)=0,40\times0,98+0,60\times0,90
=0,392+0,540=0,932.
\]

Donc **P(R) = 93,2 %**.

\[
P(A\mid R)=\frac{0,40\times0,98}{0,932}
=\frac{0,392}{0,932}\approx0,4206009.
\]

Donc **P(A | R) ≈ 42,06 %**.

## 5. Agriculture — plants sains

Mariam compare deux fournisseurs de plants.

| Donnée | Fournisseur A | Fournisseur B |
|---|---:|---:|
| Part des plants | 70 % | 30 % |
| Probabilité qu'un plant soit sain | 95 % | 80 % |

On note S : « plant sain ».

\[
P(S)=0,70\times0,95+0,30\times0,80
=0,665+0,240=0,905.
\]

Donc **P(S) = 90,5 %**.

\[
P(A\mid S)=\frac{0,70\times0,95}{0,905}
=\frac{0,665}{0,905}\approx0,7348066.
\]

Donc **P(A | S) ≈ 73,48 %**.

## 6. Assurance santé — déclaration d'un sinistre

Une compagnie fictive propose une formule de base et une formule étendue.

| Donnée | Base B | Étendue E |
|---|---:|---:|
| Part des assurés | 60 % | 40 % |
| Probabilité d'un sinistre déclaré | 5 % | 12 % |

On note S : « sinistre déclaré ».

\[
P(S)=0,60\times0,05+0,40\times0,12
=0,030+0,048=0,078.
\]

Donc **P(S) = 7,8 %**.

\[
P(E\mid S)=\frac{0,40\times0,12}{0,078}
=\frac{0,048}{0,078}\approx0,6153846.
\]

Donc **P(E | S) ≈ 61,54 %**.

**Précaution d'interprétation :** cette association ne signifie pas que la formule étendue provoque les sinistres. Les données sont fictives.

## 7. Football — but selon le type d'adversaire

Une joueuse examine ses tirs au but dans deux catégories de rencontres.

| Donnée | Adversaire fort F | Adversaire moyen M |
|---|---:|---:|
| Part des rencontres | 30 % | 70 % |
| Probabilité de marquer | 40 % | 70 % |

On note B : « but marqué ».

\[
P(B)=0,30\times0,40+0,70\times0,70
=0,12+0,49=0,61.
\]

Donc **P(B) = 61 %**.

\[
P(M\mid B)=\frac{0,70\times0,70}{0,61}
=\frac{0,49}{0,61}\approx0,8032787.
\]

Donc **P(M | B) ≈ 80,33 %**.

## 8. Santé — test de dépistage

Un centre de santé utilise un test fictif. La prévalence, la sensibilité et le taux de faux positifs sont donnés pour cet exercice.

- Prévalence : P(M) = 10 %.
- Sensibilité : P(T | M) = 95 %.
- Taux de faux positifs : P(T | non M) = 5 %.

M signifie « personne malade » et T « test positif ».

\[
P(T)=0,95\times0,10+0,05\times0,90
=0,095+0,045=0,14.
\]

Donc **P(T) = 14 %**.

\[
P(M\mid T)=\frac{0,95\times0,10}{0,14}
=\frac{0,095}{0,14}\approx0,6785714.
\]

Donc **P(M | T) ≈ 67,86 %**.

**Précaution :** ce calcul ne permet pas d'interpréter un véritable résultat médical. Il illustre uniquement le raisonnement de Bayes sur des paramètres fictifs.

## 9. Commerce en ligne — vendeur officiel

Une plateforme fictive comporte des vendeurs officiels et d'autres vendeurs.

| Donnée | Officiel O | Autre vendeur A |
|---|---:|---:|
| Part des ventes | 40 % | 60 % |
| Probabilité d'un produit authentique | 99 % | 80 % |

On note V : « produit authentique ».

\[
P(V)=0,40\times0,99+0,60\times0,80
=0,396+0,480=0,876.
\]

Donc **P(V) = 87,6 %**.

\[
P(O\mid V)=\frac{0,40\times0,99}{0,876}
=\frac{0,396}{0,876}\approx0,4520548.
\]

Donc **P(O | V) ≈ 45,21 %**.

## 10. Agriculture et météo — saison pluvieuse

Kofi étudie deux types de périodes pour planifier les activités agricoles.

| Donnée | Saison pluvieuse P | Saison sèche S |
|---|---:|---:|
| Part des périodes | 40 % | 60 % |
| Probabilité de pluie | 70 % | 10 % |

On note R : « il pleut ».

\[
P(R)=0,40\times0,70+0,60\times0,10
=0,28+0,06=0,34.
\]

Donc **P(R) = 34 %**.

\[
P(P\mid R)=\frac{0,40\times0,70}{0,34}
=\frac{0,28}{0,34}\approx0,8235294.
\]

Donc **P(P | R) ≈ 82,35 %**.

---

## Tableau récapitulatif des résultats

| N° | Contexte | Probabilité totale | Probabilité inverse |
|---:|---|---:|---:|
| 1 | Marché | 82 % | 65,85 % |
| 2 | Transport | 17 % | 82,35 % |
| 3 | Téléphonie | 90 % | 52,78 % |
| 4 | Tontine | 93,2 % | 42,06 % |
| 5 | Agriculture | 90,5 % | 73,48 % |
| 6 | Assurance santé | 7,8 % | 61,54 % |
| 7 | Football | 61 % | 80,33 % |
| 8 | Dépistage | 14 % | 67,86 % |
| 9 | Commerce en ligne | 87,6 % | 45,21 % |
| 10 | Météo | 34 % | 82,35 % |

Tous les calculs ont été recalculés à partir des paramètres affichés. Les arrondis sont effectués à deux décimales pour les probabilités inverses.
