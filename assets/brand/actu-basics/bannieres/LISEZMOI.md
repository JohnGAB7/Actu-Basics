# Bannières des chaînes YouTube ACTU-BASICS

Refaites le 17/12/2026 à partir des maquettes de JG (DEC-092) : logo sombre officiel, couleurs relevées dans ce logo.

| Chaîne | À téléverser sur YouTube (2560 × 1440) | Format des maquettes (2172 × 724) | Logo utilisé |
|---|---|---|---|
| Actu-Basics Français | `banniere-actu-basics-fr-youtube-2560x1440.png` | `banniere-actu-basics-fr-2172x724.png` | `logo-dark.png` |
| Actu-Basics English | `banniere-actu-basics-en-youtube-2560x1440.png` | `banniere-actu-basics-en-2172x724.png` | `logo-dark-en.png` |
| Actu-Basics Excel | `banniere-actu-basics-excel-youtube-2560x1440.png` | `banniere-actu-basics-excel-2172x724.png` | `logo-dark-en.png` |

Variantes **sans le disque du logo** (le logo est déjà la photo de profil de la chaîne, juste à côté de la bannière) : mêmes noms avec `-sans-logo` (ex. `banniere-actu-basics-fr-sans-logo-youtube-2560x1440.png`). Le titre « Actu-Basics » y est écrit dans les couleurs du mot du logo (crème puis or). JG choisit l'une ou l'autre.

- **YouTube** demande au moins 2048 × 1152 px : téléverser la version 2560 × 1440. Tout le contenu (John, logo, textes, icônes) tient dans la zone sûre centrale de 1546 × 423 px, visible sur téléphone ; les vagues d'angle n'apparaissent que sur ordinateur et télévision.
- **Couleurs** (relevées dans `logo-dark.png`) : bleu nuit du disque `#000C24`, or `#FFCC2E`, crème `#FEF6E1`, bleu `#017BD9` et cyan `#29C7FD`.
- **Logo** : fichier officiel seulement réduit proportionnellement (aucun recadrage, recoloration ni effet).
- **John** : sprite officiel `assets/personnages/manga/john-prof-pouce.png` (DEC-073).
- **Excel** : le logo Microsoft Excel des maquettes est remplacé par une icône de tableur dessinée (pas de marque d'un tiers sur nos visuels).
- **Refaire** : `python outils/bannieres/faire_bannieres.py` (Pillow et matplotlib).
