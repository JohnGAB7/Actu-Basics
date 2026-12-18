# Parcours actuariel en manga : inventaire, ordre de refonte et méthode

**Statut : une vidéo manga par séance d'Actuarial Lab, adopté par JG (DEC-086, 16/12/2026, remplace le découpage en 21 vidéos de DEC-085) ; fil rouge et créneau de publication encore proposés.** Version 1 du 15/12/2026 (fil « Refaire le Parcours Actuariat en manga »), écrite pour appliquer DEC-082 : les vidéos du Parcours actuariel sont refaites en manga, comme les dernières vidéos du Parcours statistique et d'Excel, chaque refonte meilleure que la précédente. Voix : Qwen3 en français, Chatterbox en anglais (DEC-043).

English playlist: « Actuarial path ».

## 1. Inventaire de l'existant (état du 15/12/2026)

Sources : `contenus/registre-publications.yaml`, en-têtes des fiches `contenus/fiches/2026-11-act-*.yaml`, `docs/actuariat/videos-seances.yaml`.

### Vidéos en ligne (ancien format, sans manga)

| Vidéo (titre publié) | Fiche | En ligne depuis | Ce qu'elle devient |
|---|---|---|---|
| Actuaire : comment les maths aident à prendre des décisions face au risque | `act-a0-01` | 11/11 | vidéo 1 (introduction) |
| 1 000 € aujourd'hui ou dans 30 ans : est-ce vraiment la même somme ? | `act-a1-01` | 11/11 | vidéos 2 et 3 (A1 s01) |
| Pourquoi le coût moyen des sinistres est-il plus prévisible avec 10 000 contrats ? | `act-a2-01` | 11/11 | vidéo 11 (A2 s04) |
| Intérêt simple, intérêt composé et annuités : la valeur du temps | `act-a1-s01` | 29/11 | vidéo 3 (A1 s01) |
| Taux nominaux et paiements mensuels : 6 % par an, est-ce vraiment 6 % ? | `act-a1-s02` | 29/11 | vidéo 4 (A1 s02) |
| Perpétuités et annuités variables : combien vaut une rente qui ne s'arrête jamais ? | `act-a1-s03` | 02/12 | vidéo 5 (A1 s03) |
| Prêts et amortissement : dans une mensualité, combien rembourse vraiment ? | `act-a1-s04` | 03/12 | vidéo 6 (A1 s04) |
| Obligations et courbe des taux : pourquoi le prix baisse quand les taux montent ? | `act-a1-s05` | 04/12 | vidéo 7 (A1 s05) |

Plus six extraits verticaux des trois pilotes (`act-x-*`, validés le 11/11) et la capsule « La valeur du temps » (`act-a1-c01`, site du parcours). Ils sont remplacés par les Shorts des nouvelles vidéos.

### Écrites, jamais publiées (brouillons, pause DEC-021 levée par DEC-041)

| Séance | Fiche | Ce qu'elle devient |
|---|---|---|
| Probabilités conditionnelles et formule de Bayes | `act-a2-s01` (+ manga Bayes de la PR #79, DEC-038) | vidéo 8 (A2 s01) |
| Nombre de sinistres : binomiale et Poisson | `act-a2-s02` | vidéo 9 (A2 s02) |
| Montant d'un sinistre : lois continues | `act-a2-s03` | vidéo 10 (A2 s03) |
| Mutualisation et loi des grands nombres | `act-a2-s04` (+ PR #74) | vidéo 11 (A2 s04) |
| Fréquence, sévérité et charge totale | `act-a2-s05` | vidéo 12 (A2 s05) |
| Prime pure, franchise et prime commerciale | `act-a2-s06` | vidéo 13 (A2 s06) |
| Estimer une loi de sinistres : la méthode des moments | `act-a2b-s01` | vidéo 14 (A2b s01) |
| Le maximum de vraisemblance | `act-a2b-s02` | vidéo 15 (A2b s02) |
| Intervalles de confiance | `act-a2b-s03` | vidéo 16 (A2b s03) |
| Tests d'adéquation | `act-a2b-s04` | vidéo 17 (A2b s04) |

Ces brouillons gardent leur valeur : les séances sources de JG (dépôt `parcours-actuariel`), les chiffres déjà vérifiés et les faits sourcés. La refonte reprend leurs **compétences** et leurs **contrôles**, pas leur mise en scène.

## 2. Découpage adopté : une vidéo manga par séance d'Actuarial Lab (DEC-086)

Le Parcours actuariel est aligné sur le site Actuarial Lab (dépôt public `JohnGAB7/AB-Actuarial-Lab`, `contenus/parcours.yaml`) : chaque séance du site a sa vidéo (champ `actu_basics.videos`, un identifiant YouTube par langue), et la même vidéo alimente YouTube. Chaque vidéo est **complète** : elle reprend tout ce que contenaient les anciennes vidéos du parcours sur la même matière, pour que rien ne se perde, et aucune vidéo n'en recouvre une autre (JG, 16/12/2026 : « si certaines vidéos seront imbriquées dans d'autres, ça ne sert à rien »).

| Ordre | Vidéo | Séance du Lab | Reprend (anciennes vidéos et fiches) |
|---|---|---|---|
| 1 | Le métier d'actuaire : risque, contrat d'assurance et prime pure (faite, PR #155) | introduction du parcours | `act-a0-01` et ses extraits |
| 2 | Intérêt simple et intérêt composé : faire grandir une somme (faite, PR #158) | prérequis de A1 s01 | `act-a1-01` (en partie), début de `act-a1-s01` |
| 3 | Intérêt composé et annuités certaines | A1 s01 | `act-a1-01`, `act-a1-s01`, capsule `act-a1-c01` ; fiche « Actualisation, facteur v et taux d'escompte » (branche `claude/project-thread-2avjyc-video03`, non rendue) reprise en chapitres |
| 4 | Taux nominaux et paiements mensuels | A1 s02 | `act-a1-s02` |
| 5 | Perpétuités et annuités variables | A1 s03 | `act-a1-s03` |
| 6 | Prêts, amortissement et taux de rendement | A1 s04 | `act-a1-s04` |
| 7 | Obligations et courbe des taux | A1 s05 | `act-a1-s05` |
| 8 | Probabilités conditionnelles et formule de Bayes | A2 s01 | `act-a2-s01`, manga Bayes de la PR #79 (DEC-038) |
| 9 | Nombre de sinistres : binomiale et Poisson | A2 s02 | `act-a2-s02` |
| 10 | Montant d'un sinistre : lois continues | A2 s03 | `act-a2-s03` |
| 11 | Mutualisation et loi des grands nombres | A2 s04 | `act-a2-01`, `act-a2-s04` (PR #74) |
| 12 | Fréquence, sévérité et charge totale | A2 s05 | `act-a2-s05` |
| 13 | Prime pure, franchise et prime commerciale | A2 s06 | `act-a2-s06` ; renvoie à la vidéo 1 et va plus loin (portefeuille, plusieurs sinistres, type examen) |
| 14 | Estimer une loi de sinistres : la méthode des moments | A2b s01 | `act-a2b-s01` |
| 15 | Le maximum de vraisemblance | A2b s02 | `act-a2b-s02` |
| 16 | Intervalles de confiance : quelle précision pour une fréquence ? | A2b s03 | `act-a2b-s03` |
| 17 | La loi colle-t-elle aux données ? Tests d'adéquation | A2b s04 | `act-a2b-s04` |
| 18 | Force de mortalité et espérance de vie | A3 s01 | nouveau |
| 19 | Valeur actuelle d'une assurance | A3 s02 | nouveau |

Les séances suivantes du Lab (A3+, A4…, retraite, non-vie, ALM, risque) auront leur vidéo à mesure qu'elles sont écrites sur le site. Titres repris du site ; la vidéo peut ajouter un sous-titre qui nomme les compétences. Les recouvrements avec le Parcours probabilités (vidéos 8 à 10) et le Parcours statistique (14 à 17) restent à accorder sur l'issue #88 : la vidéo actuarielle part d'un problème d'assurance et renvoie à l'autre parcours pour les bases.

Les vidéos « Actualisation, facteur v et taux d'escompte » et « Taux équivalents » du plan précédent ne sont pas produites à part : elles sont contenues dans les séances A1 s01 et A1 s02.

## 3. Fil rouge

Le fil rouge validé (DEC-020, `docs/actuariat/FIL-ROUGE.md`) est le contrat d'épargne-pension de Léa chez Actu-Basics Assurance (100 € par mois de 30 à 65 ans, taux fictif de 4 %). Proposition pour le manga : **Marvette** (personnage récurrent, DEC-074) signe ce contrat, avec les mêmes chiffres ; **John**, actuaire, construit le contrat composante après composante ; **Lina et Cubo** apprennent et font les exercices ; **Andrea** peut porter les parties statistiques (A2b). Rien de nouveau à dessiner pour les personnages. À valider par JG ; sinon, Léa devient un nouveau personnage (planche à faire dessiner).

Actu-Basics Assurance (FR) et Actu-Basics Insurance (EN), toujours annoncée comme fictive (DEC-037).

## 4. Ce que chaque refonte reprend des réalisations récentes

Liste de contrôle pour chaque vidéo, tirée des vidéos 1 à 6 du Parcours statistique et de la vidéo longue Excel :

1. **Structure** (`00_STRATEGY/FORMAT_ETUDIANT.md`) : salutations (DEC-057), accroche avec la question d'examen dans les 30 premières secondes (DEC-067), prérequis, plan, chapitres au format étudiant (définition formelle puis explication simple), exercices gradués avec énoncé complet d'abord (DEC-058), exercice de synthèse qui reprend l'accroche, résumé, appel à l'action et question au public, titre de la vidéo suivante, mot de fin.
2. **Style de la vidéo 6** (DEC-066) : décor qui se dessine trait par trait, leçon à la craie au tableau, crayon visible, profondeur, jingle, ambiances et bruitages ElevenLabs (DEC-065), personnages qui parlent et clignent ; effets réservés aux ouvertures de vidéo et de chapitre (DEC-061).
3. **Animations vectorielles** (DEC-059, 061, 062) : chaque calcul de capitalisation, d'actualisation, d'annuité ou de prix d'obligation se déroule en Manim (frise des flux, somme géométrique qui se replie, courbe des taux) ; seulement là où cela aide à comprendre.
4. **Cartes de chapitre animées** et fondus entre chapitres (idée de DEC-080 pour les compilations), une seule salutation, gros logo une seule fois.
5. **Plan d'ouverture animé** (DEC-064, 070) : prompt et image de départ demandés à JG pour chaque vidéo, intégré dès réception (rendu en deux temps, voix en cache, PR #122).
6. **Images d'abord** (DEC-052, 063) : Pixabay d'abord, prompt ChatGPT complet par image seulement si rien ne convient (DEC-056).
7. **Voix** : Qwen3 (FR) et Chatterbox (EN), débit 0,9, morceaux d'au moins quatre mots commençant par une majuscule (DEC-044), aucun sigle prononcé, clôture au tutoiement ; -14 LUFS.
8. **Pièges connus** : police Comic Neue sans Σ, ≈, √, ≤, →, × ni indices Unicode (écrire en mots ou en formule) ; énoncé d'exercice de deux lignes au plus ; ffmpeg 8 du runner (commandes découpées, issue #88) ; ne pas pousser pendant un rendu ; une branche de rendu par vidéo.
9. **Livraison** (DEC-075) : dossier `actu-basics/parcours-actuariel/video-NN-<titre>/` dans la bibliothèque (vidéos FR et EN, sous-titres, miniatures, fiches-résumés PDF, fiche de mise en ligne, `shorts/` avec 3 à 5 Shorts sans logo, DEC-071), date au calendrier global (DEC-081) et annonce sur #88.
10. **Contrôle** : chaque nombre recalculé par `verifier` ; relecture des faits externes (examens, organismes) avant rendu ; rien n'est publié sans JG.

À chaque vidéo livrée, ajouter ici ce qu'elle a appris (section 6), pour que la suivante fasse mieux.

## 5. Programmation (proposition, DEC-081)

- **Vidéo longue** : un jour fixe pour le parcours, proposé le **vendredi** (FR 10 h, EN 16 h, heure de Bruxelles), une vidéo par semaine dès qu'elle est validée. Le dimanche reste au Parcours statistique et le mercredi aux vidéos hors parcours (Excel…).
- **Shorts** : trois par vidéo, du **samedi au lundi à 12 h (FR) et 20 h (EN)**, pour ne pas tomber à la même heure que les Shorts du Parcours statistique (mar.–ven. 18 h) et d'Excel (sam. et lun. 18 h).
- **Première date possible** : vendredi 08/01/2027 pour la vidéo 1 ; puis une vidéo par vendredi dans l'ordre du tableau de la section 2, si JG la valide d'ici là ; la date exacte entre au calendrier à la livraison.
- **Anciennes vidéos** : elles restent en ligne jusqu'à la sortie de leur refonte ; JG décide ensuite de les passer en privé ou non (registre `contenus/registre-publications.yaml`).

## 6. Ce que chaque vidéo a appris

(À compléter à chaque livraison.)
