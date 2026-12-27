/* Interactive figure: the sum of two independent uniform variables (Parcours probabilités, P11).
 * X, Y independent, uniform on (0, 1): F_S(s) = s²/2 (s ≤ 1), 1 − (2 − s)²/2 (1 < s ≤ 2); f_S is the triangle;
 * P(S ≤ 1.4) = 0.82 in both ways (split integral, complement); exercise P(S ≤ 1.5) = 0.875 (tests/test_figures.py).
 */
(function () {
  "use strict";
  ABFig.monter("somme-deux-variables", function (F) {
    var en = F.en, s = F.s, lab = F.lab, dec = F.dec;
    var D = function (t) { return en ? t : t.replace(/(\d)\.(\d)/g, "$1{,}$2"); }; // decimals inside TeX
    var R = F.repere({px: [70, 310], py: [300, 60], grille: [0.25, 0.5, 0.75], ticksX: [[0, "0"], [0.5, "1/2"], [1, "1"]], ticksY: [[0.5, "1/2"], [1, "1"]]});
    var X = R.X, Y = R.Y, P = function (arr) { return F.pts(arr, X, Y); };
    var FS = function (t) { return t <= 1 ? t * t / 2 : 1 - (2 - t) * (2 - t) / 2; };
    var fS = function (t) { return t <= 1 ? t : 2 - t; };

    // Support: the unit square, strict inequalities (dashed alert), filled in blue.
    var carre = F.groupe("carre");
    s("polygon", {points: P([[0, 0], [1, 0], [1, 1], [0, 1]]), class: "fj-support fade", style: "--d:.9s"}, carre);
    F.pointille("M" + X(0) + " " + Y(0) + "H" + X(1) + "V" + Y(1) + "H" + X(0) + "Z", "fj-square", ".1s", carre);

    // Event {x + y ≤ s}: gold region, boundary included (solid ink line).
    var region = F.groupe("region");
    var poly = s("polygon", {class: "fj-event"}, region);
    var droite = s("line", {class: "fj-line-in"}, region);
    var tDroite = lab(0, 0, "", "fj-label fj-tag", region);
    function regionA(t) {
      poly.setAttribute("points", P(t <= 1 ? [[0, 0], [t, 0], [0, t]] : [[0, 0], [1, 0], [1, t - 1], [t - 1, 1], [0, 1]]));
      var a = Math.max(0, t - 1.15), b = Math.min(1.15, t);
      droite.setAttribute("x1", X(a)); droite.setAttribute("y1", Y(t - a)); droite.setAttribute("x2", X(b)); droite.setAttribute("y2", Y(t - b));
      tDroite.setAttribute("x", X(Math.min(1, t)) + 8); tDroite.setAttribute("y", Y(t - Math.min(1, t)) - 8);
      tDroite.textContent = "x + y = " + dec(t);
    }

    // Graph of F_S or f_S below the square: s from 0 to 2.
    var G = function (t) { return 70 + t * 190; }, H = function (v) { return 458 - v * 95; };
    var graphe = F.groupe("graphe");
    s("path", {d: "M" + G(0) + " " + H(0) + "H" + (G(2) + 14) + "M" + G(0) + " " + H(0) + "V" + (H(1) - 10), class: "fj-axis"}, graphe);
    lab(G(2) + 16, H(0) + 4, "s", "fj-label fj-it", graphe);
    [[0, "0"], [1, "1"], [2, "2"]].forEach(function (k) { lab(G(k[0]) - 4, H(0) + 16, k[1], "fj-tick", graphe); });
    lab(G(0) - 16, H(1) + 4, "1", "fj-tick", graphe);
    s("line", {x1: G(0), y1: H(1), x2: G(2), y2: H(1), class: "fj-grid"}, graphe);
    var fant = s("path", {class: "fj-curve-ghost"}, graphe);
    var courbe = s("path", {class: "fj-curve"}, graphe);
    var fond = s("path", {class: "fj-curve-fill"}, graphe);
    var pt = s("circle", {r: "4.5", class: "fj-pt fj-pt-gold"}, graphe);
    var nomCourbe = lab(G(1.25), H(1) - 8, "", "fj-label fj-gold", graphe);
    function graphe_(fn, t, nom) {
      fant.setAttribute("d", F.chemin(fn, 0, 2, G, function (u, v) { return H(v); }));
      courbe.setAttribute("d", F.chemin(fn, 0, t, G, function (u, v) { return H(v); }));
      fond.setAttribute("d", courbe.getAttribute("d") + "L" + G(t) + " " + H(0) + "L" + G(0) + " " + H(0) + "Z");
      pt.setAttribute("cx", G(t)); pt.setAttribute("cy", H(fn(t)));
      nomCourbe.textContent = nom;
    }

    // Integration strip (ink) for a fixed s.
    var bande = F.groupe("bande");
    var rB = s("rect", {class: "fj-strip", width: "8"}, bande);
    var pB = s("circle", {r: "5", class: "fj-pt"}, bande), pH = s("circle", {r: "5", class: "fj-pt"}, bande);
    var tH = lab(0, 0, "", "fj-label fj-tag", bande);
    var coupure = F.groupe("coupure");
    s("line", {x1: X(0.4), y1: Y(-0.03), x2: X(0.4), y2: Y(1.06), class: "fj-dash"}, coupure);
    lab(X(0.4) - 12, Y(1.06) - 6, "x = 0,4".replace(",", en ? "." : ","), "fj-label fj-gold", coupure);
    function bandeA(t, x) {
      var haut = Math.min(1, t - x);
      rB.setAttribute("x", X(x) - 4); rB.setAttribute("y", Y(haut)); rB.setAttribute("height", Math.max(0, Y(0) - Y(haut)));
      pB.setAttribute("cx", X(x)); pB.setAttribute("cy", Y(0)); pH.setAttribute("cx", X(x)); pH.setAttribute("cy", Y(haut));
      tH.setAttribute("x", X(x) + 9); tH.setAttribute("y", Y(haut) - 8);
      tH.textContent = haut >= 1 ? "y = 1" : "y = " + dec(t) + " − x";
      F.live((en ? "x = " + dec(x) + ": y goes from 0 to " : "x = " + dec(x) + " : y va de 0 à ") + dec(haut) + (haut >= 1 ? (en ? " (top of the square)." : " (haut du carré).") : "."));
    }

    // Convolution: the segment of the line x + y = s inside the square.
    var conv = F.groupe("conv");
    var seg = s("line", {class: "fj-segment"}, conv);
    var pa = s("circle", {r: "5", class: "fj-pt fj-pt-gold"}, conv), pb = s("circle", {r: "5", class: "fj-pt fj-pt-gold"}, conv);
    function convA(t) {
      var a = Math.max(0, t - 1), b = Math.min(1, t);
      seg.setAttribute("x1", X(a)); seg.setAttribute("y1", Y(t - a)); seg.setAttribute("x2", X(b)); seg.setAttribute("y2", Y(t - b));
      pa.setAttribute("cx", X(a)); pa.setAttribute("cy", Y(t - a)); pb.setAttribute("cx", X(b)); pb.setAttribute("cy", Y(t - b));
    }

    var scenes = en ? [
      {t: "Definition", groupes: ["carre"],
       p: "<b>Definition.</b> The distribution function of S = X + Y is F_S(s) = P(X + Y ≤ s): the double integral of the joint density over the region below the line x + y = s.<br><br><b>In simple terms:</b> we draw the line x + y = s and weigh what lies below it.<br><br>Example for the fictional company Actu-Basics Insurance: X and Y are the handling times, in hours, of two independent tasks of a claim, each uniform between 0 and 1. The joint density is 1 on the square, 0 elsewhere.",
       f: ["F_S(s)=P(X+Y\\le s)=\\iint_{\\{x+y\\le s\\}} f(x,y)\\,dx\\,dy", "f(x,y)=f_X(x)\\times f_Y(y)=1\\times 1=1\\ \\text{on the square}"]},
      {t: "The region moves with s", groupes: ["carre", "region", "graphe"], resultat: true,
       p: "Slide s from 0 to 2. Below s = 1 the region is a triangle; beyond, the square minus a corner triangle. Its area, since f = 1, is F_S(s), drawn below.",
       f: ["s\\le 1:\\ F_S(s)=\\tfrac{s^2}{2}", "1<s\\le 2:\\ F_S(s)=1-\\tfrac{(2-s)^2}{2}"],
       curseur: {de: 0.05, a: 1.4, duree: 4200, max: 2, label: "s", maj: function (t) { regionA(t); graphe_(FS, t, "F_S(s)"); F.live("s = " + dec(t) + " : F_S(s) = " + dec(FS(t)) + "."); }}},
      {t: "s = 0.8: order dy then dx", groupes: ["carre", "region", "bande"], resultat: true,
       p: "Fix s = 0.8 and slide the vertical strip. Its bottom is on y = 0, its top on the line y = 0.8 − x. It exists while x < 0.8: these are the outer bounds.",
       f: ["F_S(0.8)=\\int_0^{0.8}\\!\\int_0^{0.8-x} dy\\,dx=\\int_0^{0.8}(0.8-x)\\,dx", "=\\Big[0.8x-\\tfrac{x^2}{2}\\Big]_0^{0.8}=0.64-0.32=0.32=\\tfrac{0.8^2}{2}"],
       entrer: function () { regionA(0.8); },
       curseur: {de: 0.03, a: 0.5, duree: 2600, max: 0.8, label: "x", maj: function (x) { bandeA(0.8, x); }}},
      {t: "s = 1.4: the integral splits", groupes: ["carre", "region", "bande", "coupure"], resultat: true,
       p: "With s = 1.4 the strip first hits the top of the square (y = 1) while x < 0.4, then the line (y = 1.4 − x). Two integrals. <b>Shortcut:</b> the white corner has area (2 − 1.4)²/2 = 0.18, so F_S(1.4) = 1 − 0.18: same result.<br><b>Frequent mistake:</b> writing s²/2 = 0.98 for every s: the triangle formula is only valid for s ≤ 1.",
       f: ["F_S(1.4)=\\int_0^{0.4}\\!\\int_0^{1}dy\\,dx+\\int_{0.4}^{1}\\!\\int_0^{1.4-x}dy\\,dx", "=0.4+\\Big[1.4x-\\tfrac{x^2}{2}\\Big]_{0.4}^{1}=0.4+0.9-0.48", "=0.82=1-\\tfrac{0.6^2}{2}"].map(D),
       entrer: function () { regionA(1.4); },
       curseur: {de: 0.03, a: 0.75, duree: 3200, label: "x", maj: function (x) { bandeA(1.4, x); }}},
      {t: "The density: a convolution", groupes: ["carre", "conv", "graphe"], resultat: true,
       p: "<b>Definition.</b> The density of S = X + Y, for X and Y independent, is the <b>convolution</b> of f_X and f_Y.<br><br><b>In simple terms:</b> for each s, we add up the density along the line x + y = s. Here f = 1, so f_S(s) is the horizontal length of the gold segment inside the square: s, then 2 − s. The triangle grows below.",
       f: ["f_S(s)=\\int_{-\\infty}^{+\\infty} f_X(x)\\times f_Y(s-x)\\,dx", "=\\begin{cases} s, & 0<s\\le 1\\\\ 2-s, & 1<s<2\\end{cases}"],
       curseur: {de: 0.05, a: 1.6, duree: 4200, max: 2, label: "s", maj: function (t) { convA(t); graphe_(fS, t, "f_S(s)"); F.live("s = " + dec(t) + " : f_S(s) = " + dec(fS(t)) + "."); }}},
      {t: "Your turn", groupes: ["carre"],
       p: "Compute <b>P(X + Y ≤ 1.5)</b>. Tip: the corner left out is a small triangle.",
       f: ["P(X+Y\\le 1.5)=\\;?"].map(D),
       exo: {reponse: 0.875, ok: "Correct: 1 − 0.5²/2 = 1 − 0.125 = 0.875.", ko: "Not yet. Above the line x + y = 1.5 there is a triangle with legs 0.5: remove its area from 1.",
             solution: D("P(X+Y\\le 1.5)=1-\\tfrac{(2-1.5)^2}{2}=1-0.125=0.875")}}
    ] : [
      {t: "Définition", groupes: ["carre"],
       p: "<b>Définition.</b> La fonction de répartition de S = X + Y est F_S(s) = P(X + Y ≤ s) : l'intégrale double de la densité jointe sur la région sous la droite x + y = s.<br><br><b>Plus simplement :</b> on trace la droite x + y = s et on pèse ce qui est en dessous.<br><br>Exemple pour l'entreprise fictive Actu-Basics Assurance : X et Y sont les durées, en heures, de deux tâches indépendantes d'un dossier de sinistre, chacune uniforme entre 0 et 1. La densité jointe vaut 1 sur le carré, 0 ailleurs.",
       f: ["F_S(s)=P(X+Y\\le s)=\\iint_{\\{x+y\\le s\\}} f(x,y)\\,dx\\,dy", "f(x,y)=f_X(x)\\times f_Y(y)=1\\times 1=1\\ \\text{sur le carré}"]},
      {t: "La région bouge avec s", groupes: ["carre", "region", "graphe"], resultat: true,
       p: "Fais glisser s de 0 à 2. Sous s = 1, la région est un triangle ; au-delà, c'est le carré moins un triangle de coin. Son aire, puisque f = 1, c'est F_S(s), tracée en dessous.",
       f: ["s\\le 1\\ :\\ F_S(s)=\\tfrac{s^2}{2}", "1<s\\le 2\\ :\\ F_S(s)=1-\\tfrac{(2-s)^2}{2}"],
       curseur: {de: 0.05, a: 1.4, duree: 4200, max: 2, label: "s", maj: function (t) { regionA(t); graphe_(FS, t, "F_S(s)"); F.live("s = " + dec(t) + " : F_S(s) = " + dec(FS(t)) + "."); }}},
      {t: "s = 0,8 : ordre dy puis dx", groupes: ["carre", "region", "bande"], resultat: true,
       p: "Fixe s = 0,8 et fais glisser la bande verticale. Son bas est sur y = 0, son haut sur la droite y = 0,8 − x. Elle existe tant que x < 0,8 : ce sont les bornes extérieures.",
       f: ["F_S(0.8)=\\int_0^{0.8}\\!\\int_0^{0.8-x} dy\\,dx=\\int_0^{0.8}(0.8-x)\\,dx", "=\\Big[0.8x-\\tfrac{x^2}{2}\\Big]_0^{0.8}=0.64-0.32=0.32=\\tfrac{0.8^2}{2}"].map(D),
       entrer: function () { regionA(0.8); },
       curseur: {de: 0.03, a: 0.5, duree: 2600, max: 0.8, label: "x", maj: function (x) { bandeA(0.8, x); }}},
      {t: "s = 1,4 : l'intégrale se coupe", groupes: ["carre", "region", "bande", "coupure"], resultat: true,
       p: "Avec s = 1,4, la bande bute d'abord sur le haut du carré (y = 1) tant que x < 0,4, puis sur la droite (y = 1,4 − x). Deux intégrales. <b>Raccourci :</b> le coin blanc a pour aire (2 − 1,4)²/2 = 0,18, donc F_S(1,4) = 1 − 0,18 : même résultat.<br><b>Erreur fréquente :</b> écrire s²/2 = 0,98 pour tout s : la formule du triangle ne vaut que pour s ≤ 1.",
       f: ["F_S(1.4)=\\int_0^{0.4}\\!\\int_0^{1}dy\\,dx+\\int_{0.4}^{1}\\!\\int_0^{1.4-x}dy\\,dx", "=0.4+\\Big[1.4x-\\tfrac{x^2}{2}\\Big]_{0.4}^{1}=0.4+0.9-0.48", "=0.82=1-\\tfrac{0.6^2}{2}"].map(D),
       entrer: function () { regionA(1.4); },
       curseur: {de: 0.03, a: 0.75, duree: 3200, label: "x", maj: function (x) { bandeA(1.4, x); }}},
      {t: "La densité : une convolution", groupes: ["carre", "conv", "graphe"], resultat: true,
       p: "<b>Définition.</b> La densité de S = X + Y, pour X et Y indépendantes, est la <b>convolution</b> de f_X et f_Y.<br><br><b>Plus simplement :</b> pour chaque s, on additionne la densité le long de la droite x + y = s. Ici f = 1, donc f_S(s) est la longueur horizontale du segment doré dans le carré : s, puis 2 − s. Le triangle grandit en dessous.",
       f: ["f_S(s)=\\int_{-\\infty}^{+\\infty} f_X(x)\\times f_Y(s-x)\\,dx", "=\\begin{cases} s, & 0<s\\le 1\\\\ 2-s, & 1<s<2\\end{cases}"],
       curseur: {de: 0.05, a: 1.6, duree: 4200, max: 2, label: "s", maj: function (t) { convA(t); graphe_(fS, t, "f_S(s)"); F.live("s = " + dec(t) + " : f_S(s) = " + dec(fS(t)) + "."); }}},
      {t: "À toi", groupes: ["carre"],
       p: "Calcule <b>P(X + Y ≤ 1,5)</b>. Indice : le coin laissé de côté est un petit triangle.",
       f: ["P(X+Y\\le 1.5)=\\;?"].map(D),
       exo: {reponse: 0.875, ok: "Exact : 1 − 0,5²/2 = 1 − 0,125 = 0,875.", ko: "Pas encore. Au-dessus de la droite x + y = 1,5, il reste un triangle de côtés 0,5 : retire son aire de 1.",
             solution: D("P(X+Y\\le 1.5)=1-\\tfrac{(2-1.5)^2}{2}=1-0.125=0.875")}}
    ];
    return {aria: en ? "Interactive figure: the sum of two uniform variables" : "Figure interactive : la somme de deux variables uniformes", scenes: scenes};
  });
})();
