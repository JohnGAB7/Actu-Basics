# Pilotage du projet (DEC-100)

JG est le CEO d'ACTU-BASICS. Ce dossier sert à lui rendre compte de tout le projet.

## Rapport PDF hebdomadaire

- **Quand** : chaque lundi vers 7 h 15 (heure de Bruxelles), envoyé par e-mail à JG par une tâche planifiée Claude (fil « Structurer le pilotage du projet pour le CEO »).
- **Données** : `etat-semaine.yaml`, à mettre à jour chaque semaine **d'après le dépôt** (calendrier global, `contenus/videos-a-valider.md`, registre des publications, `TRAVAUX_EN_COURS.md`, PR et issues #88, #188) et les fils du projet. Ne rien inventer : une information non vérifiée s'écrit « à vérifier ».
- **Lu automatiquement** : les décisions des 7 derniers jours (`DECISION_LOG.md`) et les pull requests ouvertes (API GitHub, si `gh` est disponible).
- **Rendu** :
  ```
  pip install reportlab matplotlib pyyaml
  python outils/pilotage/rapport_hebdo.py --sortie actu-basics-rapport-hebdo-<semaine>.pdf
  ```
- **Contenu** : météo du projet, chiffres clés, décisions attendues du CEO, portefeuille par programme, plateformes, planning des vidéos longues, réalisé et prévu, risques, décisions de la semaine, chantiers ouverts.
- **Copie** : chaque rapport est rangé dans la bibliothèque du projet, `actu-basics/pilotage/rapports/`.

Toute session qui change l'état d'un programme (vidéo livrée, publiée, plan validé) peut corriger sa ligne de `etat-semaine.yaml` dans une PR « docs: ».

## Organisation « entreprise »

Proposition soumise à JG le 17/12/2026 (organigramme en cinq directions, délégations, rituels, outils de contrôle, mise en œuvre en trois étapes). **Proposition seulement** tant que JG ne l'a pas validée (DEC-100) ; elle sera recopiée ici une fois validée.
