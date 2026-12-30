# Relais du fil Diffusion, du 30/12 à 15 h 30 au samedi 2/01 (Bruxelles)

Consigne de JG du 30/12, 14 h 06 : dès 15 h 30, le fil Diffusion (Claude) s'arrête jusqu'à samedi, faute de crédits. L'autre agent fait les publications et les vérifie. Le fil Diffusion fait au plus une vérification légère par jour, sans production.

Aucun secret ici : les jetons restent dans les secrets GitHub du dépôt.

## 1. Ce qui part tout seul

Tout ce qui est déjà « programmee » chez la plateforme sort sans rien faire :
- les vidéos YouTube (toutes les chaînes) ;
- les vidéos et Reels Facebook déjà envoyés à Meta.

Le reste dépend d'un **passage du robot**, `publication.yml` :
- les envois Instagram, à l'heure prévue ;
- les brouillons TikTok, déposés à 6 h 30 ;
- les lots Facebook pas encore envoyés ;
- les compléments YouTube : miniatures, sous-titres, playlists ;
- les corrections planifiées de `publication/suppressions/planifiees.yaml`.

Le cron GitHub **saute souvent des passages** : le 30/12, aucun entre 11 h 01 et 13 h 20 UTC. Il faut donc le relancer à la main :
- quand : vers 6 h 35, 7 h 55, 11 h 55, 15 h 55 et 18 h 55 (Bruxelles), juste avant chaque heure de publication ;
- comment : Actions > « Publier les lots validés » > Run workflow > branche `main`, essai = false.

Lire ensuite les lignes « - … : » du résumé du run. Un statut `erreur` ou `manquee` est à signaler à JG.

## 2. Chaque matin

1. **6 h 30, brouillons TikTok.**
   - Le robot dépose tous les brouillons TikTok du jour à 6 h 30.
   - Vérifier dans `etat.json` de chaque lot du jour (version GitHub `lot-<lot>`) que les items TikTok du jour sont en `publiee`.
   - S'il en manque un, relancer `publication.yml`. **Ne jamais renvoyer soi-même un brouillon déjà déposé** : il y a eu un doublon le 30/12.
2. **Avant 7 h 45, mail à JG** (johngabary@gmail.com, sujet « Actu-Basics · Publications du <jour> ») :
   - partie 1, les TikTok à publier par JG : pour chacun l'heure de publication, le compte, l'état du brouillon et la **légende complète à coller** (chemin : appli TikTok > changer de compte > Boîte de réception > Notifications système) ;
   - partie 2, ce qui part tout seul, avec les heures.
   - Le script `/mnt/project-files/actu-basics/diffusion/jour.py <date>` donne la liste. Il appelle `lot.depot_tiktok` et `lot.publication_tiktok`, et lit le dépôt à `/home/user/le-monde-en-chiffres`.

## 3. Règles de JG en vigueur

- **Horaires** sur toutes les plateformes :
  - publications à **8 h et 16 h** ;
  - carrousel du jour à **12 h** ;
  - rattrapage des carrousels à **19 h**, temporaire.
  - L'heure de publication TikTok se calcule depuis l'heure écrite dans le lot (`publication_tiktok`). Les items TikTok d'un lot portent leur heure réelle, jamais 6 h 30.
- **Plus de « gratuit » ni de « free »** dans les légendes et les descriptions. Écrire « Fiche résumé » (en anglais « Summary sheet »), et « Leçon : » au lieu de « Leçon gratuite : ».
- Pas de cascade sur Meta. Un Short ne sort jamais avant sa vidéo longue. Jamais de republication, ni de doublon à court intervalle (DEC-130).
- Un lot validé ne se modifie pas. On annule ses items dans `publication/annulations.yaml`, puis on écrit un nouveau lot.
- Rien n'est supprimé sans l'accord de JG.
- Ne pas toucher aux Reels Facebook déjà programmés.
- Les noms TikTok changent le 15/01. Ne rien changer avant la confirmation de JG.

## 4. Points ouverts

- **Page Facebook anglaise (JG's Learning English) bloquée par Meta**, code 368, depuis le 29/12.
  - Elle est en pause : `plateformes_en_pause: ["facebook_anglais"]` dans `annulations.yaml`.
  - Six items sont en `erreur` (carrousels A1-001 à 005 et A1-012) et 26 légendes avec « free » attendent : liste `publication/suppressions/2026-12-30-sans-gratuit-facebook-anglais.yaml`.
  - Pour reprendre : retirer la pause, essayer **un seul** envoi, puis libérer le reste.
- **Descriptions YouTube.** 40 des 58 vidéos programmées sont corrigées : plus de « gratuit », et le lien direct de la fiche résumé à la place de « lien à ajouter ».
  - Les **18 restantes** passent toutes seules au prochain passage après 9 h, quand le quota revient. Liste planifiée jusqu'au 3/01 : `2026-12-30-sans-gratuit-youtube.yaml`.
  - Cinq descriptions ont encore « La suite : … (lien à ajouter) ». C'est pour plus tard.
- **Miniatures YouTube.** Les 53 restantes du fil Miniatures sont décalées au samedi 2/01 (environ 2 650 unités ; le quota est de 10 000 par jour).
- **Shorts « Abonne-toi ».**
  - Lots préparés : 04 et 05. Le 06 n'est pas préparé.
  - Règle : un seul lot par jour (2 envois par page Facebook), et seulement si Meta n'a refusé aucun envoi (code 368) depuis la veille.
  - Préparer avec `publication-preparation.yml`, ref `claude/project-thread-bo3wq9`, `manifeste=publication/lots/2027-01-06-shorts-abonne.yaml`, `valider=true`.
- **HumanKind Rising.** Aucun épisode n'est prévu le 2/01 : l'épisode FB15 a été repoussé au 7/02 par JG. La veille alerte chaque jour ; la décision revient à JG.
- **Excel.** Les playlists N5 à N8 existent maintenant. Les vidéos y entrent seules, par la reprise des compléments dans les 3 jours avant leur sortie.

## 5. Volume prévu (relevé du 30/12)

| Jour | YouTube | Facebook | Instagram | TikTok (brouillons) |
|---|---|---|---|---|
| Mer. 30/12 (soir) | reste du jour | 13 dans la journée | 11 | 9 |
| Jeu. 31/12 | 8 | 12 | 9 | 12 |
| Ven. 1/01 | selon lots | selon lots | dont rattrapage 19 h | dont carrousels 12 h et 19 h |
| Sam. 2/01 | selon lots | selon lots | | |

Les carrousels de rattrapage déjà préparés sont ceux du 31/12, des 1 et 2/01, et d'Excel du 4 au 13/01.

## 6. Reprise

Le fil Diffusion reprend le samedi 2/01 au matin : mail du matin, relances horaires, passation du soir, puis la suite des « Abonne-toi ».
