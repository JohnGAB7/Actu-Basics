/* Interactive figure: minimum and maximum of two independent uniform variables (Parcours probabilités, P17).
 * P(max ≤ t) = t², P(min > t) = (1 − t)², f_max = 2t, f_min = 2(1 − t); exercise P(min ≤ 0.3) = 0.51 (tests/test_figures.py).
 */
(function () {
  "use strict";
  ABFig.monter("min-max", function (F) {
    var en = F.en, s = F.s, lab = F.lab, dec = F.dec;
    var D = function (t) { return en ? t : t.replace(/(\d)\.(\d)/g, "$1{,}$2"); };
    var R = F.repere({px: [70, 310], py: [300, 60], grille: [0.25, 0.5, 0.75], ticksX: [[0, "0"], [1, "1"]], ticksY: [[1, "1"]]});
    var X = R.X, Y = R.Y, P = function (arr) { return F.pts(arr, X, Y); };

    var carre = F.groupe("carre");
    s("polygon", {points: P([[0, 0], [1, 0], [1, 1], [0, 1]]), class: "fj-support fade", style: "--d:.9s"}, carre);
    F.pointille("M" + X(0) + " " + Y(0) + "H" + X(1) + "V" + Y(1) + "H" + X(0) + "Z", "fj-square", ".1s", carre);
    var diag = F.groupe("diag");
    s("line", {x1: X(0), y1: Y(0), x2: X(1), y2: Y(1), class: "fj-dash"}, diag);
    lab(X(0.18), Y(0.62), en ? "y > x: min = x" : "y > x : min = x", "fj-label fj-on-line", diag);
    lab(X(0.56), Y(0.2), en ? "y < x: min = y" : "y < x : min = y", "fj-label fj-on-line", diag);

    // Event region: the square [0, t]² (max ≤ t) or [t, 1]² (min > t), with the two lines x = t and y = t.
    var region = F.groupe("region");
    var poly = s("polygon", {class: "fj-event"}, region);
    var lx = s("line", {class: "fj-line-in"}, region), ly = s("line", {class: "fj-line-in"}, region);
    var tx = lab(0, 0, "", "fj-label fj-tag", region);
    function regionA(t, mode) {
      poly.setAttribute("points", mode === "max" ? P([[0, 0], [t, 0], [t, t], [0, t]]) : P([[t, t], [1, t], [1, 1], [t, 1]]));
      lx.setAttribute("x1", X(t)); lx.setAttribute("x2", X(t)); lx.setAttribute("y1", Y(-0.04)); lx.setAttribute("y2", Y(1.04));
      ly.setAttribute("y1", Y(t)); ly.setAttribute("y2", Y(t)); ly.setAttribute("x1", X(-0.04)); ly.setAttribute("x2", X(1.04));
      tx.setAttribute("x", X(t) + 6); tx.setAttribute("y", Y(1.04) - 4); tx.textContent = "t = " + dec(t);
    }

    var G = function (t) { return 70 + t * 380; }, base = 458;
    var graphe = F.groupe("graphe");
    s("path", {d: "M" + G(0) + " " + base + "H" + (G(1) + 14) + "M" + G(0) + " " + base + "V" + (base - 104), class: "fj-axis"}, graphe);
    lab(G(1) + 16, base + 4, "t", "fj-label fj-it", graphe);
    lab(G(0) - 4, base + 16, "0", "fj-tick", graphe); lab(G(1) - 4, base + 16, "1", "fj-tick", graphe);
    var c1 = s("path", {class: "fj-curve"}, graphe), c1f = s("path", {class: "fj-curve-ghost"}, graphe);
    var c2 = s("path", {class: "fj-mean"}, graphe);
    var p1 = s("circle", {r: "4.5", class: "fj-pt fj-pt-gold"}, graphe);
    var n1 = lab(G(0.62), base - 100, "", "fj-label fj-gold", graphe), n2 = lab(G(0.04), base - 100, "", "fj-label fj-green", graphe);
    function courbe(el, fn, a, b, k) { el.setAttribute("d", F.chemin(fn, a, b, G, function (u, v) { return base - v * k; })); }

    var Fmax = function (t) { return t * t; }, Smin = function (t) { return (1 - t) * (1 - t); };
    var scenes = en ? [
      {t: "Definitions", groupes: ["carre"],
       p: "<b>Definitions.</b> For two variables X and Y, the maximum M = max(X, Y) is the larger one and the minimum N = min(X, Y) the smaller one. Their laws are read through two events: M ≤ t means <b>both</b> are ≤ t; N > t means <b>both</b> are > t.<br><br>Example for the fictional company Actu-Basics Insurance: X and Y are the reporting delays, in years, of two independent claims, each uniform on (0, 1). The minimum is the first report, the maximum the last.",
       f: ["\\{\\max(X,Y)\\le t\\}=\\{X\\le t\\}\\cap\\{Y\\le t\\}", "\\{\\min(X,Y)>t\\}=\\{X>t\\}\\cap\\{Y>t\\}"]},
      {t: "The maximum: a square in the corner", groupes: ["carre", "region", "graphe"], resultat: true,
       p: "Slide t. The event max ≤ t is the gold square [0, t] × [0, t]. Its area, since f = 1 on the square, is t². By independence it is also P(X ≤ t) × P(Y ≤ t).",
       f: ["F_M(t)=P(X\\le t)\\times P(Y\\le t)=t\\times t", "=t^2,\\quad 0\\le t\\le 1"],
       curseur: {de: 0.1, a: 0.7, duree: 3200, label: "t", maj: function (t) {
         regionA(t, "max"); courbe(c1f, Fmax, 0, 1, 95); courbe(c1, Fmax, 0, t, 95); c2.setAttribute("d", "");
         p1.setAttribute("cx", G(t)); p1.setAttribute("cy", base - Fmax(t) * 95); n1.textContent = "F_M(t) = t²"; n2.textContent = "";
         F.live("t = " + dec(t) + " : F_M(t) = " + dec(t) + "² = " + dec(Fmax(t)) + "."); }}},
      {t: "The minimum: the opposite corner", groupes: ["carre", "region", "graphe"], resultat: true,
       p: "The event min > t is the gold square [t, 1] × [t, 1], with area (1 − t)². The distribution function of the minimum is its complement.<br><b>Frequent mistake:</b> writing F_N(t) = t²: that is the maximum. For the minimum we go through P(N > t).",
       f: ["P(N>t)=P(X>t)\\times P(Y>t)=(1-t)^2", "F_N(t)=1-(1-t)^2"],
       curseur: {de: 0.1, a: 0.3, duree: 3200, label: "t", maj: function (t) {
         regionA(t, "min"); var Fn = function (u) { return 1 - Smin(u); };
         courbe(c1f, Fn, 0, 1, 95); courbe(c1, Fn, 0, t, 95); c2.setAttribute("d", "");
         p1.setAttribute("cx", G(t)); p1.setAttribute("cy", base - Fn(t) * 95); n1.textContent = "F_N(t) = 1 − (1 − t)²"; n2.textContent = "";
         F.live("t = " + dec(t) + " : P(N > t) = " + dec(1 - t) + "² = " + dec(Smin(t)) + "."); }}},
      {t: "Densities: derive", groupes: ["carre", "diag", "graphe"], resultat: true,
       p: "A density is the derivative of the distribution function. The maximum leans to the right (gold), the minimum to the left (green). The diagonal shows why: below it the minimum is y, above it x.",
       f: ["f_M(t)=\\tfrac{d}{dt}\\,t^2=2t", "f_N(t)=\\tfrac{d}{dt}\\big(1-(1-t)^2\\big)=2\\times(1-t)"],
       entrer: function () {
         courbe(c1f, function (u) { return 2 * u; }, 0, 1, 48); courbe(c1, function (u) { return 2 * u; }, 0, 1, 48);
         courbe(c2, function (u) { return 2 * (1 - u); }, 0, 1, 48); p1.setAttribute("cx", -20);
         n1.textContent = "f_M(t) = 2t"; n2.textContent = "f_N(t) = 2 × (1 − t)"; }},
      {t: "n variables and the exponential law", groupes: ["carre", "diag"],
       p: "The same reasoning holds for n independent variables with distribution function F: the maximum needs all n below t, the minimum all n above t. A classic of Exam P: the minimum of independent exponential laws is exponential, with the sum of the rates.",
       f: ["F_{\\max}(t)=F(t)^n,\\qquad P(\\min>t)=\\big(1-F(t)\\big)^n", "P(\\min>t)=e^{-\\lambda_1 t}\\times e^{-\\lambda_2 t}=e^{-(\\lambda_1+\\lambda_2)\\,t}"]},
      {t: "Your turn", groupes: ["carre"],
       p: "Compute <b>P(min(X, Y) ≤ 0.3)</b>, the probability that the first claim is reported within 0.3 year.",
       f: [D("P(\\min(X,Y)\\le 0.3)=\\;?")],
       exo: {reponse: 0.51, ok: "Correct: 1 − 0.7² = 1 − 0.49 = 0.51.", ko: "Not yet. Go through the complement: both delays must exceed 0.3, which is the square [0.3, 1]².",
             solution: D("P(\\min\\le 0.3)=1-(1-0.3)^2=1-0.49=0.51")}}
    ] : [
      {t: "Définitions", groupes: ["carre"],
       p: "<b>Définitions.</b> Pour deux variables X et Y, le maximum M = max(X, Y) est la plus grande et le minimum N = min(X, Y) la plus petite. On lit leurs lois par deux événements : M ≤ t veut dire que <b>les deux</b> sont ≤ t ; N > t, que <b>les deux</b> sont > t.<br><br>Exemple pour l'entreprise fictive Actu-Basics Assurance : X et Y sont les délais de déclaration, en années, de deux sinistres indépendants, chacun uniforme sur (0, 1). Le minimum, c'est la première déclaration ; le maximum, la dernière.",
       f: ["\\{\\max(X,Y)\\le t\\}=\\{X\\le t\\}\\cap\\{Y\\le t\\}", "\\{\\min(X,Y)>t\\}=\\{X>t\\}\\cap\\{Y>t\\}"]},
      {t: "Le maximum : un carré dans le coin", groupes: ["carre", "region", "graphe"], resultat: true,
       p: "Fais glisser t. L'événement max ≤ t, c'est le carré doré [0, t] × [0, t]. Son aire, puisque f = 1 sur le carré, vaut t². Par indépendance, c'est aussi P(X ≤ t) × P(Y ≤ t).",
       f: ["F_M(t)=P(X\\le t)\\times P(Y\\le t)=t\\times t", "=t^2,\\quad 0\\le t\\le 1"],
       curseur: {de: 0.1, a: 0.7, duree: 3200, label: "t", maj: function (t) {
         regionA(t, "max"); courbe(c1f, Fmax, 0, 1, 95); courbe(c1, Fmax, 0, t, 95); c2.setAttribute("d", "");
         p1.setAttribute("cx", G(t)); p1.setAttribute("cy", base - Fmax(t) * 95); n1.textContent = "F_M(t) = t²"; n2.textContent = "";
         F.live("t = " + dec(t) + " : F_M(t) = " + dec(t) + "² = " + dec(Fmax(t)) + "."); }}},
      {t: "Le minimum : le coin opposé", groupes: ["carre", "region", "graphe"], resultat: true,
       p: "L'événement min > t, c'est le carré doré [t, 1] × [t, 1], d'aire (1 − t)². La fonction de répartition du minimum en est le complément.<br><b>Erreur fréquente :</b> écrire F_N(t) = t² : c'est le maximum. Pour le minimum, on passe par P(N > t).",
       f: ["P(N>t)=P(X>t)\\times P(Y>t)=(1-t)^2", "F_N(t)=1-(1-t)^2"],
       curseur: {de: 0.1, a: 0.3, duree: 3200, label: "t", maj: function (t) {
         regionA(t, "min"); var Fn = function (u) { return 1 - Smin(u); };
         courbe(c1f, Fn, 0, 1, 95); courbe(c1, Fn, 0, t, 95); c2.setAttribute("d", "");
         p1.setAttribute("cx", G(t)); p1.setAttribute("cy", base - Fn(t) * 95); n1.textContent = "F_N(t) = 1 − (1 − t)²"; n2.textContent = "";
         F.live("t = " + dec(t) + " : P(N > t) = " + dec(1 - t) + "² = " + dec(Smin(t)) + "."); }}},
      {t: "Les densités : on dérive", groupes: ["carre", "diag", "graphe"], resultat: true,
       p: "Une densité est la dérivée de la fonction de répartition. Le maximum penche à droite (or), le minimum à gauche (vert). La diagonale dit pourquoi : sous elle, le minimum est y ; au-dessus, c'est x.",
       f: ["f_M(t)=\\tfrac{d}{dt}\\,t^2=2t", "f_N(t)=\\tfrac{d}{dt}\\big(1-(1-t)^2\\big)=2\\times(1-t)"],
       entrer: function () {
         courbe(c1f, function (u) { return 2 * u; }, 0, 1, 48); courbe(c1, function (u) { return 2 * u; }, 0, 1, 48);
         courbe(c2, function (u) { return 2 * (1 - u); }, 0, 1, 48); p1.setAttribute("cx", -20);
         n1.textContent = "f_M(t) = 2t"; n2.textContent = "f_N(t) = 2 × (1 − t)"; }},
      {t: "n variables et la loi exponentielle", groupes: ["carre", "diag"],
       p: "Le même raisonnement vaut pour n variables indépendantes de fonction de répartition F : le maximum demande que les n soient sous t, le minimum que les n soient au-dessus. Un classique de l'examen P : le minimum de lois exponentielles indépendantes est exponentiel, de taux la somme des taux.",
       f: ["F_{\\max}(t)=F(t)^n,\\qquad P(\\min>t)=\\big(1-F(t)\\big)^n", "P(\\min>t)=e^{-\\lambda_1 t}\\times e^{-\\lambda_2 t}=e^{-(\\lambda_1+\\lambda_2)\\,t}"]},
      {t: "À toi", groupes: ["carre"],
       p: "Calcule <b>P(min(X, Y) ≤ 0,3)</b>, la probabilité que le premier sinistre soit déclaré dans les 0,3 année.",
       f: [D("P(\\min(X,Y)\\le 0.3)=\\;?")],
       exo: {reponse: 0.51, ok: "Exact : 1 − 0,7² = 1 − 0,49 = 0,51.", ko: "Pas encore. Passe par le complément : les deux délais doivent dépasser 0,3, c'est le carré [0,3 ; 1]².",
             solution: D("P(\\min\\le 0.3)=1-(1-0.3)^2=1-0.49=0.51")}}
    ];
    return {aria: en ? "Interactive figure: minimum and maximum of two variables" : "Figure interactive : minimum et maximum de deux variables", scenes: scenes};
  });
})();
