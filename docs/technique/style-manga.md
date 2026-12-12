# Style « manga scientifique » : proposition de charte (11/12/2026)

> Proposition technique en attente de l'avis de JG. Rien n'est généralisé avant son accord.
> Demande de JG (11/12/2026) : des vidéos tournées vers l'animation manga et BD, **en gardant l'aspect
> scientifique prioritaire** (démonstrations, explications, définitions claires).

Prototype : `production/manga/prototype_proba_conditionnelle.py` (probabilité conditionnelle sur un dé,
notion enseignée en A2.01), rendu en français par le workflow « Prototype manga ».

## 1. Principe : la BD sert la compétence

Le manga est un **habillage pédagogique**, jamais un remplacement du cours. Toutes les règles du
[format étudiant](../../00_STRATEGY/FORMAT_ETUDIANT.md) restent en vigueur : définition formelle puis
intuition, formule, démonstration quand elle aide, exemples résolus pas à pas, erreurs fréquentes,
exercices gradués avec pause et correction, à retenir, fiche-résumé.

Ce que le style apporte :
- **des rôles** : un personnage pose les questions de l'étudiant et commet les erreurs fréquentes,
  l'autre définit et corrige ; l'erreur devient une scène qu'on retient ;
- **un rythme** : la page se construit case par case au fil de la voix (lecture guidée) ;
- **des signaux visuels constants** : chaque type de contenu a son bandeau, sa couleur et son effet,
  le spectateur sait toujours où il en est (définition, calcul, piège, exercice).

Règles de rigueur, non négociables :
1. **Les formules sont des formules** : rendu mathématique (mathtext, police STIX), jamais en police BD,
   jamais déformées, inclinées ou recouvertes par un effet. Une onomatopée ne touche jamais une formule.
2. **Tout ce qui compte est dit par la voix** et écrit à l'écran. Une bulle ne contient jamais une
   information absente de la voix off : elle résume ou exprime une réaction.
3. **Chaque étape de calcul a sa ligne**, révélée au moment où la voix la dit (balayage de gauche à droite).
4. **Le résultat final** est posé sur une carte jaune ; une réponse fausse reçoit le tampon « FAUX ! »
   et sa correction juste en dessous, jamais seule à l'écran.
5. Les notations sont celles du cours ; le terme anglais figure dans le bandeau de définition.

## 2. Personnages (originaux, dessinés par le code)

| Personnage | Rôle | Signes distinctifs | Expressions |
|---|---|---|---|
| **Lina**, l'étudiante | Part du niveau bac, pose la question, tente, se trompe (erreurs fréquentes), comprend | Jeune femme noire (choix de JG, 11/12/2026 : le public visé est d'abord africain), cheveux crépus en deux macarons, bandeau jaune à losanges, créoles dorées, yeux bruns, sweat bleu brodé d'un Σ doré avec une bande de triangles | neutre, surprise, joie, sueur, décidée, réflexion |
| **Cubo**, le dé-professeur | Définit, démontre, corrige, lance les exercices | Dé blanc à lunettes rondes, nœud papillon jaune, petits bras, pieds bleus | neutre, explique, malin (clin d'œil), joie ; bras au repos, levés ou pointant |

Ils sont dessinés par des formes géométriques simples (Pillow) : aucune image importée, aucune image
générée par IA, aucun emprunt à un personnage, un dessinateur ou une œuvre existants. Le Σ du sweat est
un caractère dessiné, pas le logo. Pour le parcours actuariel, un troisième personnage pourra porter
Actu-Basics Assurance en français, Actu-Basics Insurance en anglais (assureur fictif, annoncé comme tel).

Touche africaine (JG, 11/12/2026) : frises de triangles d'inspiration wax dans les bandeaux et sur le sweat, aux couleurs de la marque. Motifs géométriques originaux, sans reprise d'un tissu ou d'un symbole culturel précis.

Références de dessin : planches de personnages produites avec ChatGPT et Copilot (11/12/2026), dans la bibliothèque du projet. Elles guident le dessin par le code, qui reste la seule source des images des vidéos (personnages identiques d'une image à l'autre, textes et formules exacts).

## 3. Couleurs, encre, polices

| Rôle | Valeur | Origine |
|---|---|---|
| Page | `#F5F3EE` | blanc cassé de `charte.yaml` |
| Encre (traits, texte) | `#0B1526` | bleu nuit de la charte |
| Résultat, surlignage, onomatopées | `#F2B134` | jaune « chiffre » |
| Vêtements, ensemble B, données | `#3E7CB1` | bleu des barres |
| Erreur, tampon « FAUX ! » | `#E66000` | orange de la marque assombri pour le contraste |

- Bandeaux et onomatopées : **Bangers** (licence OFL, `production/polices/`).
- Bulles et cartouches : **Comic Neue Bold** (licence OFL).
- Formules : mathtext STIX (moteur existant, `lmec/formules.py`).
- Espace insécable avant « ! ? : » dans les bulles (la ponctuation ne passe jamais seule à la ligne).

## 4. Grammaire visuelle

| Élément | Usage | Animation |
|---|---|---|
| **Case** (bord d'encre 7 px, ombre) | une idée par case ; 2 à 4 cases par page 16:9 | glisse et apparaît dans l'ordre de lecture |
| **Bandeau** | DÉFINITION (encre), ERREUR FRÉQUENTE (orange), À TOI ! (jaune), À RETENIR (encre) ; à prévoir : DÉMONSTRATION, EXEMPLE 1/2/3, TYPE EXAMEN | balayage |
| **Trame de points** | fond calme des cases de personnages | fixe |
| **Lignes de concentration** | révélation, moment clé (lancer, univers qui rétrécit) | vibrent 12 fois par seconde |
| **Bulle** | réaction ou résumé d'un personnage | saute (léger rebond) + petit « pop » sonore |
| **Cartouche** | énoncé, définition en mots, narration | glisse |
| **Onomatopée** | au plus une par page : TOC !, ZOOM !, TADAM ! | tampon (grossit puis se pose) |
| **Tampon FAUX !** | erreur fréquente, toujours suivi de la correction | tampon + bruit sourd |
| **Carte jaune** | résultat final d'un calcul | tampon + carillon |
| **Transition** | entre deux pages | coup de pinceau oblique encre et or + souffle |
| **Caméra** | léger zoom continu (+1,8 %) sur chaque page | continu |

## 5. Du format étudiant aux pages

| Format étudiant | Page manga |
|---|---|
| Question ou situation (20 à 30 s) | Lina face au problème, lignes de concentration, cartouche de la question |
| Définition formelle | Bandeau DÉFINITION, formule sur carte jaune, lecture en mots, Cubo qui montre |
| Intuition | Animation de l'objet mathématique (ici : l'univers Ω qui rétrécit à B) |
| Démonstration | Bandeau DÉMONSTRATION, une ligne par étape, Cubo justifie chaque passage |
| Exemple résolu | Une ligne de calcul par phrase de la voix, résultat sur carte jaune, vérification par Lina |
| Erreur fréquente | Lina propose la mauvaise réponse, tampon FAUX !, explication, correction |
| Exercice | Bandeau À TOI !, énoncé, Cubo « Pause ! », compte à rebours, correction ligne à ligne |
| À retenir, clôture | Formule encadrée, phrase-méthode, question au public, logo officiel sur la dernière page |

## 6. Technique

- Code : `production/manga/` (`encre.py` dessin, `scene.py` plans, animation, audio, sous-titres,
  `prototype_proba_conditionnelle.py` storyboard). Indépendant du moteur `lmec` : seuls la voix
  (`lmec/tts.py`, Chatterbox) et les formules (`lmec/formules.py`) sont réutilisés. Rien ne change dans le
  rendu des vidéos existantes.
- Synchronisation : chaque élément apparaît à un instant exprimé **en répliques de voix** ; la page suit la
  voix quelle que soit la durée réelle de la synthèse.
- Sorties : vidéo 1920 × 1080 à 30 i/s avec voix et bruitages, sous-titres `.srt`, script, planche de
  contrôle (une image toutes les 4 s).
- Coût : 0 €. Polices libres, voix Chatterbox locale, rendu Pillow + ffmpeg. Environ 2 minutes de calcul
  pour 1 min 30 de vidéo, plus la voix (≈ 35 s par phrase sur GitHub Actions).
- Logo : dernière page seulement, variante sombre sur le fond clair (`logo.sur_fond_clair`), fichier
  officiel redimensionné proportionnellement, zone de protection libre.

Limites du prototype :
- personnages en buste, sans mouvement des lèvres ; une seule voix (narrateur) ;
- français seulement ; l'anglais demande les textes EN (même storyboard, autres répliques) ;
- format 16:9 ; un 9:16 pour les shorts empilerait les cases verticalement (la page manga s'y prête bien).

## 7. Si JG valide : étapes suivantes

1. Intégrer le style au moteur comme univers « manga » des fiches pédagogiques (types de pages décrits
   en YAML, plus de code par vidéo), par une PR soumise à JG.
2. Ajouter les pages DÉMONSTRATION et EXEMPLE, et des poses en pied pour les personnages.
3. Option : une seconde voix Chatterbox pour Lina (autre référence de timbre, toujours gratuite).
4. Produire le premier épisode complet en français et en anglais, avec sa fiche-résumé.
