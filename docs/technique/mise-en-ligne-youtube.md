# Modèle de fiche de mise en ligne YouTube (décision du 30/11, enrichie par DEC-067)

Chaque vidéo livrée s'accompagne de cette fiche, prête à copier, rangée avec la vidéo dans la bibliothèque du projet (`/mnt/project-files/…`). JG publie lui-même ; Claude ne publie rien. Exemples remplis : `lecons-manga/01-donnees-variables/MISE-EN-LIGNE-VIDEO-1.md` et `lecons-manga/03-observer-mesurer/MISE-EN-LIGNE-VIDEO-3.md`.

## Réglages communs

- Chaînes : FR sur @actubasics, EN sur @actu-basics_en, publiées le même jour (décision du 11/11).
- Visibilité publique ; « Non, cette vidéo n'est pas conçue pour les enfants » ; catégorie Éducation ; langue de la version.
- **Contenu modifié ou synthétique : Oui** (voix de synthèse), dans « Afficher plus ».
- Playlist du parcours (FR « Parcours statistique », EN « Statistics path »), ordre manuel, épisode ajouté à la fin.
- Sous-titres : `sous-titres-<langue>.srt`, importés avec minutage.

## Pour chaque langue

1. **Fichier, durée, miniature, sous-titres** (chemins dans la bibliothèque).
2. **Titre** : d'abord les mots que les élèves cherchent vraiment (FR « cours », « exercice corrigé », « bac » ; EN « explained », « SOA Exam P »…), puis « | Parcours statistique N ». Au plus 70 caractères visibles avant la coupure.
3. **Trois miniatures à tester** (« Tester et comparer » dans YouTube Studio) : miniature-type ACTU-BASICS, Lina ou Cubo, trois mots au plus, un gros chiffre ou une formule. Variantes conseillées : (a) la question d'examen de l'accroche, (b) le chiffre-choc de l'épisode, (c) le piège (« Faux ! »).
4. **Description**, dans cet ordre :
   - deux phrases qui disent ce que l'élève saura faire ;
   - **phrase d'auteur** (DEC-067) : pourquoi ce cours et pour qui, à la première personne du projet ;
   - la question posée au public ;
   - les chapitres (`0:00 Introduction`, puis un horodatage par chapitre, la synthèse, le résumé et la fin) ;
   - le lien vers la fiche-résumé en PDF gratuit (`https://<site>/fiches/<épisode>-<langue>.pdf`) ;
   - le titre de la vidéo suivante ;
   - « Voix off de synthèse ; script écrit et vérifié par ACTU-BASICS. » et la mention de l'entreprise fictive ;
   - trois à cinq mots-dièse.
5. **Écran de fin** (20 dernières secondes) : la vidéo suivante du parcours, la playlist et le bouton « S'abonner ».
6. **Fiches (cartes)** : vers la vidéo des prérequis, au moment où ils sont cités.
7. **Commentaire épinglé** : l'exercice de type examen de la vidéo, avec « Réponds en commentaire, la correction est à [horodatage] ».
8. **Shorts associés** (trois à cinq, DEC-067) : titre de chaque Short, et « vidéo associée » réglée sur la vidéo longue.

## Liens après publication

| Vidéo | Langue | Lien YouTube | Date |
|---|---|---|---|

JG colle les liens ; Claude les reporte dans `contenus/registre-publications.yaml`.

## Deux langues sur une seule chaîne ? (DEC-067, point 7, vérifié le 14/12/2026)

YouTube permet d'ajouter des pistes audio doublées à une vidéo, réservé aux chaînes qui ont accès aux fonctionnalités avancées ([aide YouTube](https://support.google.com/youtube/answer/13338784)). Mais nos vidéos ont aussi leur texte à l'écran dans chaque langue (titres, tableaux, bulles). Une seule vidéo avec deux pistes montrerait le texte français à l'auditeur anglophone. **Recommandation : garder deux chaînes** (décision du 11/11), tant que l'image dépend de la langue.
