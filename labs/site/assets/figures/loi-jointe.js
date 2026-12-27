/* Interactive figure: domain of a continuous joint law in two variables (Parcours probabilités, P16).
 *
 * Example used everywhere (it is recomputed by tests/test_figures.py):
 *   f(x, y) = 6x on 0 < x < y < 1, P(X + Y < 1) = 1/4 in both orders of integration,
 *   f_X(x) = 6x × (1 − x), f_Y(y) = 3y², P(Y < 1/2) = 1/8.
 * The support is drawn stroke by stroke, the event appears, a sliding strip shows the bounds of integration,
 * the marginal laws grow from the strip, and a 3D view shows the probability as a volume.
 * Everything is SVG (sharp at any zoom), keyboard-usable, and calm when the reader asks for reduced motion.
 */
(function () {
  "use strict";
  var root = document.querySelector('[data-figure="loi-jointe"]');
  if (!root) return;
  var en = document.documentElement.lang === "en";
  // Calm in light mode too (DEC-136): the figure starts on its final drawing, every step stays available.
  var calme = (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) ||
              document.documentElement.getAttribute("data-leger") === "1";
  var NS = "http://www.w3.org/2000/svg";
  var nf = new Intl.NumberFormat(en ? "en-GB" : "fr-FR", {minimumFractionDigits: 2, maximumFractionDigits: 2});
  var dec = function (v) { return nf.format(v); };
  // Decimal numbers inside TeX: a comma in French needs braces, otherwise KaTeX adds a space after it.
  var tdec = function (v) { return en ? dec(v) : dec(v).replace(",", "{,}"); };

  // ---------- Texts (definition first, then the intuition: JG, 29/11/2026) ----------
  var T = en ? {
    aria: "Interactive figure: the domain of a joint density in two variables",
    prev: "Previous", next: "Next", replay: "Replay", step: "Step", of: "of",
    curseur_x: "Position of the strip, x", curseur_y: "Position of the strip, y",
    vue3d_aide: "Drag the figure (or use the arrow keys) to turn it.",
    isoler: "Show only the event", tout: "Show the whole density",
    repondre: "Check", reponse_ok: "Correct: P(Y < 1/2) = 1/8 = 0.125.",
    reponse_ko: "Not yet. Use the horizontal strip: for a fixed y, x goes from 0 to y, then integrate the marginal of Y from 0 to 1/2.",
    placeholder: "Your answer, e.g. 0.3 or 3/10",
    scenes: [
      {t: "Definition", p: "<b>Definition.</b> A pair (X, Y) has the <b>joint density</b> f when f ≥ 0, its double integral over the plane is 1, and for every region A of the plane the probability that (X, Y) falls in A is the double integral of f over A.<br><br><b>In simple terms:</b> f spreads one unit of probability over the plane, like sand. The probability of a region is the amount of sand above it.",
       f: ["P\\big((X,Y)\\in A\\big)=\\iint_A f(x,y)\\,dx\\,dy", "\\iint_{\\mathbb R^2} f(x,y)\\,dx\\,dy=1"]},
      {t: "The support", p: "Our example, for the fictional company Actu-Basics Insurance: X and Y are the times, in years, of two successive claims, so X comes before Y. The density is f(x, y) = 6x on <b>0 < x < y < 1</b>, and 0 elsewhere.<br><br>The support is drawn line by line: x > 0 is the vertical axis, y < 1 is the top edge, and x < y means <b>above the diagonal</b> y = x. Move the pointer over the figure: it says whether the point is in the support and gives f there.",
       f: ["\\int_0^1\\!\\int_x^1 6x\\,dy\\,dx=\\int_0^1 6x\\times(1-x)\\,dx", "=\\int_0^1 (6x-6x^2)\\,dx=\\big[3x^2-2x^3\\big]_0^1=3-2=1"]},
      {t: "The event", p: "We want <b>P(X + Y < 1)</b>. The line x + y = 1 cuts the triangle. The event is the gold part: inside the support <b>and</b> below that line.<br><br>The density is 0 outside the support, so we only ever integrate over the gold region, never over the whole square.",
       f: ["P(X+Y<1)=\\iint_{\\{0<x<y,\\;x+y<1\\}} 6x\\,dx\\,dy"]},
      {t: "Order dy then dx", p: "Fix x and slide the vertical strip. Read its bottom on the diagonal (y = x) and its top on the line (y = 1 − x). The strip exists only while x < 1 − x, that is <b>x < 1/2</b>: these are the bounds of the outer integral.",
       f: ["P=\\int_0^{1/2}\\!\\int_x^{1-x} 6x\\,dy\\,dx", "=\\int_0^{1/2} 6x\\times(1-2x)\\,dx", "=6\\times\\Big[\\tfrac{x^2}{2}-\\tfrac{2x^3}{3}\\Big]_0^{1/2}", "=6\\times\\Big(\\tfrac18-\\tfrac1{12}\\Big)=6\\times\\tfrac1{24}=\\tfrac14"]},
      {t: "Order dx then dy", p: "Now fix y and slide the horizontal strip. It always starts at x = 0, but its right end <b>changes line at y = 1/2</b>: on the diagonal (x = y) below, on the line (x = 1 − y) above. One integral is not enough: we cut it in two.<br><br><b>Frequent mistakes:</b> keeping x from 0 to y all the way up gives 1, the mass of the whole support, not of the event; taking x from 0 to 1 − y for every y also gives 1, because 6x is then integrated outside the support.",
       f: ["P=\\int_0^{1/2}\\!\\int_0^{y} 6x\\,dx\\,dy", "\\quad+\\int_{1/2}^{1}\\!\\int_0^{1-y} 6x\\,dx\\,dy", "=\\int_0^{1/2} 3y^2\\,dy+\\int_{1/2}^{1} 3\\times(1-y)^2\\,dy", "=\\big[y^3\\big]_0^{1/2}+\\big[-(1-y)^3\\big]_{1/2}^{1}", "=\\tfrac18+\\tfrac18=\\tfrac14"]},
      {t: "Marginal law of X", p: "<b>Definition.</b> The marginal density of X is obtained by integrating the joint density over all values of y, at fixed x.<br><br><b>In simple terms:</b> we pile up all the sand of the vertical strip and put it on the x axis. The strip goes from y = x to y = 1, and the curve above the figure grows with it.",
       f: ["f_X(x)=\\int_{-\\infty}^{+\\infty} f(x,y)\\,dy=\\int_x^1 6x\\,dy", "=6x\\times(1-x),\\quad 0<x<1"]},
      {t: "Marginal law of Y", p: "Same idea with the horizontal strip: at fixed y, x goes from 0 to y. We pile up the sand of the strip on the y axis: the curve on the right grows with it. Check: the integral of 3y² from 0 to 1 is [y³] from 0 to 1, which is 1.",
       f: ["f_Y(y)=\\int_0^{y} 6x\\,dx=\\big[3x^2\\big]_0^{y}", "=3y^2,\\quad 0<y<1"]},
      {t: "The probability is a volume", p: "Above each point of the support, the surface rises to the height f(x, y) = 6x. The probability of the event is the <b>volume of sand above the gold region</b>: 1/4 of the total volume, which is 1.<br><br>Turn the figure, then isolate the event to see its cut along x + y = 1.",
       f: ["P(X+Y<1)=\\text{volume above the event}", "=\\tfrac14"]},
      {t: "Your turn", p: "Compute <b>P(Y < 1/2)</b>. Start from the figure: which strip makes the bounds simplest?",
       f: ["P\\big(Y<\\tfrac12\\big)=\\;?"]}
    ]
  } : {
    aria: "Figure interactive : le domaine d'une densité jointe à deux variables",
    prev: "Précédent", next: "Suivant", replay: "Rejouer", step: "Étape", of: "sur",
    curseur_x: "Position de la bande, x", curseur_y: "Position de la bande, y",
    vue3d_aide: "Fais glisser la figure (ou utilise les flèches du clavier) pour la tourner.",
    isoler: "Ne montrer que l'événement", tout: "Montrer toute la densité",
    repondre: "Vérifier", reponse_ok: "Exact : P(Y < 1/2) = 1/8 = 0,125.",
    reponse_ko: "Pas encore. Prends la bande horizontale : à y fixé, x va de 0 à y, puis intègre la marginale de Y de 0 à 1/2.",
    placeholder: "Ta réponse, par exemple 0,3 ou 3/10",
    scenes: [
      {t: "Définition", p: "<b>Définition.</b> Un couple (X, Y) a pour <b>densité jointe</b> f quand f ≥ 0, que son intégrale double sur le plan vaut 1, et que, pour toute région A du plan, la probabilité que (X, Y) tombe dans A est l'intégrale double de f sur A.<br><br><b>Plus simplement :</b> f répand une unité de probabilité sur le plan, comme du sable. La probabilité d'une région, c'est la quantité de sable au-dessus d'elle.",
       f: ["P\\big((X,Y)\\in A\\big)=\\iint_A f(x,y)\\,dx\\,dy", "\\iint_{\\mathbb R^2} f(x,y)\\,dx\\,dy=1"]},
      {t: "Le support", p: "Notre exemple, pour l'entreprise fictive Actu-Basics Assurance : X et Y sont les dates, en années, de deux sinistres successifs, donc X vient avant Y. La densité vaut f(x, y) = 6x sur <b>0 < x < y < 1</b>, et 0 ailleurs.<br><br>Le support se trace trait par trait : x > 0, c'est l'axe vertical ; y < 1, le bord du haut ; x < y veut dire <b>au-dessus de la diagonale</b> y = x. Promène le pointeur sur la figure : il dit si le point est dans le support et donne f en ce point.",
       f: ["\\int_0^1\\!\\int_x^1 6x\\,dy\\,dx=\\int_0^1 6x\\times(1-x)\\,dx", "=\\int_0^1 (6x-6x^2)\\,dx=\\big[3x^2-2x^3\\big]_0^1=3-2=1"]},
      {t: "L'événement", p: "On cherche <b>P(X + Y < 1)</b>. La droite x + y = 1 coupe le triangle. L'événement, c'est la partie dorée : dans le support <b>et</b> sous cette droite.<br><br>La densité est nulle hors du support : on n'intègre donc que sur la région dorée, jamais sur tout le carré.",
       f: ["P(X+Y<1)=\\iint_{\\{0<x<y,\\;x+y<1\\}} 6x\\,dx\\,dy"]},
      {t: "Ordre dy puis dx", p: "Fixe x et fais glisser la bande verticale. Lis son bas sur la diagonale (y = x) et son haut sur la droite (y = 1 − x). La bande n'existe que tant que x < 1 − x, c'est-à-dire <b>x < 1/2</b> : ce sont les bornes de l'intégrale extérieure.",
       f: ["P=\\int_0^{1/2}\\!\\int_x^{1-x} 6x\\,dy\\,dx", "=\\int_0^{1/2} 6x\\times(1-2x)\\,dx", "=6\\times\\Big[\\tfrac{x^2}{2}-\\tfrac{2x^3}{3}\\Big]_0^{1/2}", "=6\\times\\Big(\\tfrac18-\\tfrac1{12}\\Big)=6\\times\\tfrac1{24}=\\tfrac14"]},
      {t: "Ordre dx puis dy", p: "Fixe maintenant y et fais glisser la bande horizontale. Elle part toujours de x = 0, mais son bout droit <b>change de droite en y = 1/2</b> : sur la diagonale (x = y) en dessous, sur la droite (x = 1 − y) au-dessus. Une seule intégrale ne suffit pas : on coupe en deux.<br><br><b>Erreurs fréquentes :</b> garder x de 0 à y jusqu'en haut donne 1, la masse de tout le support et non celle de l'événement ; prendre x de 0 à 1 − y pour tout y donne aussi 1, car on intègre alors 6x hors du support.",
       f: ["P=\\int_0^{1/2}\\!\\int_0^{y} 6x\\,dx\\,dy", "\\quad+\\int_{1/2}^{1}\\!\\int_0^{1-y} 6x\\,dx\\,dy", "=\\int_0^{1/2} 3y^2\\,dy+\\int_{1/2}^{1} 3\\times(1-y)^2\\,dy", "=\\big[y^3\\big]_0^{1/2}+\\big[-(1-y)^3\\big]_{1/2}^{1}", "=\\tfrac18+\\tfrac18=\\tfrac14"]},
      {t: "Loi marginale de X", p: "<b>Définition.</b> La densité marginale de X s'obtient en intégrant la densité jointe sur toutes les valeurs de y, à x fixé.<br><br><b>Plus simplement :</b> on rassemble tout le sable de la bande verticale et on le pose sur l'axe des x. La bande va de y = x à y = 1, et la courbe au-dessus de la figure grandit avec elle.",
       f: ["f_X(x)=\\int_{-\\infty}^{+\\infty} f(x,y)\\,dy=\\int_x^1 6x\\,dy", "=6x\\times(1-x),\\quad 0<x<1"]},
      {t: "Loi marginale de Y", p: "Même idée avec la bande horizontale : à y fixé, x va de 0 à y. On pose le sable de la bande sur l'axe des y : la courbe de droite grandit avec elle. Vérification : l'intégrale de 3y² de 0 à 1 vaut [y³] de 0 à 1, soit 1.",
       f: ["f_Y(y)=\\int_0^{y} 6x\\,dx=\\big[3x^2\\big]_0^{y}", "=3y^2,\\quad 0<y<1"]},
      {t: "La probabilité est un volume", p: "Au-dessus de chaque point du support, la surface monte à la hauteur f(x, y) = 6x. La probabilité de l'événement, c'est le <b>volume de sable au-dessus de la région dorée</b> : 1/4 du volume total, qui vaut 1.<br><br>Fais tourner la figure, puis isole l'événement pour voir sa coupe le long de x + y = 1.",
       f: ["P(X+Y<1)=\\text{volume au-dessus de l'événement}", "=\\tfrac14"]},
      {t: "À toi", p: "Calcule <b>P(Y < 1/2)</b>. Pars de la figure : quelle bande rend les bornes les plus simples ?",
       f: ["P\\big(Y<\\tfrac12\\big)=\\;?"]}
    ]
  };

  // ---------- Helpers ----------
  function s(tag, attrs, parent) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function h(tag, cls, parent, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    if (parent) parent.appendChild(n);
    return n;
  }
  function tex(el, src) {
    if (window.katex) { try { window.katex.render(src, el, {displayMode: true, throwOnError: false}); return; } catch (e) { /* plain text below */ } }
    el.textContent = src;
  }

  // Plot frame: unit square from px (80, 440) to (400, 120); marginal of X above, of Y on the right.
  var X0 = 80, Y0 = 440, U = 320;
  var X = function (x) { return X0 + x * U; }, Y = function (y) { return Y0 - y * U; };
  var MX = 54, MY = 26; // px per unit of f_X (max 1.5) and of f_Y (max 3)
  var pts = function (arr) { return arr.map(function (p) { return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1); }).join(" "); };

  function chemin(fn, a, b, ox, oy, sx, sy) {
    var d = "";
    for (var i = 0; i <= 60; i++) { var t = a + (b - a) * i / 60, v = fn(t); d += (i ? "L" : "M") + ox(t, v).toFixed(1) + " " + oy(t, v).toFixed(1); }
    return d;
  }

  // ---------- Layout ----------
  root.classList.add("fig-jointe", "math-rendered");
  root.setAttribute("role", "group");
  root.setAttribute("aria-label", T.aria);
  var scene2d = h("div", "fj-stage", root);
  var svg = s("svg", {viewBox: "0 0 520 480", class: "fj-svg", role: "img", "aria-labelledby": "fj-titre"}, scene2d);
  var svg3 = s("svg", {viewBox: "0 0 520 480", class: "fj-svg fj-3d", role: "img", tabindex: "0", "aria-label": T.vue3d_aide}, scene2d);
  var panneau = h("div", "fj-panel", root);
  var compteur = h("p", "fj-count mono", panneau);
  var titre = h("h3", "fj-title", panneau); titre.id = "fj-titre";
  var texte = h("p", "fj-text", panneau);
  var formules = h("div", "fj-formulas formula", panneau);
  var direct = h("p", "fj-live", panneau); direct.setAttribute("aria-live", "polite");
  var controle = h("div", "fj-control", panneau);
  var curseur = h("input", "fj-range", controle);
  curseur.type = "range"; curseur.min = "0"; curseur.max = "1000"; curseur.step = "1";
  var bascule3d = h("button", "fj-btn fj-btn-ghost", controle); bascule3d.type = "button";
  var exo = h("form", "fj-exo", panneau);
  var champ = h("input", "fj-input", exo); champ.type = "text"; champ.inputMode = "decimal"; champ.placeholder = T.placeholder;
  champ.setAttribute("aria-label", T.placeholder);
  var verif = h("button", "fj-btn", exo, T.repondre); verif.type = "submit";
  var retour = h("p", "fj-feedback", exo); retour.setAttribute("aria-live", "polite");
  var nav = h("div", "fj-nav", root);
  var bPrev = h("button", "fj-btn fj-btn-ghost", nav, "← " + T.prev); bPrev.type = "button";
  var points = h("div", "fj-dots", nav);
  var bRejouer = h("button", "fj-btn fj-btn-ghost", nav, "↺ " + T.replay); bRejouer.type = "button";
  var bNext = h("button", "fj-btn", nav, T.next + " →"); bNext.type = "button";
  var dots = T.scenes.map(function (sc, i) {
    var b = h("button", "fj-dot", points); b.type = "button"; b.setAttribute("aria-label", T.step + " " + (i + 1) + " · " + sc.t);
    b.addEventListener("click", function () { aller(i); });
    return b;
  });

  // ---------- 2D drawing ----------
  var defs = s("defs", {}, svg);
  var motif = s("pattern", {id: "fj-hachure", width: "8", height: "8", patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)"}, defs);
  s("line", {x1: "0", y1: "0", x2: "0", y2: "8", class: "fj-hatch"}, motif);
  var g = {}; // groups shown by scene
  function groupe(nom, scenes) { g[nom] = s("g", {class: "fj-g", "data-scenes": scenes.join(" ")}, svg); return g[nom]; }

  // A dashed boundary cannot be drawn with the dash trick of .trace: a solid traced copy reveals it through a mask.
  var nMasque = 0;
  function pointille(d, cls, delai, parent) {
    var id = "fj-m" + (nMasque++);
    var m = s("mask", {id: id, maskUnits: "userSpaceOnUse", x: "0", y: "0", width: "520", height: "480"}, parent);
    s("path", {d: d, class: "fj-maskline trace", pathLength: "1", style: "--d:" + delai}, m);
    return s("path", {d: d, class: cls, mask: "url(#" + id + ")"}, parent);
  }

  // Grid and axes (all scenes).
  var grille = groupe("grille", [0, 1, 2, 3, 4, 5, 6]);
  for (var k = 1; k < 10; k++) {
    s("line", {x1: X(k / 10), y1: Y(0), x2: X(k / 10), y2: Y(1), class: "fj-grid"}, grille);
    s("line", {x1: X(0), y1: Y(k / 10), x2: X(1), y2: Y(k / 10), class: "fj-grid"}, grille);
  }
  var axes = groupe("axes", [0, 1, 2, 3, 4, 5, 6]);
  s("path", {d: "M" + X(0) + " " + Y(0) + "H" + (X(1) + 18), class: "fj-axis trace", pathLength: "1"}, axes);
  s("path", {d: "M" + X(0) + " " + Y(0) + "V" + (Y(1) - 18), class: "fj-axis trace", pathLength: "1"}, axes);
  s("path", {d: "M" + (X(1) + 18) + " " + Y(0) + "l-7 -4v8z", class: "fj-arrow"}, axes);
  s("path", {d: "M" + X(0) + " " + (Y(1) - 18) + "l-4 7h8z", class: "fj-arrow"}, axes);
  var lab = function (x, y, txt, cls, parent) { var n = s("text", {x: x, y: y, class: cls || "fj-label"}, parent); n.textContent = txt; return n; };
  lab(X(1) + 22, Y(0) + 5, "x", "fj-label fj-it", axes);
  lab(X(0) - 5, Y(1) - 24, "y", "fj-label fj-it", axes);
  lab(X(0) - 12, Y(0) + 18, "0", "fj-tick", axes);
  lab(X(1) - 4, Y(0) + 18, "1", "fj-tick", axes);
  lab(X(0.5) - 9, Y(0) + 18, "1/2", "fj-tick", axes);
  lab(X(0) - 16, Y(1) + 4, "1", "fj-tick", axes);
  lab(X(0) - 26, Y(0.5) + 4, "1/2", "fj-tick", axes);

  // Support, read one inequality at a time (shared rule with the video design): first the square 0 < x, y < 1,
  // then the diagonal y = x, then the fill. Strict inequalities: dashed boundaries in the alert colour.
  var support = groupe("support", [1, 2, 3, 4, 5, 6]);
  pointille("M" + X(0) + " " + Y(0) + "H" + X(1) + "V" + Y(1) + "H" + X(0) + "Z", "fj-square", ".1s", support);
  pointille("M" + X(0) + " " + Y(0) + "L" + X(1) + " " + Y(1), "fj-edge", "1.1s", support);
  s("polygon", {points: pts([[0, 0], [0, 1], [1, 1]]), class: "fj-support fade", style: "--d:1.9s"}, support);
  lab(X(0.62), Y(0.56) + 2, "y = x", "fj-label fj-on-line", support).setAttribute("transform", "rotate(-45 " + X(0.62) + " " + Y(0.56) + ")");
  lab(X(0.12), Y(0.74), "0 < x < y < 1", "fj-label fj-big fade", groupe("titreSupport", [1])).setAttribute("style", "--d:2.2s");

  // Event: line x + y = 1 and the gold region.
  var evenement = groupe("evenement", [2, 3, 4, 7]);
  s("polygon", {points: pts([[0, 0], [0, 1], [0.5, 0.5]]), class: "fj-event fade"}, evenement);
  pointille("M" + X(0) + " " + Y(1) + "L" + X(1) + " " + Y(0), "fj-cut", "0s", evenement);
  lab(X(0.68) + 6, Y(0.34), "x + y = 1", "fj-label fj-on-line", evenement).setAttribute("transform", "rotate(45 " + (X(0.68) + 6) + " " + Y(0.34) + ")");
  lab(X(0.05), Y(0.3), "x + y < 1", "fj-label fj-gold fade", evenement);
  var demi = groupe("demi", [4]);
  s("path", {d: "M" + (X(0) - 6) + " " + Y(0.5) + "H" + (X(1) + 6), class: "fj-dash trace", pathLength: "1"}, demi);

  // Sliding strips.
  var bandeV = groupe("bandeV", [3, 5]);
  var rV = s("rect", {class: "fj-strip", width: "10"}, bandeV);
  var lV = s("line", {class: "fj-strip-axis"}, bandeV);
  var pBas = s("circle", {r: "5", class: "fj-pt"}, bandeV), pHaut = s("circle", {r: "5", class: "fj-pt"}, bandeV);
  var tBas = lab(0, 0, "", "fj-label fj-tag", bandeV), tHaut = lab(0, 0, "", "fj-label fj-tag", bandeV);
  var bandeH = groupe("bandeH", [4, 6]);
  var rH = s("rect", {class: "fj-strip", height: "10"}, bandeH);
  var lH = s("line", {class: "fj-strip-axis"}, bandeH);
  var pG = s("circle", {r: "5", class: "fj-pt"}, bandeH), pD = s("circle", {r: "5", class: "fj-pt"}, bandeH);
  var tG = lab(0, 0, "", "fj-label fj-tag", bandeH), tD = lab(0, 0, "", "fj-label fj-tag", bandeH);

  // Marginals: f_X above the square (scene 5), f_Y on its right (scene 6).
  var margX = groupe("margX", [5]);
  s("path", {d: "M" + X(0) + " " + (Y(1) - 4) + "H" + X(1), class: "fj-axis-soft"}, margX);
  s("path", {d: chemin(function (t) { return 6 * t * (1 - t); }, 0, 1, function (t) { return X(t); }, function (t, v) { return Y(1) - 4 - v * MX; }), class: "fj-curve-ghost"}, margX);
  var courbeX = s("path", {class: "fj-curve"}, margX);
  var fondX = s("path", {class: "fj-curve-fill"}, margX);
  var pX = s("circle", {r: "4.5", class: "fj-pt fj-pt-gold"}, margX);
  lab(X(0.5) + 46, Y(1) - 4 - 1.5 * MX - 2, "f_X(x) = 6x × (1 − x)", "fj-label fj-gold", margX);
  var margY = groupe("margY", [6]);
  s("path", {d: "M" + (X(1) + 4) + " " + Y(0) + "V" + Y(1), class: "fj-axis-soft"}, margY);
  s("path", {d: chemin(function (t) { return 3 * t * t; }, 0, 1, function (t, v) { return X(1) + 4 + v * MY; }, function (t) { return Y(t); }), class: "fj-curve-ghost"}, margY);
  var courbeY = s("path", {class: "fj-curve"}, margY);
  var fondY = s("path", {class: "fj-curve-fill"}, margY);
  var pY = s("circle", {r: "4.5", class: "fj-pt fj-pt-gold"}, margY);
  lab(X(1) + 10, Y(1) - 10, "f_Y(y) = 3y²", "fj-label fj-gold", margY);

  // Pointer readout over the support (scene 1).
  var sonde = groupe("sonde", [1]);
  var pS = s("circle", {r: "5", class: "fj-probe"}, sonde);
  var tS = lab(0, 0, "", "fj-label fj-tag", sonde);
  pS.style.display = tS.style.display = "none";
  svg.addEventListener("pointermove", function (ev) {
    if (scene !== 1) return;
    var r = svg.getBoundingClientRect(), vx = (ev.clientX - r.left) * 520 / r.width, vy = (ev.clientY - r.top) * 480 / r.height;
    var x = (vx - X0) / U, y = (Y0 - vy) / U;
    if (x < 0 || x > 1 || y < 0 || y > 1) { pS.style.display = tS.style.display = "none"; return; }
    var dedans = x < y;
    pS.style.display = tS.style.display = "";
    pS.setAttribute("cx", vx); pS.setAttribute("cy", vy);
    pS.setAttribute("class", "fj-probe" + (dedans ? " in" : " out"));
    tS.setAttribute("x", Math.min(vx + 10, 380)); tS.setAttribute("y", vy - 10);
    tS.textContent = "(" + dec(x) + " ; " + dec(y) + ")  f = " + (dedans ? dec(6 * x) : "0");
  });
  svg.addEventListener("pointerleave", function () { pS.style.display = tS.style.display = "none"; });

  // ---------- Strip positions ----------
  function majV(x) { // vertical strip at x; scene 3: y from x to 1 − x (x < 1/2); scene 5: y from x to 1
    var haut = scene === 3 ? 1 - x : 1, w = 8;
    var vide = haut <= x;
    rV.setAttribute("x", X(x) - w / 2); rV.setAttribute("width", w);
    rV.setAttribute("y", Y(Math.max(haut, x))); rV.setAttribute("height", Math.max(0, (Math.max(haut, x) - x) * U));
    lV.setAttribute("x1", X(x)); lV.setAttribute("x2", X(x)); lV.setAttribute("y1", Y(0)); lV.setAttribute("y2", Y(1));
    pBas.setAttribute("cx", X(x)); pBas.setAttribute("cy", Y(x));
    pHaut.setAttribute("cx", X(x)); pHaut.setAttribute("cy", Y(Math.max(haut, x)));
    pHaut.style.display = vide ? "none" : "";
    tBas.setAttribute("x", X(x) + 9); tBas.setAttribute("y", Y(x) + 16); tBas.textContent = "y = x";
    tHaut.setAttribute("x", X(x) + 9); tHaut.setAttribute("y", Y(haut) - 8); tHaut.textContent = scene === 3 ? "y = 1 − x" : "y = 1";
    tHaut.style.display = vide ? "none" : "";
    if (scene === 3) {
      direct.innerHTML = vide
        ? (en ? "x = " + dec(x) + ": x > 1/2, the strip leaves the event, nothing left to integrate." : "x = " + dec(x) + " : x > 1/2, la bande sort de l'événement, plus rien à intégrer.")
        : (en ? "x = " + dec(x) + ": y goes from " + dec(x) + " to " + dec(1 - x) + "." : "x = " + dec(x) + " : y va de " + dec(x) + " à " + dec(1 - x) + ".");
    } else {
      var fx = 6 * x * (1 - x);
      courbeX.setAttribute("d", chemin(function (t) { return 6 * t * (1 - t); }, 0, x, function (t) { return X(t); }, function (t, v) { return Y(1) - 4 - v * MX; }));
      fondX.setAttribute("d", courbeX.getAttribute("d") + "L" + X(x) + " " + (Y(1) - 4) + "L" + X(0) + " " + (Y(1) - 4) + "Z");
      pX.setAttribute("cx", X(x)); pX.setAttribute("cy", Y(1) - 4 - fx * MX);
      direct.innerHTML = en ? "x = " + dec(x) + ": the strip holds f_X(x) = 6 × " + dec(x) + " × " + dec(1 - x) + " = " + dec(fx) + "."
        : "x = " + dec(x) + " : la bande porte f_X(x) = 6 × " + dec(x) + " × " + dec(1 - x) + " = " + dec(fx) + ".";
    }
  }
  function majH(y) { // horizontal strip at y; scene 4: x from 0 to min(y, 1 − y); scene 6: x from 0 to y
    var droite = scene === 4 ? Math.min(y, 1 - y) : y, w = 8, change = scene === 4 && y > 0.5;
    rH.setAttribute("x", X(0)); rH.setAttribute("width", droite * U);
    rH.setAttribute("y", Y(y) - w / 2); rH.setAttribute("height", w);
    rH.setAttribute("class", "fj-strip" + (change ? " alt" : ""));
    lH.setAttribute("x1", X(0)); lH.setAttribute("x2", X(1)); lH.setAttribute("y1", Y(y)); lH.setAttribute("y2", Y(y));
    pG.setAttribute("cx", X(0)); pG.setAttribute("cy", Y(y));
    pD.setAttribute("cx", X(droite)); pD.setAttribute("cy", Y(y));
    tG.setAttribute("x", X(0) - 50); tG.setAttribute("y", Y(y) + 4); tG.textContent = "x = 0";
    tD.setAttribute("x", X(droite) + 12); tD.setAttribute("y", Y(y) + 4); tD.textContent = change ? "x = 1 − y" : "x = y";
    tD.setAttribute("class", "fj-label fj-tag" + (change ? " alt" : ""));
    if (scene === 4) {
      direct.innerHTML = en
        ? "y = " + dec(y) + ": x goes from 0 to " + dec(droite) + (change ? ", read on the line x + y = 1 (second integral)." : ", read on the diagonal (first integral).")
        : "y = " + dec(y) + " : x va de 0 à " + dec(droite) + (change ? ", lu sur la droite x + y = 1 (deuxième intégrale)." : ", lu sur la diagonale (première intégrale).");
    } else {
      var fy = 3 * y * y;
      courbeY.setAttribute("d", chemin(function (t) { return 3 * t * t; }, 0, y, function (t, v) { return X(1) + 4 + v * MY; }, function (t) { return Y(t); }));
      fondY.setAttribute("d", courbeY.getAttribute("d") + "L" + (X(1) + 4) + " " + Y(y) + "L" + (X(1) + 4) + " " + Y(0) + "Z");
      pY.setAttribute("cx", X(1) + 4 + fy * MY); pY.setAttribute("cy", Y(y));
      direct.innerHTML = en ? "y = " + dec(y) + ": the strip holds f_Y(y) = 3 × " + dec(y) + "² = " + dec(fy) + "."
        : "y = " + dec(y) + " : la bande porte f_Y(y) = 3 × " + dec(y) + "² = " + dec(fy) + ".";
    }
  }

  // ---------- 3D view: z = 6x above the support, built from two exact triangles (event A and the rest B) ----------
  var az = -0.12, el = 0.46, isole = false;
  var A3 = [[0, 0], [0, 1], [0.5, 0.5]], B3 = [[0, 1], [0.5, 0.5], [1, 1]];
  function maille(tri, n, classe, out) {
    var P = function (i, j) {
      return [tri[0][0] + i / n * (tri[1][0] - tri[0][0]) + j / n * (tri[2][0] - tri[0][0]),
              tri[0][1] + i / n * (tri[1][1] - tri[0][1]) + j / n * (tri[2][1] - tri[0][1])];
    };
    for (var i = 0; i < n; i++) for (var j = 0; j + i < n; j++) {
      out.push({p: [P(i, j), P(i + 1, j), P(i, j + 1)], c: classe, top: true});
      if (i + j + 1 < n) out.push({p: [P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], c: classe, top: true});
    }
  }
  function mur(a, b, n, classe, out) { // vertical wall from z = 0 up to the surface along segment ab
    for (var i = 0; i < n; i++) {
      var p = [a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n], q = [a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n];
      out.push({p: [p, q], c: classe, wall: true});
    }
  }
  var faces = { tout: [], seul: [] };
  maille(A3, 12, "fj-f-a", faces.tout); maille(B3, 12, "fj-f-b", faces.tout);
  mur([0, 0], [0.5, 0.5], 8, "fj-w-a", faces.tout); mur([0.5, 0.5], [1, 1], 8, "fj-w-b", faces.tout); mur([0, 1], [1, 1], 14, "fj-w-b", faces.tout);
  maille(A3, 12, "fj-f-a", faces.seul);
  mur([0, 0], [0.5, 0.5], 8, "fj-w-a", faces.seul); mur([0, 1], [0.5, 0.5], 10, "fj-w-cut", faces.seul);
  var ZS = 0.075; // height scale: z = 6 is drawn as 0.45 of the base side
  function proj(x, y, z) {
    var u = x - 0.5, v = y - 0.5, w = z * ZS;
    var a = u * Math.cos(az) - v * Math.sin(az), b = u * Math.sin(az) + v * Math.cos(az);
    return {x: 250 + a * 290, y: 330 - (w * Math.cos(el) + b * Math.sin(el)) * 290, d: b * Math.cos(el) - w * Math.sin(el)};
  }
  var g3 = s("g", {}, svg3);
  function dessiner3d() {
    while (g3.firstChild) g3.removeChild(g3.firstChild);
    var sol = [[0, 0], [1, 0], [1, 1], [0, 1]].map(function (p) { var q = proj(p[0], p[1], 0); return q.x.toFixed(1) + "," + q.y.toFixed(1); }).join(" ");
    s("polygon", {points: sol, class: "fj-floor"}, g3);
    var base = [[0, 0], [0, 1], [1, 1]].map(function (p) { var q = proj(p[0], p[1], 0); return q.x.toFixed(1) + "," + q.y.toFixed(1); }).join(" ");
    s("polygon", {points: base, class: "fj-floor-support"}, g3);
    var liste = (isole ? faces.seul : faces.tout).map(function (f) {
      var poly;
      if (f.wall) {
        var p = f.p[0], q = f.p[1];
        poly = [proj(p[0], p[1], 0), proj(q[0], q[1], 0), proj(q[0], q[1], 6 * q[0]), proj(p[0], p[1], 6 * p[0])];
      } else {
        poly = f.p.map(function (p) { return proj(p[0], p[1], 6 * p[0]); });
      }
      var d = poly.reduce(function (m, q) { return m + q.d; }, 0) / poly.length;
      // Top faces get lighter as the surface rises (z = 6x), so the slope reads without a light model.
      var teinte = null;
      if (!f.wall) {
        var mx = f.p.reduce(function (m, p) { return m + p[0]; }, 0) / 3;
        teinte = f.c === "fj-f-a" ? "hsl(40 86% " + (38 + 34 * mx / 0.5).toFixed(0) + "%)" : "hsl(208 48% " + (30 + 30 * mx).toFixed(0) + "%)";
      }
      return {poly: poly, d: d, c: f.c, teinte: teinte};
    });
    liste.sort(function (a, b) { return b.d - a.d; });
    liste.forEach(function (f) {
      s("polygon", {points: f.poly.map(function (q) { return q.x.toFixed(1) + "," + q.y.toFixed(1); }).join(" "), class: "fj-face " + f.c, style: f.teinte ? "fill:" + f.teinte + ";stroke:" + f.teinte : ""}, g3);
    });
    var o = proj(0, 0, 0), ax = proj(1.15, 0, 0), ay = proj(0, 1.15, 0), az3 = proj(0, 0, 7);
    [[ax, "x"], [ay, "y"], [az3, "z"]].forEach(function (a) {
      s("line", {x1: o.x, y1: o.y, x2: a[0].x, y2: a[0].y, class: "fj-axis3"}, g3);
      lab(a[0].x + 6, a[0].y + 4, a[1], "fj-label fj-it", g3);
    });
    var sommet = proj(1, 1, 6);
    lab(Math.min(sommet.x + 8, 368), sommet.y - 12, "z = f(x, y) = 6x", "fj-label", g3);
  }
  var glisse = null;
  svg3.addEventListener("pointerdown", function (ev) { glisse = {x: ev.clientX, y: ev.clientY, az: az, el: el}; svg3.setPointerCapture(ev.pointerId); });
  svg3.addEventListener("pointermove", function (ev) {
    if (!glisse) return;
    az = glisse.az + (ev.clientX - glisse.x) * 0.01;
    el = Math.max(0.08, Math.min(1.45, glisse.el + (ev.clientY - glisse.y) * 0.008));
    dessiner3d();
  });
  svg3.addEventListener("pointerup", function () { glisse = null; });
  svg3.addEventListener("keydown", function (ev) {
    var pas = {ArrowLeft: [-0.12, 0], ArrowRight: [0.12, 0], ArrowUp: [0, 0.08], ArrowDown: [0, -0.08]}[ev.key];
    if (!pas) return;
    ev.preventDefault(); az += pas[0]; el = Math.max(0.08, Math.min(1.45, el + pas[1])); dessiner3d();
  });
  bascule3d.addEventListener("click", function () {
    isole = !isole; bascule3d.textContent = isole ? T.tout : T.isoler; bascule3d.setAttribute("aria-pressed", String(isole)); dessiner3d();
  });

  // ---------- Exercise ----------
  exo.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var v = champ.value.trim().replace(",", ".").replace(/\s/g, ""), x = NaN;
    var m = v.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/);
    x = m ? parseFloat(m[1]) / parseFloat(m[2]) : parseFloat(v);
    var ok = Math.abs(x - 0.125) < 0.0015;
    retour.textContent = ok ? T.reponse_ok : T.reponse_ko;
    retour.className = "fj-feedback " + (ok ? "ok" : "ko");
    var fin = formules.querySelector(".fj-result");
    if (ok && !fin) { fin = formules.appendChild(document.createElement("div")); fin.className = "fj-result"; }
    if (ok) tex(fin,
      "P\\big(Y<\\tfrac12\\big)=\\int_0^{1/2} 3y^2\\,dy=\\big[y^3\\big]_0^{1/2}=\\tfrac18");
  });

  // ---------- Scenes ----------
  var scene = -1, anim = null;
  function balayer(de, a, duree, maj) { // animated sweep of the strip, then the reader takes the slider
    if (anim) cancelAnimationFrame(anim);
    if (calme) { maj(a); curseur.value = String(Math.round(a * 1000)); return; }
    var t0 = null;
    function pas(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / duree), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2, v = de + (a - de) * e;
      maj(v); curseur.value = String(Math.round(v * 1000));
      if (k < 1) anim = requestAnimationFrame(pas);
    }
    anim = requestAnimationFrame(pas);
  }
  function rejouerTraces() {
    svg.querySelectorAll(".fj-g.on .trace, .fj-g.on .fade").forEach(function (n) {
      n.classList.remove("go"); void n.getBoundingClientRect(); n.classList.add("go");
    });
  }
  function aller(i) {
    var nouvelle = i !== scene;
    scene = Math.max(0, Math.min(T.scenes.length - 1, i));
    var sc = T.scenes[scene];
    compteur.textContent = T.step + " " + (scene + 1) + " " + T.of + " " + T.scenes.length;
    titre.textContent = sc.t;
    texte.innerHTML = sc.p;
    formules.innerHTML = "";
    sc.f.forEach(function (f, j) {
      var div = formules.appendChild(document.createElement("div"));
      // The final result of a scene is framed in gold (shared rule with the video design).
      if (j === sc.f.length - 1 && [1, 3, 4, 5, 6, 7].indexOf(scene) >= 0) div.className = "fj-result";
      tex(div, f);
    });
    direct.innerHTML = "";
    Object.keys(g).forEach(function (k) {
      var on = g[k].getAttribute("data-scenes").split(" ").indexOf(String(scene)) >= 0;
      if (on && !g[k].classList.contains("on") || nouvelle && on) g[k].classList.add("on");
      if (!on) g[k].classList.remove("on");
    });
    root.classList.toggle("fj-is-3d", scene === 7);
    root.setAttribute("data-scene", String(scene));
    controle.style.display = [3, 4, 5, 6, 7].indexOf(scene) >= 0 ? "" : "none";
    curseur.style.display = scene === 7 ? "none" : "";
    bascule3d.style.display = scene === 7 ? "" : "none";
    exo.style.display = scene === 8 ? "" : "none";
    if (scene === 8) { retour.textContent = ""; retour.className = "fj-feedback"; }
    if (anim) cancelAnimationFrame(anim);
    if (scene === 3) { curseur.setAttribute("aria-label", T.curseur_x); curseur.max = "1000"; balayer(0.02, 0.3, 2600, majV); }
    if (scene === 4) { curseur.setAttribute("aria-label", T.curseur_y); balayer(0.05, 0.75, 3400, majH); }
    if (scene === 5) { curseur.setAttribute("aria-label", T.curseur_x); balayer(0.01, 0.62, 3200, majV); }
    if (scene === 6) { curseur.setAttribute("aria-label", T.curseur_y); balayer(0.01, 0.72, 3200, majH); }
    if (scene === 7) { isole = false; bascule3d.textContent = T.isoler; bascule3d.setAttribute("aria-pressed", "false"); direct.textContent = T.vue3d_aide; dessiner3d(); }
    dots.forEach(function (d, j) { d.classList.toggle("on", j === scene); d.classList.toggle("vu", j < scene); d.setAttribute("aria-current", j === scene ? "step" : "false"); });
    bPrev.disabled = scene === 0; bNext.disabled = scene === T.scenes.length - 1;
    rejouerTraces();
  }
  curseur.addEventListener("input", function () {
    if (anim) cancelAnimationFrame(anim);
    var v = Number(curseur.value) / 1000;
    if (scene === 3 || scene === 5) majV(Math.max(0.005, Math.min(0.995, v)));
    if (scene === 4 || scene === 6) majH(Math.max(0.005, Math.min(0.995, v)));
  });
  bPrev.addEventListener("click", function () { aller(scene - 1); });
  bNext.addEventListener("click", function () { aller(scene + 1); });
  bRejouer.addEventListener("click", function () { var k = scene; scene = -1; aller(k); });
  root.addEventListener("keydown", function (ev) {
    if (ev.target.tagName === "INPUT" || ev.target === svg3) return;
    if (ev.key === "ArrowRight" || ev.key === "PageDown") { ev.preventDefault(); aller(scene + 1); }
    if (ev.key === "ArrowLeft" || ev.key === "PageUp") { ev.preventDefault(); aller(scene - 1); }
  });
  if (calme) root.classList.add("fj-calme");
  aller(0);
})();
