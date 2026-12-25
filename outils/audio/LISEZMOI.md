# Retirer les sons de craie et de crayon (DEC-123, JG, 25/12/2026)

L'écriture à la main reste à l'écran, **sans bruit**. Le moteur manga ne pose plus ces sons. Pour les vidéos déjà
rendues, `retirer_craie.py` les enlève de la piste audio sans refaire ni la voix ni les images : la durée, les
chapitres et les sous-titres restent bons.

- **Sur GitHub** : workflow « Retirer les sons de craie », avec le numéro du rendu (« Aperçu des contenus » ou
  « Shorts »). Les artefacts nettoyés ont le même nom et les mêmes fichiers que ceux d'origine : il suffit de remplacer
  le numéro du run dans un lot ou dans le champ `run_id` du workflow « Shorts ». Ils sont gardés 30 jours.
  Pour des vidéos rangées dans une branche (lots du robot), donner `branche` et `dossier` au lieu du numéro.
- **En local** : `python outils/audio/retirer_craie.py video.mp4 sortie.mp4` ; `--compter` pour seulement compter les
  sons d'une vidéo.

`empreintes/` contient les deux enregistrements d'origine, qui servent à les reconnaître : ne pas les remettre dans
`assets/sons/manga/`.
