# Application Android Actu-Basics

Vraie application (Expo / React Native) avec ses propres écrans : aujourd'hui, parcours, vidéos, révision, progression. Gratuite, sans compte, FR et EN, Android d'abord (décisions de JG des 1 et 2 janvier 2027). Identifiant `com.actubasics.app`, définitif après la première mise en ligne sur Google Play.

- **Contenu** : rien n'est écrit ici. `outils/application/contenu.py` lit `labs/contenus/`, les fiches-résumés et les liens des vidéos, puis `scripts/formules.mjs` dessine les formules (lisibles sans connexion). Résultat dans `src/content/`, jamais versionné. Une notation illisible arrête la fabrication. Une séance ou une fiche ajoutée au site entre donc d'elle-même dans l'application.
- **Mises à jour sans nouvelle version** : `site.yml` publie ce contenu sous `/app/v1/`, que l'application installée consulte. Un changement de format demande un dossier `v2`.
- **Vidéos** : lecteur officiel de YouTube, jamais de lecture automatique (la vue ne compterait pas), jamais d'abonnement obligatoire ni récompensé (règles de YouTube) : un bouton invite, c'est tout.
- **Python** : l'énoncé, les indices et la solution se lisent dans l'application ; le code s'exécute sur le site.
- **Essai** : workflow « Application Android (essai) » (`application.yml`) ; il fabrique le fichier, l'ouvre sur un téléphone virtuel et ne publie rien. Artefacts : `actu-basics-phone` (à installer) et `essai-android` (captures).

```
cd application && npm ci && pip install -r ../labs/requirements.txt
npm run contenu && npm run types && npm test
npm run web        # dossier dist/, pour regarder les écrans dans un navigateur
```

Comptes, paiements, clé de signature et envoi à Google Play : JG seul.
