/* Interactive figure: the domain of a function of two variables (Parcours mathématiques, V10).
 * f(x, y) = √(1 − y) + ln(y − x²): D = {x² < y ≤ 1}, built one inequality at a time (DEC-133, DEC-134 colour roles).
 * Read by vertical strips (−1 < x < 1, x² < y ≤ 1) and by horizontal strips (0 < y ≤ 1, −√y < x < √y);
 * area 4/3 in both orders; exercise: area of {x² ≤ y, y² ≤ x} = 1/3 (tests/test_figures.py).
 */
(function () {
  "use strict";
  ABFig.monter("domaine-deux-variables", function (F) {
    var en = F.en, s = F.s, lab = F.lab, dec = F.dec;
    var D = function (t) { return en ? t : t.replace(/(\d)\.(\d)/g, "$1{,}$2"); }; // decimals inside TeX
    var x0 = -1.45, x1 = 1.45, y0 = -0.35, y1 = 1.45;
    var R = F.repere({px: [48, 452], py: [410, 70], x: [x0, x1], y: [y0, y1], grille: [-1, -0.5, 0.5, 1], grilleY: [0.5, 1],
                      ticksX: [[-1, "−1"], [1, "1"]], ticksY: [[1, "1"]]});
    var X = R.X, Y = R.Y, P = function (arr) { return F.pts(arr, X, Y); };
    var parab = function (a, b) { var p = []; for (var i = 0; i <= 60; i++) { var x = a + (b - a) * i / 60; p.push([x, x * x]); } return p; };
    var xm = Math.sqrt(y1); // where the parabola leaves the frame

    // Condition 1: 1 − y ≥ 0, half-plane below y = 1, boundary included (solid ink).
    var c1 = F.groupe("c1");
    s("polygon", {points: P([[x0, y0], [x1, y0], [x1, 1], [x0, 1]]), class: "fj-support fade", style: "--d:.5s"}, c1);
    F.trait("M" + X(x0) + " " + Y(1) + "H" + X(x1), "fj-line-in", ".1s", c1);
    lab(X(1.04), Y(1) + 20, en ? "y = 1 (included)" : "y = 1 (incluse)", "fj-label fj-tag", c1);

    // Condition 2: y − x² > 0, above the parabola, boundary excluded (dashed alert).
    var c2 = F.groupe("c2");
    s("polygon", {points: P(parab(-xm, xm).concat([[x1, y1], [x0, y1]])), class: "fj-support fade", style: "--d:.5s"}, c2);
    var dPar = "M" + parab(-xm, xm).map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L");
    F.pointille(dPar, "fj-square", ".1s", c2);
    lab(X(0.62), Y(0.2), en ? "y = x² (excluded)" : "y = x² (exclue)", "fj-label fj-tag alt", c2);

    // The domain: both at once, in gold; the corners (±1, 1) are excluded (y − x² = 0 there).
    var dom = F.groupe("dom");
    s("polygon", {points: P(parab(-1, 1)), class: "fj-event fade", style: "--d:.6s"}, dom);
    F.pointille("M" + parab(-1, 1).map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L"), "fj-square", ".1s", dom);
    F.trait("M" + X(-1) + " " + Y(1) + "H" + X(1), "fj-line-in", ".3s", dom);
    [-1, 1].forEach(function (x) { s("circle", {cx: X(x), cy: Y(1), r: "5", class: "fj-pt", style: "stroke:#E66000"}, dom); });
    lab(X(-0.2), Y(0.62), "D", "fj-label fj-it fj-big", dom);

    // Test point at height y = 0.5: blue inside, orange outside.
    var sonde = F.groupe("sonde");
    s("line", {x1: X(x0), y1: Y(0.5), x2: X(x1), y2: Y(0.5), class: "fj-dash"}, sonde);
    var pS = s("circle", {r: "6", class: "fj-probe"}, sonde);
    var tS = lab(0, 0, "", "fj-label fj-tag", sonde);
    function sondeA(x) {
      var dedans = x * x < 0.5;
      pS.setAttribute("cx", X(x)); pS.setAttribute("cy", Y(0.5)); pS.setAttribute("class", "fj-probe" + (dedans ? " in" : " out"));
      tS.setAttribute("x", Math.min(X(x) + 10, 380)); tS.setAttribute("y", Y(0.5) - 12);
      tS.textContent = "(" + dec(x) + (en ? ", " : " ; ") + dec(0.5) + ")";
      F.live((en ? "1 − y = 0.50 ≥ 0 and y − x² = " : "1 − y = 0,50 ≥ 0 et y − x² = ") + dec(0.5 - x * x) +
             (dedans ? (en ? " > 0: the point is in D." : " > 0 : le point est dans D.") : (en ? " ≤ 0: the logarithm is not defined, the point is outside D." : " ≤ 0 : le logarithme n'existe pas, le point est hors de D.")));
    }

    // Vertical strip (order dy then dx) and horizontal strip (order dx then dy).
    var bv = F.groupe("bv");
    var rV = s("rect", {class: "fj-strip", width: "8"}, bv);
    var vB = s("circle", {r: "5", class: "fj-pt"}, bv), vH = s("circle", {r: "5", class: "fj-pt"}, bv);
    var tVb = lab(0, 0, "", "fj-label fj-tag", bv), tVh = lab(0, 0, "", "fj-label fj-tag", bv);
    function bandeV(x) {
      rV.setAttribute("x", X(x) - 4); rV.setAttribute("y", Y(1)); rV.setAttribute("height", Math.max(0, Y(x * x) - Y(1)));
      vB.setAttribute("cx", X(x)); vB.setAttribute("cy", Y(x * x)); vH.setAttribute("cx", X(x)); vH.setAttribute("cy", Y(1));
      tVb.setAttribute("x", X(x) + 9); tVb.setAttribute("y", Y(x * x) + 18); tVb.textContent = "y = x²";
      tVh.setAttribute("x", X(x) + 9); tVh.setAttribute("y", Y(1) - 10); tVh.textContent = "y = 1";
      F.live((en ? "x = " + dec(x) + ": y goes from x² = " : "x = " + dec(x) + " : y va de x² = ") + dec(x * x) + (en ? " (excluded) to 1 (included)." : " (exclu) à 1 (inclus)."));
    }
    var bh = F.groupe("bh");
    var rH = s("rect", {class: "fj-strip", height: "8"}, bh);
    var hG = s("circle", {r: "5", class: "fj-pt"}, bh), hD = s("circle", {r: "5", class: "fj-pt"}, bh);
    var tHg = lab(0, 0, "", "fj-label fj-tag", bh), tHd = lab(0, 0, "", "fj-label fj-tag", bh);
    function bandeH(y) {
      var r = Math.sqrt(y);
      rH.setAttribute("x", X(-r)); rH.setAttribute("y", Y(y) - 4); rH.setAttribute("width", Math.max(0, X(r) - X(-r)));
      hG.setAttribute("cx", X(-r)); hG.setAttribute("cy", Y(y)); hD.setAttribute("cx", X(r)); hD.setAttribute("cy", Y(y));
      tHg.setAttribute("x", X(-r) - 62); tHg.setAttribute("y", Y(y) - 10); tHg.textContent = "x = −√y";
      tHd.setAttribute("x", X(r) + 8); tHd.setAttribute("y", Y(y) - 10); tHd.textContent = "x = √y";
      F.live((en ? "y = " + dec(y) + ": x goes from −√y = " : "y = " + dec(y) + " : x va de −√y = ") + dec(-r) + (en ? " to √y = " : " à √y = ") + dec(r) + ".");
    }

    // Frequent mistake: the origin sits on the excluded boundary.
    var piege = F.groupe("piege");
    s("circle", {cx: X(0), cy: Y(0), r: "6", class: "fj-probe out"}, piege);
    lab(X(0) + 10, Y(0) + 22, en ? "(0, 0): ln(0) does not exist" : "(0 ; 0) : ln(0) n'existe pas", "fj-label fj-tag alt", piege);

    // Exercise: {x² ≤ y, y² ≤ x}, between the two parabolas, boundaries included (solid ink).
    var ex = F.groupe("ex");
    var haut = [], bas = [];
    for (var i = 0; i <= 60; i++) { var u = i / 60; bas.push([u, u * u]); haut.unshift([u, Math.sqrt(u)]); }
    s("polygon", {points: P(bas.concat(haut)), class: "fj-event fade", style: "--d:.5s"}, ex);
    F.trait("M" + bas.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L"), "fj-line-in", ".1s", ex).style.fill = "none";
    F.trait("M" + haut.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L"), "fj-line-in", ".2s", ex).style.fill = "none";
    lab(X(0.55), Y(0.22), "y = x²", "fj-label fj-tag", ex);
    lab(X(0.05), Y(0.62), "y = √x", "fj-label fj-tag", ex);

    var scenes = en ? [
      {t: "Definition", groupes: [],
       p: "<b>Definition.</b> The <b>domain</b> D of a function f(x, y) is the set of points (x, y) of the plane for which the formula has a meaning.<br><br><b>In simple terms:</b> before computing, we colour the part of the plane where we are allowed to compute.<br><br>Example: a model of the fictional company Actu-Basics Insurance computes an index f(x, y) from two variables. Each piece of the formula sets one condition: a square root needs a quantity ≥ 0, a logarithm a quantity > 0.",
       f: ["f(x,y)=\\sqrt{1-y}+\\ln\\!\\big(y-x^2\\big)", "D=\\{(x,y)\\ :\\ 1-y\\ge 0\\ \\text{and}\\ y-x^2>0\\}"]},
      {t: "First inequality: the root", groupes: ["c1"],
       p: "√(1 − y) exists when 1 − y ≥ 0, that is y ≤ 1: everything below the line y = 1. The inequality is <b>wide</b> (≥), so the line belongs to the region: it is drawn <b>solid</b>.",
       f: ["1-y\\ge 0\\iff y\\le 1"]},
      {t: "Second inequality: the logarithm", groupes: ["c2"],
       p: "ln(y − x²) exists when y − x² > 0, that is y > x²: everything strictly above the parabola. The inequality is <b>strict</b> (>), so the parabola is excluded: it is drawn <b>dashed</b>.",
       f: ["y-x^2>0\\iff y>x^2"]},
      {t: "The domain: both at once", groupes: ["c1", "c2", "dom"], resultat: true,
       p: "Both conditions must hold together: D is the <b>intersection</b> of the two regions, the gold zone between the parabola and the line. The corners (−1, 1) and (1, 1) are left out: there y − x² = 1 − 1 = 0.",
       f: ["D=\\{(x,y)\\ :\\ x^2<y\\le 1\\}"]},
      {t: "Test a point", groupes: ["dom", "sonde"],
       p: "Slide the point along the height y = 0.5. Inside D it is blue, outside it turns orange. Checking a point means checking <b>each</b> condition.",
       f: ["(0\\,;\\,0.5):\\ 1-0.5=0.5\\ge 0,\\ \\ 0.5-0^2=0.5>0\\ \\Rightarrow\\ \\in D", "(1\\,;\\,0.5):\\ 0.5-1^2=-0.5\\le 0\\ \\Rightarrow\\ \\notin D"].map(function (t) { return t.replace(/\\,;\\,/g, ",\\,"); }),
       curseur: {de: -1.15, a: 1.15, duree: 4200, min: -1.3, max: 1.3, label: "x", maj: function (x) { sondeA(x); }}},
      {t: "Read by vertical strips", groupes: ["dom", "bv"], resultat: true,
       p: "Slide the vertical strip. At abscissa x it starts on the parabola (y = x², excluded) and stops on the line (y = 1). It exists only while x² < 1, that is −1 < x < 1: these are the outer bounds.",
       f: ["D=\\{-1<x<1,\\ \\ x^2<y\\le 1\\}"],
       curseur: {de: -0.9, a: 0.6, duree: 3600, min: -0.98, max: 0.98, label: "x", maj: function (x) { bandeV(x); }}},
      {t: "Read by horizontal strips", groupes: ["dom", "bh"], resultat: true,
       p: "Now slide a horizontal strip. At height y, y > x² means x² < y, that is −√y < x < √y. The strip exists for 0 < y ≤ 1. Same domain, other description: this is what lets us integrate in the other order.",
       f: ["x^2<y\\iff -\\sqrt{y}<x<\\sqrt{y}\\quad (y>0)", "D=\\{0<y\\le 1,\\ \\ -\\sqrt{y}<x<\\sqrt{y}\\}"],
       curseur: {de: 0.05, a: 0.8, duree: 3400, min: 0.02, max: 1, label: "y", maj: function (y) { bandeH(y); }}},
      {t: "Area of D in both orders", groupes: ["dom"], resultat: true,
       p: "The area of D is the double integral of 1. With vertical strips, each strip has length 1 − x². With horizontal strips, each has length 2√y. Both orders give the same number: a built-in check.",
       f: ["\\int_{-1}^{1}\\!\\int_{x^2}^{1}dy\\,dx=\\int_{-1}^{1}(1-x^2)\\,dx=\\Big[x-\\tfrac{x^3}{3}\\Big]_{-1}^{1}=\\tfrac{2}{3}+\\tfrac{2}{3}", "\\int_{0}^{1}\\!\\int_{-\\sqrt{y}}^{\\sqrt{y}}dx\\,dy=\\int_0^1 2\\sqrt{y}\\,dy=\\Big[\\tfrac{4}{3}\\,y^{3/2}\\Big]_0^1", "\\text{Area}(D)=\\tfrac{4}{3}"]},
      {t: "Frequent mistakes", groupes: ["dom", "piege"],
       p: "<b>1.</b> Drawing y = x² solid: the origin (0, 0) would belong to D, yet ln(0 − 0) = ln(0) does not exist. Strict inequality, dashed line.<br><b>2.</b> Taking the <b>union</b> of the regions: a point must satisfy <b>all</b> the conditions.<br><b>3.</b> Putting x in the outer bounds of the second order: the outer bounds are always numbers (0 and 1), the inner ones depend on the outer variable.",
       f: ["(0,0):\\ y-x^2=0\\not>0\\ \\Rightarrow\\ (0,0)\\notin D"]},
      {t: "Your turn", groupes: ["ex"],
       p: "Let h(x, y) = √(y − x²) + √(x − y²). Its domain is {x² ≤ y and y² ≤ x}: the region between two parabolas, inside the unit square. Compute its <b>area</b>. Tip: vertical strips from y = x² to y = √x.",
       f: ["\\text{Area}=\\int_0^1\\big(\\sqrt{x}-x^2\\big)\\,dx=\\;?"],
       exo: {reponse: 1 / 3, tolerance: 0.005, ok: "Correct: 2/3 − 1/3 = 1/3.", ko: "Not yet. A primitive of √x is (2/3) × x^(3/2) and a primitive of x² is x³/3: evaluate between 0 and 1.",
             solution: "\\int_0^1\\big(\\sqrt{x}-x^2\\big)\\,dx=\\Big[\\tfrac{2}{3}\\,x^{3/2}-\\tfrac{x^3}{3}\\Big]_0^1=\\tfrac{2}{3}-\\tfrac{1}{3}=\\tfrac{1}{3}"}}
    ] : [
      {t: "Définition", groupes: [],
       p: "<b>Définition.</b> Le <b>domaine</b> D d'une fonction f(x, y) est l'ensemble des points (x, y) du plan pour lesquels la formule a un sens.<br><br><b>Plus simplement :</b> avant de calculer, on colorie la partie du plan où l'on a le droit de calculer.<br><br>Exemple : un modèle de l'entreprise fictive Actu-Basics Assurance calcule un indice f(x, y) à partir de deux variables. Chaque morceau de la formule pose une condition : une racine carrée demande une quantité ≥ 0, un logarithme une quantité > 0.",
       f: ["f(x,y)=\\sqrt{1-y}+\\ln\\!\\big(y-x^2\\big)", "D=\\{(x,y)\\ :\\ 1-y\\ge 0\\ \\text{et}\\ y-x^2>0\\}"]},
      {t: "Première inégalité : la racine", groupes: ["c1"],
       p: "√(1 − y) existe quand 1 − y ≥ 0, c'est-à-dire y ≤ 1 : tout ce qui est sous la droite y = 1. L'inégalité est <b>large</b> (≥), donc la droite fait partie de la région : elle est tracée en <b>trait plein</b>.",
       f: ["1-y\\ge 0\\iff y\\le 1"]},
      {t: "Deuxième inégalité : le logarithme", groupes: ["c2"],
       p: "ln(y − x²) existe quand y − x² > 0, c'est-à-dire y > x² : tout ce qui est strictement au-dessus de la parabole. L'inégalité est <b>stricte</b> (>), donc la parabole est exclue : elle est tracée en <b>pointillés</b>.",
       f: ["y-x^2>0\\iff y>x^2"]},
      {t: "Le domaine : les deux à la fois", groupes: ["c1", "c2", "dom"], resultat: true,
       p: "Les deux conditions doivent être vraies ensemble : D est l'<b>intersection</b> des deux régions, la zone dorée entre la parabole et la droite. Les coins (−1 ; 1) et (1 ; 1) sont exclus : là, y − x² = 1 − 1 = 0.",
       f: ["D=\\{(x,y)\\ :\\ x^2<y\\le 1\\}"]},
      {t: "Tester un point", groupes: ["dom", "sonde"],
       p: "Fais glisser le point sur la hauteur y = 0,5. Dans D, il est bleu ; dehors, il devient orange. Tester un point, c'est vérifier <b>chaque</b> condition.",
       f: ["(0\\,;\\,0.5)\\ :\\ 1-0.5=0.5\\ge 0,\\ \\ 0.5-0^2=0.5>0\\ \\Rightarrow\\ \\in D", "(1\\,;\\,0.5)\\ :\\ 0.5-1^2=-0.5\\le 0\\ \\Rightarrow\\ \\notin D"].map(D),
       curseur: {de: -1.15, a: 1.15, duree: 4200, min: -1.3, max: 1.3, label: "x", maj: function (x) { sondeA(x); }}},
      {t: "Lire par bandes verticales", groupes: ["dom", "bv"], resultat: true,
       p: "Fais glisser la bande verticale. À l'abscisse x, elle part de la parabole (y = x², exclue) et s'arrête sur la droite (y = 1). Elle n'existe que si x² < 1, c'est-à-dire −1 < x < 1 : ce sont les bornes extérieures.",
       f: ["D=\\{-1<x<1,\\ \\ x^2<y\\le 1\\}"],
       curseur: {de: -0.9, a: 0.6, duree: 3600, min: -0.98, max: 0.98, label: "x", maj: function (x) { bandeV(x); }}},
      {t: "Lire par bandes horizontales", groupes: ["dom", "bh"], resultat: true,
       p: "Fais maintenant glisser une bande horizontale. À la hauteur y, y > x² veut dire x² < y, c'est-à-dire −√y < x < √y. La bande existe pour 0 < y ≤ 1. Même domaine, autre description : c'est ce qui permet d'intégrer dans l'autre ordre.",
       f: ["x^2<y\\iff -\\sqrt{y}<x<\\sqrt{y}\\quad (y>0)", "D=\\{0<y\\le 1,\\ \\ -\\sqrt{y}<x<\\sqrt{y}\\}"],
       curseur: {de: 0.05, a: 0.8, duree: 3400, min: 0.02, max: 1, label: "y", maj: function (y) { bandeH(y); }}},
      {t: "Aire de D dans les deux ordres", groupes: ["dom"], resultat: true,
       p: "L'aire de D est l'intégrale double de 1. Par bandes verticales, chaque bande a pour longueur 1 − x². Par bandes horizontales, chacune a pour longueur 2√y. Les deux ordres donnent le même nombre : une vérification intégrée.",
       f: ["\\int_{-1}^{1}\\!\\int_{x^2}^{1}dy\\,dx=\\int_{-1}^{1}(1-x^2)\\,dx=\\Big[x-\\tfrac{x^3}{3}\\Big]_{-1}^{1}=\\tfrac{2}{3}+\\tfrac{2}{3}", "\\int_{0}^{1}\\!\\int_{-\\sqrt{y}}^{\\sqrt{y}}dx\\,dy=\\int_0^1 2\\sqrt{y}\\,dy=\\Big[\\tfrac{4}{3}\\,y^{3/2}\\Big]_0^1", "\\text{Aire}(D)=\\tfrac{4}{3}"]},
      {t: "Erreurs fréquentes", groupes: ["dom", "piege"],
       p: "<b>1.</b> Tracer y = x² en trait plein : l'origine (0 ; 0) serait dans D, or ln(0 − 0) = ln(0) n'existe pas. Inégalité stricte, pointillés.<br><b>2.</b> Prendre la <b>réunion</b> des régions : un point doit vérifier <b>toutes</b> les conditions.<br><b>3.</b> Mettre x dans les bornes extérieures du second ordre : les bornes extérieures sont toujours des nombres (0 et 1), les bornes intérieures dépendent de la variable extérieure.",
       f: ["(0\\,;\\,0)\\ :\\ y-x^2=0\\not>0\\ \\Rightarrow\\ (0\\,;\\,0)\\notin D"]},
      {t: "À toi", groupes: ["ex"],
       p: "Soit h(x, y) = √(y − x²) + √(x − y²). Son domaine est {x² ≤ y et y² ≤ x} : la région entre deux paraboles, dans le carré unité. Calcule son <b>aire</b>. Indice : bandes verticales de y = x² à y = √x.",
       f: ["\\text{Aire}=\\int_0^1\\big(\\sqrt{x}-x^2\\big)\\,dx=\\;?"],
       exo: {reponse: 1 / 3, tolerance: 0.005, ok: "Exact : 2/3 − 1/3 = 1/3.", ko: "Pas encore. Une primitive de √x est (2/3) × x^(3/2), une primitive de x² est x³/3 : évalue entre 0 et 1.",
             solution: "\\int_0^1\\big(\\sqrt{x}-x^2\\big)\\,dx=\\Big[\\tfrac{2}{3}\\,x^{3/2}-\\tfrac{x^3}{3}\\Big]_0^1=\\tfrac{2}{3}-\\tfrac{1}{3}=\\tfrac{1}{3}"}}
    ];
    return {aria: en ? "Interactive figure: the domain of a function of two variables" : "Figure interactive : le domaine d'une fonction de deux variables", scenes: scenes};
  });
})();
