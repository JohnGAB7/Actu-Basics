# Générateurs de lots (fil Diffusion, 17-19/12/2026)

Scripts qui ont écrit les manifestes de `publication/lots/` (branche `claude/project-thread-ewyrj3-lots`).
Ils ont tourné dans un conteneur jetable : les chemins `/tmp/...` (dossiers de lots, Shorts dézippés)
sont à adapter avant de les relancer. Ils servent surtout de modèle et de trace.

| Script | Produit |
|---|---|
| `genlot.py` + `stat0N.yaml`, `act0N.yaml`, `proba01.yaml` | lots YouTube des vidéos longues (FR/EN, playlists, miniatures, sous-titres) |
| `genen.py`, `en.sh` | lots YouTube des leçons d'anglais (JG's Learning English) |
| `genfbq.py` | lots Facebook quotidiens `*-fbq` (DEC-109 : légende courte + lien YouTube) et Reels Excel |
| `genshorts.py` | lots `2026-12-DD-shorts` : 2 Shorts/jour/compte (TikTok brouillon + Reels Facebook), règle « Short après sa vidéo longue » |
| `genenshorts.py` | Shorts manga d'anglais (TikTok + Reels page anglais) |
| `genhkr.py` | page Facebook HumanKind Rising (vidéos du dépôt HumanKind-Rising-Studio) |
| `zipstat.sh` | zips de la bibliothèque (Parcours statistique) |

Toujours : lire l'inventaire du robot (`publication.yml`, entrée `verifier=true`) avant d'écrire un lot TikTok,
pour ne jamais redéposer un Short déjà en ligne (consigne de JG du 19/12/2026).
