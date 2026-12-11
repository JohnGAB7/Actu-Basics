# ACTU-BASICS — Kit éditorial manga éducatif (Afrique francophone)

**Statut :** complément éditorial proposé, à relire avant intégration au référentiel principal.  
**Date :** 11 décembre 2026  
**Branche d'origine :** `claude/project-thread-2bebif` (PR #80 — style manga scientifique).

Ce kit rassemble les travaux éditoriaux préparés autour de Lina et Cubo : exemples contextualisés, décors géométriques, motifs graphiques, garde-fous culturels et storyboard long sur les probabilités totales et Bayes.

## Fichiers
- [10 situations africaines avec calculs détaillés](10-situations-probabilites-afrique.md)
- [Décors, motifs géométriques et garde-fous culturels](direction-artistique-et-representation.md)
- [Storyboard complet — Probabilités totales et formule de Bayes](storyboard-probabilites-totales-bayes.md)

## Références visuelles issues de cette session
Trois planches de référence ont été générées dans la session :
- Première feuille Lina/Cubo : exploration initiale, où Lina était encore dessinée avec une apparence non alignée sur la direction artistique africaine retenue ensuite.
- Feuille Lina/Cubo révisée : jeune femme noire à la peau brun foncé, cheveux crépus en deux afro puffs, bandeau jaune à losanges bleus, créoles dorées et sweat bleu à Σ avec frise triangulaire. C'est la référence visuelle à privilégier.
- Moodboard décors/motifs : exploration d'ambiance uniquement. Le texte présent dans l'image générée peut être imparfait ; il ne fait pas autorité sur les calculs, les libellés ou la direction artistique.

**Limite de cette livraison :** ces trois images restent jointes à la conversation et ne sont pas incluses comme fichiers binaires dans cette PR. Les sources maîtresses des personnages en production restent les primitives de dessin déterministes du moteur `production/manga/` dans la PR #80 ; il faut conserver les formes et paramètres du code comme référence reproductible.

## Hiérarchie des sources
1. Les fichiers de code et règles du moteur déjà présents dans le dépôt restent la source de vérité technique.
2. La charte manga portée par la PR #80 est la base de travail visuelle et technique.
3. Ce kit apporte des propositions éditoriales et des descriptions de références ; il ne valide pas automatiquement les personnages, les vidéos, les fiches de production ou la publication.
4. Les valeurs des exemples sont **synthétiques et fictives**. Elles ne sont ni des statistiques nationales, ni des estimations réelles.
5. Les images générées sont des supports de référence dessin seulement. Pour la production vidéo cohérente, les personnages finaux doivent rester dessinés par le code à partir de primitives déterministes.

## Relation avec les travaux Claude
- PR #80 : proposition de style manga scientifique et moteur de dessin.
- PR #79 : A2.01 au format étudiant, dont le chapitre 2 traite déjà des probabilités totales et de Bayes avec une animation d'arbre.

Ce kit ne remplace ni ne duplique ces développements. Il les complète par une banque d'exemples multi-contextes, une direction artistique contextualisée et un storyboard indépendant à arbitrer. Aucune fusion, adaptation de code ou publication n'est impliquée par ce dépôt.
