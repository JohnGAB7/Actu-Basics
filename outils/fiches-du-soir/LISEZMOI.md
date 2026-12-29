# Fiches du soir (JG, 29/12/2026)

Une fiche de synthèse par chaîne, que JG publie à la main à 20 h (Bruxelles), une fois les vidéos du jour sorties.
Image 1080 × 1350 (Instagram, Facebook, Communauté YouTube), même image sans logo pour TikTok (DEC-071), PDF léger
sur le site (`docs/fiches-du-soir/AAAA-MM-JJ/<chaine>.pdf`) et légendes courtes qui renvoient au PDF.

- `fiches.py` : contenu et mise en page HTML de chaque fiche (KaTeX pour les formules, signe × toujours écrit).
  Les images (`img/`) viennent de `assets/brand/actu-basics/` et `assets/personnages/manga/`.
- `rendu.js` : JPEG avec Playwright ; s'arrête en erreur si un texte déborde sur le pied de page.
- `pdf.js` : PDF d'une page.
- `index_site.py` : réécrit `docs/fiches-du-soir/index.html`, le lien de bio stable :
  https://johngab7.github.io/Actu-Basics/fiches-du-soir/
