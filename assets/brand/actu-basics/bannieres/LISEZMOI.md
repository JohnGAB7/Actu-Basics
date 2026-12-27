# Bannières et couvertures des réseaux ACTU-BASICS

Refaites le 17/12/2026 à partir des maquettes de JG (DEC-092), aux couleurs du logo sombre officiel. Version retenue par JG : **sans le disque du logo**, qui est déjà la photo de profil de la chaîne, juste à côté de la bannière.
Depuis le 19/12/2026 (JG), plus de pastille « Français » / « English » : la langue se lit au slogan et au nom de la chaîne.

| Chaîne | À téléverser sur YouTube (2560 × 1440) | Format des maquettes (2172 × 724) |
|---|---|---|
| Actu-Basics Français | `banniere-actu-basics-fr-youtube-2560x1440.png` | `banniere-actu-basics-fr-2172x724.png` |
| Actu-Basics English | `banniere-actu-basics-en-youtube-2560x1440.png` | `banniere-actu-basics-en-2172x724.png` |
| Actu-Basics Excel | `banniere-actu-basics-excel-youtube-2560x1440.png` | `banniere-actu-basics-excel-2172x724.png` |

## Autres réseaux

| Réseau | Fichier | Taille | Origine |
|---|---|---|---|
| Facebook (page française) | `couverture-facebook-actu-basics-fr-1640x624.png` | 1640 × 624 | Même outil et même style que YouTube ; les trois parcours (Excel a sa page, JG 19/12). Contenu dans la partie centrale (environ 1110 px de large), visible aussi sur téléphone. |
| Facebook (page anglaise) | `couverture-facebook-actu-basics-en-1640x624.png` | 1640 × 624 | Même modèle que la page française, en anglais (19/12). |
| Facebook (page Excel) | `couverture-facebook-actu-basics-excel-1640x624.png` | 1640 × 624 | Même style, reprend la bannière YouTube Excel (accroche et quatre piliers en anglais). |
| TikTok français | `banniere-tiktok-actu-basics-fr.png` | 2172 × 724 | Fournie par JG le 17/12 ; pastille de langue retirée le 19/12 (JG). |
| TikTok anglais | `banniere-tiktok-actu-basics-en.png` | 2172 × 724 | Fournie par JG le 17/12 ; pastille de langue retirée le 19/12 (JG). |
| Instagram | aucune | — | Pas de bannière : photo de profil = logo sombre officiel (`../logo-dark.png`, `../logo-dark-en.png`). |

Photo de profil sur tous les réseaux : le logo sombre officiel de la langue (`assets/brand/actu-basics/`).

## Notes

- **YouTube** demande au moins 2048 × 1152 px : téléverser la version 2560 × 1440. Tout le contenu (John, titre, textes, icônes) tient dans la zone sûre centrale de 1546 × 423 px, visible sur téléphone ; les vagues d'angle n'apparaissent que sur ordinateur et télévision.
- **Couleurs** (relevées dans `logo-dark.png`) : bleu nuit du disque `#000C24`, or `#FFCC2E`, crème `#FEF6E1`, bleu `#017BD9` et cyan `#29C7FD`. Le titre « Actu-Basics » reprend le mot du logo : « Actu- » en crème, « Basics » en or.
- **John** : sprite officiel `assets/personnages/manga/john-prof-pouce.png` (DEC-073).
- **Excel** : le logo Microsoft Excel des maquettes est remplacé par une icône de tableur dessinée (pas de marque d'un tiers sur nos visuels).
- **Refaire** : `python outils/bannieres/faire_bannieres.py` (Pillow et matplotlib). Le script garde aussi des variantes avec le disque du logo officiel (`banniere_langue`, `banniere_excel`).
