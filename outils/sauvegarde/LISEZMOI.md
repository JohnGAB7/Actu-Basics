# Sauvegarde des vidéos sur le dépôt

Les rendus GitHub Actions expirent (14 à 30 jours). À la fin de chaque rendu, et quatre fois par jour en rattrapage (GitHub
saute souvent des horaires programmés), le workflow « Sauvegarder les vidéos »
(`.github/workflows/sauvegarde-videos.yml`) copie le dernier rendu de chaque vidéo et de ses Shorts, en français et en
anglais, dans des **versions brouillon** (Releases) de ce dépôt, qui n'expirent pas.

| Version brouillon | Contenu |
|---|---|
| `sauvegarde-statistique`, `sauvegarde-probabilites`, `sauvegarde-actuariel`, `sauvegarde-mathematiques` | les parcours manga |
| `sauvegarde-excel` | les livrables du dépôt Actu-Basics-Excel |
| `sauvegarde-autres` | anciennes vidéos finales, prototypes, lots nettoyés des sons de craie |

Les versions `lot-…` (robot de publication) et `bibliotheque-2026-12-24` (copie de la bibliothèque) existaient avant et restent.

- **Où** : page [Releases](https://github.com/JohnGAB7/Actu-Basics/releases), connecté avec un compte qui a le droit d'écriture.
- **Visibilité** : un brouillon n'est visible que des personnes qui ont le droit d'écriture. Ne jamais cliquer sur
  « Publish release » : la version deviendrait publique.
- **Nom** : `<parcours>-<vidéo>-<langue>-<date>-<heure UTC>.zip`. Une nouvelle version s'ajoute, l'ancienne reste.
- **Contrôle** : ZIP vérifié avant l'envoi, puis empreinte SHA-256 comparée à celle de GitHub.
- **Limites de GitHub** : moins de 2 Gio par fichier, 1 000 fichiers par version, pas de limite de taille totale
  ([documentation](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)). Un ZIP trop gros est
  coupé en `.001`, `.002`… : `cat nom.zip.* > nom.zip`.
- **À la demande** : onglet Actions, « Sauvegarder les vidéos », « Run workflow ». Pour voir sans copier :
  `DEPOT=JohnGAB7/Actu-Basics GITHUB_TOKEN=… python -m outils.sauvegarde.sauvegarder --liste`.
- **Ne plus committer de MP4 dans des branches** : elles sont publiques et alourdissent le dépôt sans retour.
