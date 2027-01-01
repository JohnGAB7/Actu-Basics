# Carrousels de lecture : Actu-Basics FR, Actu-Basics EN et Excel

Demande de JG (29/12/2026) : étendre aux autres chaînes le format du carrousel d'anglais qu'il a validé le
29/12 (A1-012 « No -s on advice », fil Diffusion). HumanKind Rising n'est pas concerné.

Ce qui compte pour JG : le rythme de quelqu'un qui lit pour apprendre, la voix, une pause avant le corrigé,
une page d'abonnement à la fin, et un envoi automatique par le robot, sans tâche manuelle.

## Déroulé d'un carrousel (11 images)

1 accroche (l'erreur classique) · 2 et 3 définitions formelles · 4 l'image intuitive · 5 à 7 exemples résolus
(et démonstration si elle sert) · 8 les trois erreurs fréquentes · 9 « À toi » (exercice) · 10 corrigé, carte
« À retenir » et lien vers la leçon · 11 invitation à s'abonner.

Règles de la charte appliquées : définition avant l'intuition, signe × écrit, aucune notion non enseignée dans
la leçon source, entreprise fictive annoncée (Actu-Basics Assurance), voix sans sigle, morceaux de voix d'au
moins quatre mots commençant par une majuscule (DEC-044, vérifié par `video.py`), logo officiel sur fond sombre,
aucun logo sur la version TikTok (DEC-071).

## Fichiers

- `contenus/<id>.py` : `CHAINE`, `TAG`, `S` (images : thème `dark` ou `light`, HTML, formules KaTeX entre
  `\( \)`), `V` (phrases lues par image) et `EXO` (numéro de l'image « À toi »). Un même fichier peut servir au
  français et à l'anglais (`LANG`, fonction `T(fr, en)`).
- `build.py` : images `instagram/` (1080 × 1350, avec logo), `tiktok/` (1080 × 1920, sans logo) et `video/`
  (1080 × 1920, avec logo), le contenu restant dans la zone centrale 4:5. `rendu.js` (Playwright) s'arrête en
  erreur si un texte déborde.
- `video.py` : vidéo verticale avec voix. Chaque image dure le temps de sa voix + 1,5 s (JG, 01/01/2027) ; l'image « À toi » garde
  15 s de silence avant le corrigé. Sorties : `video.mp4` (Instagram, Facebook), `video-tiktok.mp4` (sans logo),
  `sous-titres.srt`, `durees.json`. Son à -14 LUFS.
- Workflow « Carrousels » (`.github/workflows/carrousels.yml`) : lancement manuel, entrée
  `ab-stat01:fr ab-stat01:en excel-n2-absolues:fr` par exemple. Voix de `production/tts.yaml` : Qwen3 en
  français, Chatterbox en anglais, gratuites (dépôt public : minutes GitHub gratuites). Ne publie rien.

## En local

```
npm i katex@0.16 playwright@1   # dans un dossier de travail ; KATEX_DIST et NODE_PATH vers ce dossier
python3 outils/carrousels/build.py outils/carrousels/contenus/ab-stat01.py /tmp/ab-fr fr
python3 outils/carrousels/video.py outils/carrousels/contenus/ab-stat01.py fr /tmp/ab-fr /tmp/ab-fr --voix test
```

`--voix test` remplace la voix par un bip, pour vérifier le montage sans modèle de voix.

## Publication

Comme le carrousel d'anglais : la vidéo poussée dans `lot/carrousels/` d'une branche de travail, puis un lot
`publication/lots/` (brouillon TikTok, Instagram avec `video_url`, Facebook en vidéo classique car un Reel est
limité à 90 s), vérifié par le fil Diffusion contre l'inventaire du robot. Rien n'est publié sans l'accord de JG.
