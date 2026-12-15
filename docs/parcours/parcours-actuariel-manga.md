# Parcours actuariel en manga : inventaire, ordre de refonte et méthode

**Statut : découpage en 21 vidéos adopté par JG (DEC-085, 15/12/2026) ; fil rouge et créneau de publication encore proposés.** Version 1 du 15/12/2026 (fil « Refaire le Parcours Actuariat en manga »), écrite pour appliquer DEC-082 : les vidéos du Parcours actuariel sont refaites en manga, comme les dernières vidéos du Parcours statistique et d'Excel, chaque refonte meilleure que la précédente. Voix : Qwen3 en français, Chatterbox en anglais (DEC-043).

English playlist: « Actuarial path ».

## 1. Inventaire de l'existant (état du 15/12/2026)

Sources : `contenus/registre-publications.yaml`, en-têtes des fiches `contenus/fiches/2026-11-act-*.yaml`, `docs/actuariat/videos-seances.yaml`.

### Vidéos en ligne (ancien format, sans manga)

| Vidéo (titre publié) | Fiche | En ligne depuis | Ce qu'elle devient |
|---|---|---|---|
| Actuaire : comment les maths aident à prendre des décisions face au risque | `act-a0-01` | 11/11 | vidéo 1 |
| 1 000 € aujourd'hui ou dans 30 ans : est-ce vraiment la même somme ? | `act-a1-01` | 11/11 | fondue dans les vidéos 2 et 3 |
| Pourquoi le coût moyen des sinistres est-il plus prévisible avec 10 000 contrats ? | `act-a2-01` | 11/11 | fondue dans la vidéo 13 |
| Intérêt simple, intérêt composé et annuités : la valeur du temps | `act-a1-s01` | 29/11 | vidéos 2, 3, 4 et 5 |
| Taux nominaux et paiements mensuels : 6 % par an, est-ce vraiment 6 % ? | `act-a1-s02` | 29/11 | vidéos 4 et 5 |
| Perpétuités et annuités variables : combien vaut une rente qui ne s'arrête jamais ? | `act-a1-s03` | 02/12 | vidéo 6 |
| Prêts et amortissement : dans une mensualité, combien rembourse vraiment ? | `act-a1-s04` | 03/12 | vidéo 7 |
| Obligations et courbe des taux : pourquoi le prix baisse quand les taux montent ? | `act-a1-s05` | 04/12 | vidéo 8 |

Plus six extraits verticaux des trois pilotes (`act-x-*`, validés le 11/11) et la capsule « La valeur du temps » (`act-a1-c01`, site du parcours). Ils sont remplacés par les Shorts des nouvelles vidéos.

### Écrites, jamais publiées (brouillons, pause DEC-021 levée par DEC-041)

| Séance | Fiche | Ce qu'elle devient |
|---|---|---|
| Probabilités conditionnelles et formule de Bayes | `act-a2-s01` (+ manga Bayes de la PR #79, DEC-038) | vidéo 10 |
| Nombre de sinistres : binomiale et Poisson | `act-a2-s02` | vidéo 11 |
| Montant d'un sinistre : lois continues | `act-a2-s03` | vidéo 12 |
| Mutualisation et loi des grands nombres | `act-a2-s04` (+ PR #74) | vidéo 13 |
| Fréquence, sévérité et charge totale | `act-a2-s05` | vidéo 14 |
| Prime pure, franchise et prime commerciale | `act-a2-s06` | vidéo 15 |
| Estimer une loi de sinistres : la méthode des moments | `act-a2b-s01` | vidéo 17 |
| Le maximum de vraisemblance | `act-a2b-s02` | vidéo 18 |
| Intervalles de confiance | `act-a2b-s03` | vidéo 19 |
| Tests d'adéquation | `act-a2b-s04` | vidéo 20 |

Ces brouillons gardent leur valeur : les séances sources de JG (dépôt `parcours-actuariel`), les chiffres déjà vérifiés et les faits sourcés. La refonte reprend leurs **compétences** et leurs **contrôles**, pas leur mise en scène.

## 2. Découpage proposé : une vidéo = deux ou trois compétences

Les anciennes séances couvraient jusqu'à six notions en 15 minutes (a1/s01). Le Parcours statistique a montré qu'une vidéo manga au format étudiant (définition, formule, démonstration, deux ou trois exemples, erreurs, trois exercices) tient deux ou trois compétences en 15 à 25 minutes. D'où un nouveau découpage, avec des titres qui nomment les compétences, comme dans le Parcours statistique, et le rattachement aux examens de `PARCOURS-ACTUARIAT-v3.md` (à dire avec prudence).

| N° | Titre (FR) | Title (EN) | Reprend | Examen |
|---:|---|---|---|---|
| | **A0 · Le métier** | | | |
| 1 | Le métier d'actuaire : risque, contrat d'assurance et prime pure | The actuarial profession: risk, the insurance contract and the pure premium | A0.01 et ses 2 extraits | orientation |
| | **A1 · Mathématiques financières** | | | |
| 2 | Intérêt simple et intérêt composé : faire grandir une somme | Simple and compound interest: growing a sum of money | a1/s01, A1.01 | SOA FM |
| 3 | Actualisation, facteur v et taux d'escompte | Discounting, the factor v and the rate of discount | a1/s01, A1.01, capsule C1 | SOA FM |
| 4 | Taux équivalents : nominal, effectif et force d'intérêt | Equivalent rates: nominal, effective and force of interest | a1/s01, a1/s02 | SOA FM |
| 5 | Annuités certaines : valeur actuelle, valeur acquise, paiements mensuels | Annuities certain: present value, accumulated value, monthly payments | a1/s01, a1/s02 | SOA FM |
| 6 | Perpétuités et annuités variables | Perpetuities and varying annuities | a1/s03 | SOA FM |
| 7 | Prêts : amortissement, capital restant dû et taux de rendement | Loans: amortization, outstanding balance and yield rate | a1/s04 | SOA FM |
| 8 | Obligations : prix, rendement et courbe des taux | Bonds: price, yield and the yield curve | a1/s05 | SOA FM |
| 9 | Mathématiques financières : trois problèmes de type examen | Financial mathematics: three exam-style problems | nouveau (v3 §2.4) | SOA FM |
| | **A2 · Probabilités pour l'assurance** | | | |
| 10 | Probabilités conditionnelles et formule de Bayes | Conditional probability and Bayes' formula | a2/s01, manga Bayes (DEC-038) | SOA P |
| 11 | Nombre de sinistres : lois binomiale et de Poisson | Claim counts: binomial and Poisson distributions | a2/s02 | SOA P |
| 12 | Montant d'un sinistre : lois exponentielle, de Pareto et lognormale | Claim size: exponential, Pareto and lognormal distributions | a2/s03 | SOA P |
| 13 | Mutualisation et loi des grands nombres | Pooling and the law of large numbers | a2/s04, A2.01 et ses 2 extraits | SOA P |
| 14 | Fréquence, sévérité et charge totale | Frequency, severity and aggregate losses | a2/s05 | SOA P |
| 15 | Prime pure, franchise et prime commerciale | Pure premium, deductibles and gross premium | a2/s06 | SOA P |
| 16 | Probabilités pour l'assurance : trois problèmes de type examen | Probability for insurance: three exam-style problems | nouveau | SOA P |
| | **A2b · Statistique pour l'assurance** | | | |
| 17 | Estimer une loi de sinistres : la méthode des moments | Fitting a claim distribution: the method of moments | a2b/s01 | SRM, CS1 |
| 18 | Le maximum de vraisemblance | Maximum likelihood estimation | a2b/s02 | SRM, CS1 |
| 19 | Intervalles de confiance pour une fréquence de sinistres | Confidence intervals for a claim frequency | a2b/s03 | SRM, CS1 |
| 20 | Tests d'adéquation : khi-deux et Kolmogorov-Smirnov | Goodness-of-fit tests: chi-square and Kolmogorov-Smirnov | a2b/s04 | SRM, CS1 |
| 21 | Statistique pour l'assurance : trois problèmes de type examen | Statistics for insurance: three exam-style problems | nouveau | SRM, CS1 |

Ensuite, A3 et suivants (vie et mortalité, provisions, non-vie, tarification…) sont des vidéos nouvelles, écrites directement en manga (plan `docs/actuariat/A3-PLAN.md`, brouillon a3/s01).

**Ordre de production** : dans l'ordre du tableau. La vidéo 1 (le métier) ouvre le parcours, présente John, actuaire, et le fil rouge ; elle ne dépend d'aucune autre. La progression est stricte : chaque vidéo ne s'appuie que sur les précédentes ou sur le Parcours statistique (prérequis dits à l'écran, avec le titre de la vidéo qui les enseigne).

**À arbitrer depuis DEC-084** : le Parcours probabilités (DEC-084) va jusqu'au niveau de l'examen P et pose qu'aucune vidéo de probabilités n'est faite deux fois. Les vidéos 10 à 12 (Bayes, binomiale et Poisson, lois continues) recoupent ce parcours. Proposition : elles deviennent des vidéos d'application à l'assurance (fréquence et coût des sinistres d'Actu-Basics Assurance) qui renvoient au Parcours probabilités pour la théorie, ou elles sortent du Parcours actuariel. À accorder sur #88 et à faire trancher par JG avant d'écrire la vidéo 10.

**Recouvrements à surveiller** : la vidéo 10 (Bayes) recoupe le manga Bayes de la PR #79 (fil « Produire les vidéos du parcours statistique ») et le futur Parcours probabilités ; les vidéos 17 à 20 recoupent le Parcours statistique (estimation, tests). Les vidéos actuarielles partent toujours d'un problème d'assurance, avec la notation des examens ; elles renvoient aux autres parcours pour les bases, sans les refaire. À accorder sur l'issue #88 avant d'écrire ces vidéos.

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
- **Première date possible** : vendredi 08/01/2027 pour la vidéo 1, si JG la valide d'ici là ; la date exacte entre au calendrier à la livraison.
- **Anciennes vidéos** : elles restent en ligne jusqu'à la sortie de leur refonte ; JG décide ensuite de les passer en privé ou non (registre `contenus/registre-publications.yaml`).

## 6. Ce que chaque vidéo a appris

(À compléter à chaque livraison.)
