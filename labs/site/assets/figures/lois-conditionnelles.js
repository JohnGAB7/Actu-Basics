/* Interactive figure: conditional laws and total expectation, same example as « loi-jointe » (Parcours probabilités, P16).
 * f(x, y) = 6x on 0 < x < y < 1: f(y | x) = 1/(1 − x) on (x, 1), f(x | y) = 2x/y² on (0, y), E[Y | X = x] = (1 + x)/2,
 * E[X] = 1/2, E[Y] = 3/4 both ways; exercise E[X | Y = 0.6] = 0.4 (tests/test_figures.py).
 */
(function () {
  "use strict";
  ABFig.monter("lois-conditionnelles", function (F) {
    var en = F.en, s = F.s, lab = F.lab, dec = F.dec;
    var D = function (t) { return en ? t : t.replace(/(\d)\.(\d)/g, "$1{,}$2"); };
    var R = F.repere({px: [70, 310], py: [300, 60], grille: [0.25, 0.5, 0.75], ticksX: [[0, "0"], [1, "1"]], ticksY: [[1, "1"]]});
    var X = R.X, Y = R.Y, P = function (arr) { return F.pts(arr, X, Y); };

    var support = F.groupe("support");
    s("polygon", {points: P([[0, 0], [0, 1], [1, 1]]), class: "fj-support fade", style: "--d:.8s"}, support);
    F.pointille("M" + X(0) + " " + Y(0) + "L" + X(1) + " " + Y(1) + "L" + X(0) + " " + Y(1) + "Z", "fj-edge", ".1s", support);
    lab(X(0.6), Y(0.52), "y = x", "fj-label fj-on-line", support).setAttribute("transform", "rotate(-45 " + X(0.6) + " " + Y(0.52) + ")");

    // Vertical slice at x, and its law drawn on the right (y stays vertical).
    var KX = 22, BX = X(1) + 14;
    var tranche = F.groupe("tranche");
    var rV = s("rect", {class: "fj-strip", width: "8"}, tranche);
    s("line", {x1: BX, y1: Y(0), x2: BX, y2: Y(1), class: "fj-axis-soft"}, tranche);
    var brut = s("path", {class: "fj-cond-raw"}, tranche), cond = s("path", {class: "fj-cond"}, tranche);
    var tBrut = lab(0, 0, "", "fj-label fj-tag", tranche), tCond = lab(0, 0, "", "fj-label fj-gold", tranche);
    function trancheX(x, avecBrut) {
      rV.setAttribute("x", X(x) - 4); rV.setAttribute("y", Y(1)); rV.setAttribute("height", Y(x) - Y(1));
      var v = 1 / (1 - x), b = 6 * x;
      brut.setAttribute("d", avecBrut ? "M" + BX + " " + Y(x) + "H" + (BX + b * KX) + "V" + Y(1) + "H" + BX : "");
      cond.setAttribute("d", "M" + BX + " " + Y(x) + "H" + (BX + v * KX) + "V" + Y(1) + "H" + BX);
      tBrut.setAttribute("x", BX + b * KX + 4); tBrut.setAttribute("y", Y(1) - 8); tBrut.textContent = avecBrut ? "6x = " + dec(b) : "";
      tCond.setAttribute("x", BX); tCond.setAttribute("y", Y(x) + 20); tCond.textContent = "1/(1 − x) = " + dec(v);
    }

    // Horizontal slice at y, and its law drawn below (x stays horizontal).
    var KY = 16, BY = Y(0) + 150;
    var trancheH = F.groupe("trancheH");
    var rH = s("rect", {class: "fj-strip", height: "8"}, trancheH);
    s("line", {x1: X(0), y1: BY, x2: X(1), y2: BY, class: "fj-axis-soft"}, trancheH);
    var rampe = s("path", {class: "fj-cond"}, trancheH);
    var tRampe = lab(0, 0, "", "fj-label fj-gold", trancheH);
    function trancheY(y) {
      rH.setAttribute("x", X(0)); rH.setAttribute("width", X(y) - X(0)); rH.setAttribute("y", Y(y) - 4);
      rampe.setAttribute("d", "M" + X(0) + " " + BY + "L" + X(y) + " " + (BY - 2 / y * KY) + "V" + BY);
      tRampe.setAttribute("x", X(y) + 6); tRampe.setAttribute("y", BY - 2 / y * KY + 4); tRampe.textContent = "2x/y² (x = y : " + dec(2 / y) + ")";
    }

    // Conditional expectation: green curve y = (1 + x)/2 traced with the slice, green point at the middle of the slice.
    var moyenne = F.groupe("moyenne");
    var cm = s("path", {class: "fj-mean"}, moyenne), cmf = s("path", {class: "fj-curve-ghost"}, moyenne);
    var pm = s("circle", {r: "5.5", class: "fj-pt-green"}, moyenne);
    function moyenneX(x) {
      var m = function (u) { return (1 + u) / 2; };
      cmf.setAttribute("d", F.chemin(m, 0, 1, X, function (u, v) { return Y(v); }));
      cm.setAttribute("d", F.chemin(m, 0, x, X, function (u, v) { return Y(v); }));
      pm.setAttribute("cx", X(x)); pm.setAttribute("cy", Y(m(x)));
    }

    var scenes = en ? [
      {t: "Definition", groupes: ["support"],
       p: "<b>Definition.</b> Where f_X(x) > 0, the conditional density of Y given X = x is the joint density divided by the marginal density of X.<br><br><b>In simple terms:</b> we cut the sand pile along the vertical line at x, keep only that slice, and rescale it so that its total is 1.<br><br>Same example as the support animation, for the fictional company Actu-Basics Insurance: f(x, y) = 6x on 0 < x < y < 1, and f_X(x) = 6x × (1 − x).",
       f: ["f_{Y\\mid X}(y\\mid x)=\\dfrac{f(x,y)}{f_X(x)}", "\\int f_{Y\\mid X}(y\\mid x)\\,dy=\\dfrac{f_X(x)}{f_X(x)}=1"]},
      {t: "Slice at fixed x", groupes: ["support", "tranche"], resultat: true,
       p: "Slide x. On the right, the dashed profile is f(x, y) = 6x along the slice (y from x to 1); dividing by f_X(x) turns it into the gold law, of area 1. It is flat: given X = x, Y is <b>uniform on (x, 1)</b>.",
       f: ["f_{Y\\mid X}(y\\mid x)=\\dfrac{6x}{6x\\times(1-x)}=\\dfrac{1}{1-x},\\quad x<y<1"],
       curseur: {de: 0.1, a: 0.5, duree: 3200, max: 0.75, label: "x", maj: function (x) { trancheX(x, true); F.live("x = " + dec(x) + ": the slice has length " + dec(1 - x) + ", the law 1/(1 − x) = " + dec(1 / (1 - x)) + "."); }}},
      {t: "Slice at fixed y", groupes: ["support", "trancheH"], resultat: true,
       p: "Now fix y: x goes from 0 to y and the profile 6x is a ramp. Divide by f_Y(y) = 3y²: the law of X given Y = y, drawn below, is a triangle on (0, y).",
       f: ["f_{X\\mid Y}(x\\mid y)=\\dfrac{6x}{3y^2}=\\dfrac{2x}{y^2},\\quad 0<x<y"],
       curseur: {de: 0.9, a: 0.6, duree: 2600, min: 0.35, max: 1, label: "y", maj: function (y) { trancheY(y); F.live("y = " + dec(y) + ": x goes from 0 to " + dec(y) + "."); }}},
      {t: "Conditional expectation", groupes: ["support", "tranche", "moyenne"], resultat: true,
       p: "<b>Definition.</b> E[Y | X = x] is the mean of the conditional law. Here the law is uniform on (x, 1), so its mean is the middle of the slice: the green point. As x moves, it draws the line y = (1 + x)/2.",
       f: ["E[Y\\mid X=x]=\\int_x^1 y\\times\\dfrac{1}{1-x}\\,dy=\\dfrac{1-x^2}{2\\times(1-x)}", "=\\dfrac{(1-x)\\times(1+x)}{2\\times(1-x)}=\\dfrac{1+x}{2}"],
       curseur: {de: 0.02, a: 0.7, duree: 3600, max: 0.75, label: "x", maj: function (x) { trancheX(x, false); moyenneX(x); F.live("x = " + dec(x) + ": E[Y | X = x] = (1 + " + dec(x) + ")/2 = " + dec((1 + x) / 2) + "."); }}},
      {t: "Total expectation", groupes: ["support", "moyenne"], resultat: true,
       p: "<b>Law of total expectation:</b> averaging the conditional means with the weights f_X(x) gives E[Y]. Why: write E[Y | X = x] as an integral, multiply by f_X(x), and f(y | x) × f_X(x) gives back f(x, y). Check below with the marginal of Y: same 3/4.",
       f: ["E\\big[E[Y\\mid X]\\big]=\\int E[Y\\mid X=x]\\,f_X(x)\\,dx", "=\\iint y\\,f(y\\mid x)\\times f_X(x)\\,dy\\,dx=\\iint y\\,f(x,y)\\,dy\\,dx=E[Y]",
           "E[X]=\\int_0^1 x\\times 6x\\times(1-x)\\,dx=2-\\tfrac32=\\tfrac12", "E[Y]=E\\Big[\\tfrac{1+X}{2}\\Big]=\\tfrac{1+\\frac12}{2}=\\tfrac34=\\int_0^1 y\\times 3y^2\\,dy"],
       entrer: function () { moyenneX(1); }},
      {t: "Your turn", groupes: ["support", "trancheH"],
       p: "Compute <b>E[X | Y = 0.6]</b>, using the triangle law 2x/y² of the horizontal slice.",
       f: [D("E[X\\mid Y=0.6]=\\int_0^{0.6} x\\times\\dfrac{2x}{0.36}\\,dx=\\;?")],
       entrer: function () { trancheY(0.6); },
       exo: {reponse: 0.4, ok: "Correct: (2/0.36) × 0.6³/3 = 0.4, that is 2y/3 with y = 0.6.", ko: "Not yet. Integrate 2x²/y² from 0 to y: you get 2y/3.",
             solution: D("E[X\\mid Y=0.6]=\\dfrac{2}{0.36}\\times\\dfrac{0.6^3}{3}=\\dfrac{2\\times 0.6}{3}=0.4")}}
    ] : [
      {t: "Définition", groupes: ["support"],
       p: "<b>Définition.</b> Là où f_X(x) > 0, la densité conditionnelle de Y sachant X = x est la densité jointe divisée par la densité marginale de X.<br><br><b>Plus simplement :</b> on coupe le tas de sable le long de la verticale en x, on ne garde que cette tranche, et on la remet à l'échelle pour que son total fasse 1.<br><br>Même exemple que l'animation du support, pour l'entreprise fictive Actu-Basics Assurance : f(x, y) = 6x sur 0 < x < y < 1, et f_X(x) = 6x × (1 − x).",
       f: ["f_{Y\\mid X}(y\\mid x)=\\dfrac{f(x,y)}{f_X(x)}", "\\int f_{Y\\mid X}(y\\mid x)\\,dy=\\dfrac{f_X(x)}{f_X(x)}=1"]},
      {t: "Tranche à x fixé", groupes: ["support", "tranche"], resultat: true,
       p: "Fais glisser x. À droite, le profil en pointillé est f(x, y) = 6x le long de la tranche (y de x à 1) ; en divisant par f_X(x), il devient la loi dorée, d'aire 1. Elle est plate : sachant X = x, Y est <b>uniforme sur (x, 1)</b>.",
       f: ["f_{Y\\mid X}(y\\mid x)=\\dfrac{6x}{6x\\times(1-x)}=\\dfrac{1}{1-x},\\quad x<y<1"],
       curseur: {de: 0.1, a: 0.5, duree: 3200, max: 0.75, label: "x", maj: function (x) { trancheX(x, true); F.live("x = " + dec(x) + " : la tranche mesure " + dec(1 - x) + ", la loi vaut 1/(1 − x) = " + dec(1 / (1 - x)) + "."); }}},
      {t: "Tranche à y fixé", groupes: ["support", "trancheH"], resultat: true,
       p: "Fixe maintenant y : x va de 0 à y et le profil 6x est une rampe. On divise par f_Y(y) = 3y² : la loi de X sachant Y = y, tracée en dessous, est un triangle sur (0, y).",
       f: ["f_{X\\mid Y}(x\\mid y)=\\dfrac{6x}{3y^2}=\\dfrac{2x}{y^2},\\quad 0<x<y"],
       curseur: {de: 0.9, a: 0.6, duree: 2600, min: 0.35, max: 1, label: "y", maj: function (y) { trancheY(y); F.live("y = " + dec(y) + " : x va de 0 à " + dec(y) + "."); }}},
      {t: "Espérance conditionnelle", groupes: ["support", "tranche", "moyenne"], resultat: true,
       p: "<b>Définition.</b> E[Y | X = x] est la moyenne de la loi conditionnelle. Ici la loi est uniforme sur (x, 1) : sa moyenne est le milieu de la tranche, le point vert. Quand x bouge, il trace la droite y = (1 + x)/2.",
       f: ["E[Y\\mid X=x]=\\int_x^1 y\\times\\dfrac{1}{1-x}\\,dy=\\dfrac{1-x^2}{2\\times(1-x)}", "=\\dfrac{(1-x)\\times(1+x)}{2\\times(1-x)}=\\dfrac{1+x}{2}"],
       curseur: {de: 0.02, a: 0.7, duree: 3600, max: 0.75, label: "x", maj: function (x) { trancheX(x, false); moyenneX(x); F.live("x = " + dec(x) + " : E[Y | X = x] = (1 + " + dec(x) + ")/2 = " + dec((1 + x) / 2) + "."); }}},
      {t: "Espérance totale", groupes: ["support", "moyenne"], resultat: true,
       p: "<b>Loi de l'espérance totale :</b> la moyenne des espérances conditionnelles, pondérées par f_X(x), donne E[Y]. Pourquoi : on écrit E[Y | X = x] comme une intégrale, on multiplie par f_X(x), et f(y | x) × f_X(x) redonne f(x, y). Vérification en dessous avec la marginale de Y : même 3/4.",
       f: ["E\\big[E[Y\\mid X]\\big]=\\int E[Y\\mid X=x]\\,f_X(x)\\,dx", "=\\iint y\\,f(y\\mid x)\\times f_X(x)\\,dy\\,dx=\\iint y\\,f(x,y)\\,dy\\,dx=E[Y]",
           "E[X]=\\int_0^1 x\\times 6x\\times(1-x)\\,dx=2-\\tfrac32=\\tfrac12", "E[Y]=E\\Big[\\tfrac{1+X}{2}\\Big]=\\tfrac{1+\\frac12}{2}=\\tfrac34=\\int_0^1 y\\times 3y^2\\,dy"],
       entrer: function () { moyenneX(1); }},
      {t: "À toi", groupes: ["support", "trancheH"],
       p: "Calcule <b>E[X | Y = 0,6]</b>, avec la loi en triangle 2x/y² de la tranche horizontale.",
       f: [D("E[X\\mid Y=0.6]=\\int_0^{0.6} x\\times\\dfrac{2x}{0.36}\\,dx=\\;?")],
       entrer: function () { trancheY(0.6); },
       exo: {reponse: 0.4, ok: "Exact : (2/0,36) × 0,6³/3 = 0,4, soit 2y/3 avec y = 0,6.", ko: "Pas encore. Intègre 2x²/y² de 0 à y : on trouve 2y/3.",
             solution: D("E[X\\mid Y=0.6]=\\dfrac{2}{0.36}\\times\\dfrac{0.6^3}{3}=\\dfrac{2\\times 0.6}{3}=0.4")}}
    ];
    return {aria: en ? "Interactive figure: conditional laws and total expectation" : "Figure interactive : lois conditionnelles et espérance totale", scenes: scenes};
  });
})();
