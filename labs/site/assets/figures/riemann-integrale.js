/* Interactive figure: from Riemann sums to the integral (Parcours mathématiques, V07).
 * f(x) = x² on [0, 1]: L_4 = 7/32, R_4 = 15/32, L_n = (n − 1)(2n − 1)/(6n²), R_n = (n + 1)(2n + 1)/(6n²), R_n − L_n = 1/n,
 * both tend to 1/3; area function A(t), A'(t) = f(t) (fundamental theorem); exercise ∫_1^2 x² dx = 7/3 (tests/test_figures.py).
 */
(function () {
  "use strict";
  ABFig.monter("riemann-integrale", function (F) {
    var en = F.en, s = F.s, lab = F.lab, dec = F.dec, dec3 = F.dec3;
    var D = function (t) { return en ? t : t.replace(/(\d)\.(\d)/g, "$1{,}$2"); }; // decimals inside TeX
    var R = F.repere({px: [70, 430], py: [400, 80], x: [0, 1.08], y: [0, 1.08], grille: [0.25, 0.5, 0.75, 1], grilleY: [0.25, 0.5, 0.75, 1],
                      ticksX: [[0.5, "1/2"], [1, "1"]], ticksY: [[0.5, "1/2"], [1, "1"]], nomX: "t"});
    var X = R.X, Y = R.Y;
    var f = function (t) { return t * t; };
    var L = function (n) { return (n - 1) * (2 * n - 1) / (6 * n * n); };
    var Rn = function (n) { return (n + 1) * (2 * n + 1) / (6 * n * n); };

    // The curve, always on (gold), and its name.
    var courbe = F.groupe("courbe");
    F.trait(F.chemin(f, 0, 1.04, X, function (t, v) { return Y(v); }), "fj-curve", ".1s", courbe);
    lab(X(0.22), Y(0.8), "f(t) = t²", "fj-label fj-gold", courbe);

    // Rectangles: left heights (blue, under the curve) or right heights (ink outline, over it).
    var rects = F.groupe("rects");
    var gauche = s("g", {}, rects), droite = s("g", {}, rects);
    function rectangles(n, mode) {
      while (gauche.firstChild) gauche.removeChild(gauche.firstChild);
      while (droite.firstChild) droite.removeChild(droite.firstChild);
      for (var k = 0; k < n; k++) {
        var a = k / n, b = (k + 1) / n;
        if (mode !== "d") s("rect", {x: X(a), y: Y(f(a)), width: X(b) - X(a), height: Y(0) - Y(f(a)), class: "fj-support", style: "stroke:#0B1626;stroke-width:.6"}, gauche);
        if (mode !== "g") s("rect", {x: X(a), y: Y(f(b)), width: X(b) - X(a), height: Y(0) - Y(f(b)), style: "fill:none;stroke:#EDF4FB;stroke-width:1.4"}, droite);
      }
    }

    // Area function A(t) and the thin strip of width h at t.
    var aire = F.groupe("aire");
    var fond = s("path", {class: "fj-curve-fill"}, aire);
    var bande = s("rect", {class: "fj-strip"}, aire);
    var tA = lab(0, 0, "", "fj-label fj-tag", aire), tH = lab(0, 0, "", "fj-label fj-tag alt", aire);
    function aireA(t, h) {
      fond.setAttribute("d", F.chemin(f, 0, t, X, function (u, v) { return Y(v); }) + "L" + X(t) + " " + Y(0) + "L" + X(0) + " " + Y(0) + "Z");
      bande.setAttribute("x", X(t)); bande.setAttribute("y", Y(f(t))); bande.setAttribute("width", Math.max(1, X(t + h) - X(t))); bande.setAttribute("height", Y(0) - Y(f(t)));
      tA.setAttribute("x", X(t * 0.55)); tA.setAttribute("y", Y(0) - 12); tA.textContent = "A(t)";
      tH.setAttribute("x", Math.min(X(t + 0.04) + 8, 420)); tH.setAttribute("y", Y(f(t) / 2) + 4); tH.textContent = "≈ f(t) × h";
      F.live("t = " + dec(t) + " : A(t) = t³/3 = " + dec3(t * t * t / 3) + (en ? ", and A grows at the speed f(t) = " : ", et A croît à la vitesse f(t) = ") + dec3(f(t)) + ".");
    }
    var pleine = F.groupe("pleine");
    s("path", {d: F.chemin(f, 0, 1, X, function (u, v) { return Y(v); }) + "L" + X(1) + " " + Y(0) + "L" + X(0) + " " + Y(0) + "Z", class: "fj-event fade", style: "--d:.4s"}, pleine);
    lab(X(0.72), Y(0.12), "1/3", "fj-label fj-big", pleine);

    function nSomme(v) {
      var n = Math.max(1, Math.round(v));
      rectangles(n, "gd");
      F.live("n = " + n + " : L_n = " + dec3(L(n)) + ", R_n = " + dec3(Rn(n)) + (en ? ", gap R_n − L_n = 1/n = " : ", écart R_n − L_n = 1/n = ") + dec3(1 / n) + ".");
    }

    var scenes = en ? [
      {t: "Definition", groupes: ["courbe", "pleine"],
       p: "<b>Definition.</b> For f ≥ 0 continuous on [a, b], the integral ∫ₐᵇ f(t) dt is the area between the curve and the axis: the common limit of the sums of areas of rectangles (Riemann sums) when their width tends to 0.<br><br><b>In simple terms:</b> we cut the area into thin rectangles, add them up, and make them thinner and thinner.<br><br>Example: at the fictional company Actu-Basics Insurance, claims are reported at the rate f(t) = t² thousand per hour during the first hour. The number reported in that hour is the area under the curve.",
       f: ["\\int_a^b f(t)\\,dt=\\lim_{n\\to\\infty}\\ \\sum_{k=1}^{n} f(t_k)\\times\\Delta t,\\qquad \\Delta t=\\tfrac{b-a}{n}"]},
      {t: "Four rectangles, left heights", groupes: ["courbe", "rects"], resultat: true,
       p: "Cut [0, 1] into 4 pieces of width 1/4. Each rectangle takes the height of the curve at its <b>left</b> end: 0, 1/16, 4/16, 9/16. f is increasing, so the rectangles stay below the curve: an <b>underestimate</b>.",
       f: ["L_4=\\tfrac14\\times\\Big(0+\\tfrac{1}{16}+\\tfrac{4}{16}+\\tfrac{9}{16}\\Big)=\\tfrac14\\times\\tfrac{14}{16}=\\tfrac{7}{32}=0.21875"].map(D),
       entrer: function () { rectangles(4, "g"); }},
      {t: "Right heights: an overestimate", groupes: ["courbe", "rects"], resultat: true,
       p: "Now each rectangle takes the height at its <b>right</b> end: 1/16, 4/16, 9/16, 16/16. They stick out above the curve: an <b>overestimate</b>. The true area is between the two.",
       f: ["R_4=\\tfrac14\\times\\tfrac{1+4+9+16}{16}=\\tfrac{30}{64}=\\tfrac{15}{32}=0.46875", "0.21875<\\int_0^1 t^2\\,dt<0.46875"].map(D),
       entrer: function () { rectangles(4, "gd"); }},
      {t: "More and more rectangles", groupes: ["courbe", "rects"], resultat: true,
       p: "Slide n. With n pieces, R_n = (1/n) × Σ (k/n)². The sum of the first n squares is n(n + 1)(2n + 1)/6 (proved by induction in V03). The gap between the two sums is the last rectangle, of area 1 × (1/n) = 1/n.",
       f: ["R_n=\\tfrac{1}{n^3}\\times\\sum_{k=1}^{n}k^2=\\tfrac{1}{n^3}\\times\\tfrac{n(n+1)(2n+1)}{6}=\\tfrac{(n+1)(2n+1)}{6n^2}", "L_n=\\tfrac{(n-1)(2n-1)}{6n^2},\\qquad R_n-L_n=\\tfrac{1}{n}"],
       curseur: {de: 2, a: 24, duree: 4200, min: 1, max: 40, label: "n", maj: nSomme}},
      {t: "The limit: 1/3", groupes: ["courbe", "pleine"], resultat: true,
       p: "Expand: R_n = (2n² + 3n + 1)/(6n²) = 1/3 + 1/(2n) + 1/(6n²). When n → ∞ the two last terms vanish, and L_n also tends to 1/3 since R_n − L_n = 1/n → 0. The area is squeezed between them: it equals 1/3. The fictional company receives 1/3 thousand claims, about 333, during that hour.",
       f: ["R_n=\\tfrac13+\\tfrac{1}{2n}+\\tfrac{1}{6n^2}\\ \\xrightarrow[n\\to\\infty]{}\\ \\tfrac13", "\\int_0^1 t^2\\,dt=\\tfrac13"]},
      {t: "Area function and fundamental theorem", groupes: ["courbe", "aire"], resultat: true,
       p: "<b>Definition.</b> The area function is A(t) = ∫₀ᵗ f(u) du. <b>Theorem (fundamental theorem of calculus).</b> If f is continuous, A′(t) = f(t).<br><b>Why:</b> A(t + h) − A(t) is the thin strip at t; for small h it is almost a rectangle of height f(t) and width h. Divide by h and let h → 0.",
       f: ["A(t+h)-A(t)\\approx f(t)\\times h", "\\tfrac{A(t+h)-A(t)}{h}\\ \\xrightarrow[h\\to 0]{}\\ f(t)\\quad\\Rightarrow\\quad A'(t)=f(t)"],
       curseur: {de: 0.2, a: 0.85, duree: 3600, min: 0.05, max: 1, label: "t", maj: function (t) { aireA(t, 0.04); }}},
      {t: "Compute with a primitive", groupes: ["courbe", "pleine"], resultat: true,
       p: "<b>Definition.</b> A primitive of f is a function G with G′ = f. Here G(t) = t³/3, because (t³/3)′ = 3t²/3 = t². A and G have the same derivative, so they differ by a constant; since A(0) = 0, A(t) = G(t) − G(0). No more limits: two evaluations are enough.",
       f: ["\\int_a^b f(t)\\,dt=G(b)-G(a)", "\\int_0^1 t^2\\,dt=\\Big[\\tfrac{t^3}{3}\\Big]_0^1=\\tfrac13-0=\\tfrac13"]},
      {t: "Your turn", groupes: ["courbe"],
       p: "Compute <b>∫₁² t² dt</b>, the number of thousands of claims reported between the end of the first hour and the end of the second, if the rate stays t².",
       f: ["\\int_1^2 t^2\\,dt=\\;?"],
       exo: {reponse: 7 / 3, tolerance: 0.01, ok: "Correct: 8/3 − 1/3 = 7/3, about 2.33.", ko: "Not yet. Take the primitive t³/3 and compute G(2) − G(1).",
             solution: D("\\int_1^2 t^2\\,dt=\\Big[\\tfrac{t^3}{3}\\Big]_1^2=\\tfrac83-\\tfrac13=\\tfrac73\\approx 2.33")}}
    ] : [
      {t: "Définition", groupes: ["courbe", "pleine"],
       p: "<b>Définition.</b> Pour f ≥ 0 continue sur [a, b], l'intégrale ∫ₐᵇ f(t) dt est l'aire entre la courbe et l'axe : la limite commune des sommes d'aires de rectangles (sommes de Riemann) quand leur largeur tend vers 0.<br><br><b>Plus simplement :</b> on découpe l'aire en rectangles fins, on les additionne, et on les rend de plus en plus fins.<br><br>Exemple : chez l'entreprise fictive Actu-Basics Assurance, les sinistres sont déclarés au rythme f(t) = t² milliers par heure pendant la première heure. Le nombre déclaré pendant cette heure est l'aire sous la courbe.",
       f: ["\\int_a^b f(t)\\,dt=\\lim_{n\\to\\infty}\\ \\sum_{k=1}^{n} f(t_k)\\times\\Delta t,\\qquad \\Delta t=\\tfrac{b-a}{n}"]},
      {t: "Quatre rectangles, hauteurs à gauche", groupes: ["courbe", "rects"], resultat: true,
       p: "Découpe [0, 1] en 4 morceaux de largeur 1/4. Chaque rectangle prend la hauteur de la courbe à son bord <b>gauche</b> : 0, 1/16, 4/16, 9/16. f est croissante, donc les rectangles restent sous la courbe : une <b>sous-estimation</b>.",
       f: ["L_4=\\tfrac14\\times\\Big(0+\\tfrac{1}{16}+\\tfrac{4}{16}+\\tfrac{9}{16}\\Big)=\\tfrac14\\times\\tfrac{14}{16}=\\tfrac{7}{32}=0.21875"].map(D),
       entrer: function () { rectangles(4, "g"); }},
      {t: "Hauteurs à droite : une surestimation", groupes: ["courbe", "rects"], resultat: true,
       p: "Chaque rectangle prend maintenant la hauteur à son bord <b>droit</b> : 1/16, 4/16, 9/16, 16/16. Ils dépassent de la courbe : une <b>surestimation</b>. La vraie aire est entre les deux.",
       f: ["R_4=\\tfrac14\\times\\tfrac{1+4+9+16}{16}=\\tfrac{30}{64}=\\tfrac{15}{32}=0.46875", "0.21875<\\int_0^1 t^2\\,dt<0.46875"].map(D),
       entrer: function () { rectangles(4, "gd"); }},
      {t: "De plus en plus de rectangles", groupes: ["courbe", "rects"], resultat: true,
       p: "Fais glisser n. Avec n morceaux, R_n = (1/n) × Σ (k/n)². La somme des n premiers carrés vaut n(n + 1)(2n + 1)/6 (démontrée par récurrence en V03). L'écart entre les deux sommes est le dernier rectangle, d'aire 1 × (1/n) = 1/n.",
       f: ["R_n=\\tfrac{1}{n^3}\\times\\sum_{k=1}^{n}k^2=\\tfrac{1}{n^3}\\times\\tfrac{n(n+1)(2n+1)}{6}=\\tfrac{(n+1)(2n+1)}{6n^2}", "L_n=\\tfrac{(n-1)(2n-1)}{6n^2},\\qquad R_n-L_n=\\tfrac{1}{n}"],
       curseur: {de: 2, a: 24, duree: 4200, min: 1, max: 40, label: "n", maj: nSomme}},
      {t: "La limite : 1/3", groupes: ["courbe", "pleine"], resultat: true,
       p: "Développe : R_n = (2n² + 3n + 1)/(6n²) = 1/3 + 1/(2n) + 1/(6n²). Quand n → ∞, les deux derniers termes disparaissent, et L_n tend aussi vers 1/3 puisque R_n − L_n = 1/n → 0. L'aire est coincée entre les deux : elle vaut 1/3. L'entreprise fictive reçoit 1/3 de millier de déclarations, environ 333, pendant cette heure.",
       f: ["R_n=\\tfrac13+\\tfrac{1}{2n}+\\tfrac{1}{6n^2}\\ \\xrightarrow[n\\to\\infty]{}\\ \\tfrac13", "\\int_0^1 t^2\\,dt=\\tfrac13"]},
      {t: "Fonction aire et théorème fondamental", groupes: ["courbe", "aire"], resultat: true,
       p: "<b>Définition.</b> La fonction aire est A(t) = ∫₀ᵗ f(u) du. <b>Théorème (théorème fondamental de l'analyse).</b> Si f est continue, A′(t) = f(t).<br><b>Pourquoi :</b> A(t + h) − A(t) est la bande fine en t ; pour h petit, c'est presque un rectangle de hauteur f(t) et de largeur h. On divise par h et on fait tendre h vers 0.",
       f: ["A(t+h)-A(t)\\approx f(t)\\times h", "\\tfrac{A(t+h)-A(t)}{h}\\ \\xrightarrow[h\\to 0]{}\\ f(t)\\quad\\Rightarrow\\quad A'(t)=f(t)"],
       curseur: {de: 0.2, a: 0.85, duree: 3600, min: 0.05, max: 1, label: "t", maj: function (t) { aireA(t, 0.04); }}},
      {t: "Calculer avec une primitive", groupes: ["courbe", "pleine"], resultat: true,
       p: "<b>Définition.</b> Une primitive de f est une fonction G telle que G′ = f. Ici G(t) = t³/3, car (t³/3)′ = 3t²/3 = t². A et G ont la même dérivée, donc elles diffèrent d'une constante ; comme A(0) = 0, A(t) = G(t) − G(0). Plus de limite : deux évaluations suffisent.",
       f: ["\\int_a^b f(t)\\,dt=G(b)-G(a)", "\\int_0^1 t^2\\,dt=\\Big[\\tfrac{t^3}{3}\\Big]_0^1=\\tfrac13-0=\\tfrac13"]},
      {t: "À toi", groupes: ["courbe"],
       p: "Calcule <b>∫₁² t² dt</b>, le nombre de milliers de sinistres déclarés entre la fin de la première heure et la fin de la deuxième, si le rythme reste t².",
       f: ["\\int_1^2 t^2\\,dt=\\;?"],
       exo: {reponse: 7 / 3, tolerance: 0.01, ok: "Exact : 8/3 − 1/3 = 7/3, environ 2,33.", ko: "Pas encore. Prends la primitive t³/3 et calcule G(2) − G(1).",
             solution: D("\\int_1^2 t^2\\,dt=\\Big[\\tfrac{t^3}{3}\\Big]_1^2=\\tfrac83-\\tfrac13=\\tfrac73\\approx 2.33")}}
    ];
    return {aria: en ? "Interactive figure: from Riemann sums to the integral" : "Figure interactive : des sommes de Riemann à l'intégrale", scenes: scenes};
  });
})();
