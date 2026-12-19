# Passation du fil Diffusion — 19/12/2026, 10 h 30 (Bruxelles)

Pour toute IA qui reprend la diffusion (publication automatique, DEC-094 à DEC-111). Guide technique : `docs/technique/publication-automatique.md`.

## 1. Règles de JG en vigueur (dernières d'abord)
- **DEC-111 (19/12)** : toutes les pages et tous les comptes reliés publient (aucun oublié) ; **deux publications par jour et par compte**, parcours en alternance ; **un Short (TikTok, Reel) ne sort jamais avant sa vidéo longue sur YouTube** ; on part de ce qui est déjà en ligne (pas de doublon) ; Facebook : vidéos longues au rythme de YouTube + Reels au rythme de TikTok ; Instagram plus lent, parcours en alternance ; tout ce qui est anglais est en **manga** (jamais les anciens `short-a1-*.mp4`) ; HumanKind Rising garde son propre ordre (dépôt `JohnGAB7/HumanKind-Rising-Studio`, section 0 de `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md`).
- **DEC-110** : TikTok en Sandbox, pas d'examen ; le robot dépose des **brouillons** (boîte de réception, sans légende) ; légende postée sur l'issue #232 et dans le **mail du matin** (7 h 12) ; JG publie lui-même.
- **DEC-109** : Facebook quotidien, légende courte + lien YouTube + 3 mots-clés.
- DEC-104 : toujours des étapes clic par clic pour JG ; jamais de jeton ni de mot de passe dans un message.

## 2. Comptes et accès
- YouTube : `youtube_fr`, `youtube_en`, `youtube_excel`, `youtube_anglais` (audit Google clos). Chaîne HumanKind Rising : JG la crée le 20/12 ; à relier (même application, nouveau jeton).
- Meta : 5 pages Facebook + 5 Instagram (`facebook_*`, `instagram_*`), vérifiés le 18/12.
- TikTok : `tiktok_fr`, `tiktok_en`, `tiktok_excel`, `tiktok_anglais`, `tiktok_humankind`, reliés à nouveau le 19/12 avec `user.info.basic, user.info.stats, video.list, video.publish, video.upload` (flux `tiktok-relier-<compte>.yml`).
- **Inventaire** de tout ce qui est en ligne : `publication.yml` avec `verifier=true` (YouTube, TikTok ; Instagram après la PR #235). À lire avant chaque nouveau lot.

## 3. État au 19/12, 10 h 30
- Inventaire TikTok (19/12) : FR et EN = 4 Shorts de Statistique 1 (dernier le 17/12) ; Excel = leçons 1 à 4 ; anglais = A1-001 à A1-003 ; HumanKind = jusqu'à 015 (publiée le 19/12, 9 h 37).
- Lots programmés (branche `claude/project-thread-ewyrj3-lots`, fichiers lourds sur `claude/project-thread-ewyrj3-fichiers`) :
  - YouTube : file d'une vidéo longue par jour jusqu'au 30/12 (stat 3-6, act 1-7, proba 1, Excel N2, anglais A1-003 à 005).
  - Facebook : `*-fbq` (vidéos longues, jusqu'au 30/12), `2026-12-DD-shorts` (Reels FR/EN, 19-26/12), `*-shorts-anglais`, `2026-12-humankind-fbq` (20 h, 19-27/12). Tous déjà programmés chez Meta.
  - TikTok (brouillons) : `2026-12-DD-shorts` (Stat 2, Actuariat 1-3, Proba 1, 11 h 30 / 17 h 30), `2026-12-19-tiktok-excel-suite` (leçons 5-7), `2026-12-19-tiktok-anglais-suite` (A1-004, A1-005), `2026-12-20-tiktok-humankind` (020).
  - Publications retirées d'un lot déjà commencé : `publication/annulations.yaml` (PR #236).
- Le cron GitHub de `publication.yml` ne passe que toutes les 3-4 h : une tâche planifiée du fil Diffusion le relance à 7 h 36, 11 h 36 et 17 h 36 (Bruxelles). Si elle disparaît, la recréer ou dispatcher à la main après chaque créneau TikTok.
- Mail du matin (7 h 12, Gmail, tâche planifiée du fil Diffusion) : planning du jour toutes plateformes + légendes TikTok.

## 4. En attente
- **PR #235** (Reels Instagram par `video_url` + inventaire Instagram) : fusion à valider par JG ; ensuite rythme Instagram prudent, parcours en alternance, en partant de l'inventaire.
- Shorts manquants : Statistique 3 à 6 (aucun Short rendu), anglais A1-006 et suivants (à rendre dans le dépôt anglais, manga), exercices Excel (pas encore copiés pour le robot), Excel Niveau 2.
- Lots TikTok et Reels après le 26/12 à écrire (`genshorts.py`), en lisant l'inventaire d'abord.
- DEC-105 (lecture commentaires et messages, propositions de réponse) : code pas encore écrit.

## 5. Pièges
- Un lot commencé ne peut plus être redéposé : pour retirer une publication, l'ajouter à `publication/annulations.yaml`.
- `publication.yml` en dispatch : passer `essai=false`.
- TikTok : un lot n'agit qu'après son heure (`quand`) ; brouillon sans légende ; publication directe refusée tant que l'application n'est pas examinée.
- Facebook : programmation native chez Meta (au moins 20 min à l'avance).
- Générateurs de lots : `outils/publication/generateurs/` (chemins `/tmp` à adapter).

## Brouillons TikTok bien avant l'heure (JG, 19/12/2026 10 h 25)
JG : « ne pas envoyer les vidéos 30 min avant leur heure… ceux du matin le matin et ceux du soir dans l'après-midi ».
Le robot (`lot.depot_tiktok`) dépose désormais chaque brouillon TikTok à 6 h 30 (sortie prévue avant 14 h 15)
ou à 14 h 15 (sortie l'après-midi ou le soir), heure de Bruxelles, quel que soit le `quand` du lot ;
le `quand` reste l'heure à laquelle JG publie. La tâche planifiée de relance tourne à 6 h 36 et 14 h 21.

JG (19/12 10 h 40) : dépôt de l'après-midi à 14 h 15 (au lieu de 13 h 30).
