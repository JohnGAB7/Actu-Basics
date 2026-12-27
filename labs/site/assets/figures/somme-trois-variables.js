/* Interactive figure: a region in three variables, the tetrahedron x + y + z < 1 (Parcours probabilités, P11).
 * X, Y, Z independent uniform on (0, 1): the slice at height z is a triangle of area (1 − z)²/2,
 * P(X + Y + Z < 1) = 1/6; exercise P(X + Y + Z < 1/2) = 1/48 (tests/test_figures.py).
 */
(function () {
  "use strict";
  ABFig.monter("somme-trois-variables", function (F) {
    var en = F.en, s = F.s, lab = F.lab, dec = F.dec;
    var mode = "cube", zc = 0.4;
    var sommets = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]];
    var aretes = [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]];
    var T = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]];
    function tranche(z, cls) { return {p: [[0, 0, z], [1 - z, 0, z], [0, 1 - z, z]], cls: cls || "fj-slice"}; }
    F.vue3d({az: -0.62, el: 0.42, centre: [0.5, 0.5, 0.45], echelle: 250, cx: 255, cy: 250, dessiner: function (proj, g) {
      aretes.forEach(function (a) { F.ligne3d(sommets[a[0]], sommets[a[1]], "fj-edge-3d-dash", g); });
      var liste = [];
      if (mode !== "cube") [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]].forEach(function (f) { liste.push({p: f.map(function (k) { return T[k]; }), cls: "fj-tetra"}); });
      if (mode === "coupe") {
        liste.push({p: [[0, 0, zc], [1, 0, zc], [1, 1, zc], [0, 1, zc]], cls: "fj-plane"});
        liste.push(tranche(zc));
      }
      if (mode === "pile") [0.1, 0.3, 0.5, 0.7, 0.9].forEach(function (z) { liste.push(tranche(z)); });
      F.peindre(liste, g);
      F.lab3d([1.12, 0, 0], "x", null, g); F.lab3d([0, 1.12, 0], "y", null, g); F.lab3d([0, 0, 1.1], "z", null, g);
      F.lab3d([1, 0, 0], "1", "fj-tick", g, 4, 16); F.lab3d([0, 1, 0], "1", "fj-tick", g, 4, 16); F.lab3d([0, 0, 1], "1", "fj-tick", g, -14, 0);
      if (mode === "coupe") F.lab3d([1, 1, zc], "z = " + dec(zc), "fj-label fj-gold", g, 8, 0);
    }});

    // 2D view of the slice: the triangle x + y < 1 − z in the unit square (the two-variable problem again).
    var R = F.repere({px: [90, 410], py: [420, 100], grille: [0.25, 0.5, 0.75], ticksX: [[0, "0"], [1, "1"]], ticksY: [[1, "1"]]});
    var X = R.X, Y = R.Y;
    var plan = F.groupe("plan");
    s("polygon", {points: F.pts([[0, 0], [1, 0], [1, 1], [0, 1]], X, Y), class: "fj-support"}, plan);
    var tri = s("polygon", {class: "fj-event"}, plan);
    var bord = s("line", {class: "fj-line-in"}, plan);
    var tb = lab(0, 0, "", "fj-label fj-tag", plan);
    function plan2d(z) {
      var c = 1 - z;
      tri.setAttribute("points", F.pts([[0, 0], [c, 0], [0, c]], X, Y));
      bord.setAttribute("x1", X(0)); bord.setAttribute("y1", Y(c)); bord.setAttribute("x2", X(c)); bord.setAttribute("y2", Y(0));
      tb.setAttribute("x", X(c / 2) + 10); tb.setAttribute("y", Y(c / 2) - 6); tb.textContent = "x + y = " + dec(c);
    }
    function setMode(m) { mode = m; F.redessiner3d(); }

    var scenes = en ? [
      {t: "Definition", vue3d: true, entrer: function () { setMode("cube"); },
       p: "<b>Definition.</b> Three variables (X, Y, Z) have the joint density f when, for every region A of space, P((X, Y, Z) ∈ A) is the triple integral of f over A.<br><br><b>In simple terms:</b> now the sand fills a volume, and the probability of a region is the amount of sand inside it.<br><br>Example for the fictional company Actu-Basics Insurance: X, Y, Z are the durations, in hours, of three independent tasks of a claim, each uniform on (0, 1). The density is 1 in the unit cube (dashed: strict inequalities).",
       f: ["P\\big((X,Y,Z)\\in A\\big)=\\iiint_A f(x,y,z)\\,dx\\,dy\\,dz", "f(x,y,z)=1\\times1\\times1=1\\ \\text{in the cube}"]},
      {t: "The region: a tetrahedron", vue3d: true, entrer: function () { setMode("tetra"); },
       p: "The event X + Y + Z < 1 keeps the corner of the cube under the plane x + y + z = 1: a tetrahedron (blue), with vertices (0, 0, 0), (1, 0, 0), (0, 1, 0) and (0, 0, 1). Turn it to see its four faces.",
       f: ["P(X+Y+Z<1)=\\iiint_{\\{x,y,z>0,\\;x+y+z<1\\}} 1\\,dx\\,dy\\,dz"]},
      {t: "Cut by slices", vue3d: true, resultat: true, entrer: function () { setMode("coupe"); },
       p: "Fix the height z and cut: the slice is the gold triangle x + y < 1 − z. When z goes up, the triangle shrinks, and it vanishes at z = 1.",
       f: ["\\text{slice at }z:\\ \\{x,y>0,\\ x+y<1-z\\}", "\\text{area}=\\tfrac{(1-z)^2}{2}"],
       curseur: {de: 0.05, a: 0.4, duree: 3200, label: "z", maj: function (z) { zc = z; F.redessiner3d(); F.live("z = " + dec(z) + ": area = (1 − " + dec(z) + ")²/2 = " + dec((1 - z) * (1 - z) / 2) + "."); }}},
      {t: "The slice seen from above", resultat: true, groupes: ["plan"],
       p: "Seen from above, the slice is exactly the two-variable problem P(X + Y ≤ s) with s = 1 − z. Its area is a double integral, computed with a strip as before.",
       f: ["\\int_0^{1-z}\\!\\int_0^{1-z-x} dy\\,dx=\\int_0^{1-z}(1-z-x)\\,dx=\\tfrac{(1-z)^2}{2}"],
       curseur: {de: 0.05, a: 0.4, duree: 3200, label: "z", maj: function (z) { plan2d(z); F.live("z = " + dec(z) + ": the triangle has legs " + dec(1 - z) + "."); }}},
      {t: "Stack the slices", vue3d: true, resultat: true, entrer: function () { setMode("pile"); },
       p: "The volume is the sum of the slices: integrate their area from z = 0 to z = 1. In the order dz dy dx, the bounds read the same tetrahedron from another side: x from 0 to 1, then y from 0 to 1 − x, then z from 0 to 1 − x − y.<br><b>Frequent mistake:</b> taking each variable from 0 to 1, which gives the whole cube (1), not the tetrahedron.",
       f: ["P=\\int_0^1 \\tfrac{(1-z)^2}{2}\\,dz=\\Big[-\\tfrac{(1-z)^3}{6}\\Big]_0^1=\\tfrac16", "P=\\int_0^1\\!\\int_0^{1-x}\\!\\int_0^{1-x-y} dz\\,dy\\,dx=\\tfrac16"]},
      {t: "Your turn", vue3d: true, entrer: function () { setMode("tetra"); },
       p: "Compute <b>P(X + Y + Z < 1/2)</b>. The tetrahedron keeps its shape, but every side is halved.",
       f: ["P\\big(X+Y+Z<\\tfrac12\\big)=\\;?"],
       exo: {reponse: 1 / 48, tolerance: 0.0006, ok: "Correct: (1/2)³/6 = 1/48 ≈ 0.0208.", ko: "Not yet. Halving every side divides the volume by 2³ = 8: 1/6 ÷ 8.",
             solution: "P\\big(X+Y+Z<\\tfrac12\\big)=\\int_0^{1/2}\\tfrac{(1/2-z)^2}{2}\\,dz=\\tfrac{(1/2)^3}{6}=\\tfrac1{48}"}}
    ] : [
      {t: "Définition", vue3d: true, entrer: function () { setMode("cube"); },
       p: "<b>Définition.</b> Trois variables (X, Y, Z) ont pour densité jointe f quand, pour toute région A de l'espace, P((X, Y, Z) ∈ A) est l'intégrale triple de f sur A.<br><br><b>Plus simplement :</b> le sable remplit maintenant un volume, et la probabilité d'une région, c'est la quantité de sable à l'intérieur.<br><br>Exemple pour l'entreprise fictive Actu-Basics Assurance : X, Y, Z sont les durées, en heures, de trois tâches indépendantes d'un dossier de sinistre, chacune uniforme sur (0, 1). La densité vaut 1 dans le cube unité (en pointillé : inégalités strictes).",
       f: ["P\\big((X,Y,Z)\\in A\\big)=\\iiint_A f(x,y,z)\\,dx\\,dy\\,dz", "f(x,y,z)=1\\times1\\times1=1\\ \\text{dans le cube}"]},
      {t: "La région : un tétraèdre", vue3d: true, entrer: function () { setMode("tetra"); },
       p: "L'événement X + Y + Z < 1 garde le coin du cube sous le plan x + y + z = 1 : un tétraèdre (bleu), de sommets (0, 0, 0), (1, 0, 0), (0, 1, 0) et (0, 0, 1). Fais-le tourner pour voir ses quatre faces.",
       f: ["P(X+Y+Z<1)=\\iiint_{\\{x,y,z>0,\\;x+y+z<1\\}} 1\\,dx\\,dy\\,dz"]},
      {t: "Couper en tranches", vue3d: true, resultat: true, entrer: function () { setMode("coupe"); },
       p: "Fixe la hauteur z et coupe : la tranche est le triangle doré x + y < 1 − z. Quand z monte, le triangle rétrécit, et il disparaît en z = 1.",
       f: ["\\text{tranche à }z\\ :\\ \\{x,y>0,\\ x+y<1-z\\}", "\\text{aire}=\\tfrac{(1-z)^2}{2}"],
       curseur: {de: 0.05, a: 0.4, duree: 3200, label: "z", maj: function (z) { zc = z; F.redessiner3d(); F.live("z = " + dec(z) + " : aire = (1 − " + dec(z) + ")²/2 = " + dec((1 - z) * (1 - z) / 2) + "."); }}},
      {t: "La tranche vue de dessus", resultat: true, groupes: ["plan"],
       p: "Vue de dessus, la tranche, c'est exactement le problème à deux variables P(X + Y ≤ s) avec s = 1 − z. Son aire est une intégrale double, calculée avec une bande comme avant.",
       f: ["\\int_0^{1-z}\\!\\int_0^{1-z-x} dy\\,dx=\\int_0^{1-z}(1-z-x)\\,dx=\\tfrac{(1-z)^2}{2}"],
       curseur: {de: 0.05, a: 0.4, duree: 3200, label: "z", maj: function (z) { plan2d(z); F.live("z = " + dec(z) + " : le triangle a des côtés de " + dec(1 - z) + "."); }}},
      {t: "Empiler les tranches", vue3d: true, resultat: true, entrer: function () { setMode("pile"); },
       p: "Le volume, c'est la somme des tranches : on intègre leur aire de z = 0 à z = 1. Dans l'ordre dz dy dx, les bornes lisent le même tétraèdre par un autre côté : x de 0 à 1, puis y de 0 à 1 − x, puis z de 0 à 1 − x − y.<br><b>Erreur fréquente :</b> prendre chaque variable de 0 à 1, ce qui donne tout le cube (1), et non le tétraèdre.",
       f: ["P=\\int_0^1 \\tfrac{(1-z)^2}{2}\\,dz=\\Big[-\\tfrac{(1-z)^3}{6}\\Big]_0^1=\\tfrac16", "P=\\int_0^1\\!\\int_0^{1-x}\\!\\int_0^{1-x-y} dz\\,dy\\,dx=\\tfrac16"]},
      {t: "À toi", vue3d: true, entrer: function () { setMode("tetra"); },
       p: "Calcule <b>P(X + Y + Z < 1/2)</b>. Le tétraèdre garde sa forme, mais chaque côté est divisé par deux.",
       f: ["P\\big(X+Y+Z<\\tfrac12\\big)=\\;?"],
       exo: {reponse: 1 / 48, tolerance: 0.0006, ok: "Exact : (1/2)³/6 = 1/48 ≈ 0,0208.", ko: "Pas encore. Diviser chaque côté par deux divise le volume par 2³ = 8 : 1/6 ÷ 8.",
             solution: "P\\big(X+Y+Z<\\tfrac12\\big)=\\int_0^{1/2}\\tfrac{(1/2-z)^2}{2}\\,dz=\\tfrac{(1/2)^3}{6}=\\tfrac1{48}"}}
    ];
    return {aria: en ? "Interactive figure: a region in three variables, the tetrahedron" : "Figure interactive : une région à trois variables, le tétraèdre", scenes: scenes};
  });
})();
