/* Shared engine of the interactive figures of the paths (DEC-135, JG, 27/12/2026).
 *
 * A figure file calls ABFig.monter("<name>", function (F) { ... return {aria, scenes}; }).
 * F gives the board (2D SVG 520 × 480, optional 3D SVG), drawing helpers, the live line and the strip slider.
 * Each scene: {t, p, f: [TeX lines], resultat: bool (frame the last line in gold), groupes: [names shown],
 *   curseur: {de, a, duree, label, maj(v)} (sweep then hand over to the reader),
 *   vue3d: true (show the 3D board), bouton: {libelle, libelle2, action(etat)},
 *   exo: {reponse, tolerance, ok, ko, solution (TeX)}, entrer() (called on arrival)}.
 * Colour roles are those of the video design (DEC-134): support blue, object studied gold, strict boundary dashed alert.
 */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  // Calm in light mode too (DEC-136): the figure starts on its final drawing, every step stays available.
  var calme = (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) ||
              document.documentElement.getAttribute("data-leger") === "1";

  function monter(nom, fabrique) {
    var root = document.querySelector('[data-figure="' + nom + '"]');
    if (!root) return;
    var en = document.documentElement.lang === "en";
    var nf = new Intl.NumberFormat(en ? "en-GB" : "fr-FR", {minimumFractionDigits: 2, maximumFractionDigits: 2});
    var nf3 = new Intl.NumberFormat(en ? "en-GB" : "fr-FR", {maximumFractionDigits: 3});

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
      if (window.katex) { try { window.katex.render(src, el, {displayMode: true, throwOnError: false}); return; } catch (e) { /* plain text */ } }
      el.textContent = src;
    }

    // ---------- Board ----------
    root.classList.add("fig-jointe", "fig-board", "math-rendered");
    root.setAttribute("role", "group");
    var stage = h("div", "fj-stage", root);
    var svg = s("svg", {viewBox: "0 0 520 480", class: "fj-svg", role: "img", "aria-labelledby": "fj-titre-" + nom}, stage);
    var svg3 = s("svg", {viewBox: "0 0 520 480", class: "fj-svg fj-3d", role: "img", tabindex: "0"}, stage);
    var defs = s("defs", {}, svg);
    var panneau = h("div", "fj-panel", root);
    var compteur = h("p", "fj-count mono", panneau);
    var titre = h("h3", "fj-title", panneau); titre.id = "fj-titre-" + nom;
    var texte = h("p", "fj-text", panneau);
    var formules = h("div", "fj-formulas formula", panneau);
    var direct = h("p", "fj-live", panneau); direct.setAttribute("aria-live", "polite");
    var controle = h("div", "fj-control", panneau);
    var curseur = h("input", "fj-range", controle);
    curseur.type = "range"; curseur.min = "0"; curseur.max = "1000"; curseur.step = "1";
    var bouton = h("button", "fj-btn fj-btn-ghost", controle); bouton.type = "button";
    var exo = h("form", "fj-exo", panneau);
    var champ = h("input", "fj-input", exo); champ.type = "text"; champ.inputMode = "decimal";
    var verif = h("button", "fj-btn", exo, en ? "Check" : "Vérifier"); verif.type = "submit";
    var retour = h("p", "fj-feedback", exo); retour.setAttribute("aria-live", "polite");
    champ.placeholder = en ? "Your answer, e.g. 0.3 or 3/10" : "Ta réponse, par exemple 0,3 ou 3/10";
    champ.setAttribute("aria-label", champ.placeholder);
    var nav = h("div", "fj-nav", root);
    var bPrev = h("button", "fj-btn fj-btn-ghost", nav, "← " + (en ? "Previous" : "Précédent")); bPrev.type = "button";
    var points = h("div", "fj-dots", nav);
    var bRejouer = h("button", "fj-btn fj-btn-ghost", nav, "↺ " + (en ? "Replay" : "Rejouer")); bRejouer.type = "button";
    var bNext = h("button", "fj-btn", nav, (en ? "Next" : "Suivant") + " →"); bNext.type = "button";

    var groupes = {};
    var nMasque = 0;
    var F = {
      en: en, root: root, svg: svg, svg3: svg3, defs: defs, s: s, h: h, tex: tex,
      dec: function (v) { return nf.format(v); },
      dec3: function (v) { return nf3.format(v); },
      live: function (html) { direct.innerHTML = html; },
      // A named group of SVG marks, shown by the scenes that list it (scene.groupes).
      groupe: function (nomG, parent) {
        var g = s("g", {class: "fj-g"}, parent || svg);
        groupes[nomG] = g;
        return g;
      },
      lab: function (x, y, txt, cls, parent) { var n = s("text", {x: x, y: y, class: cls || "fj-label"}, parent); n.textContent = txt; return n; },
      // A dashed boundary revealed by a solid traced copy through a mask (the dash trick of .trace cannot draw a dashed line).
      pointille: function (d, cls, delai, parent) {
        var id = "fj-" + nom + "-m" + (nMasque++);
        var m = s("mask", {id: id, maskUnits: "userSpaceOnUse", x: "-40", y: "-40", width: "600", height: "560"}, parent);
        s("path", {d: d, class: "fj-maskline trace", pathLength: "1", style: "--d:" + (delai || "0s")}, m);
        return s("path", {d: d, class: cls, mask: "url(#" + id + ")"}, parent);
      },
      trait: function (d, cls, delai, parent) { return s("path", {d: d, class: cls + " trace", pathLength: "1", style: "--d:" + (delai || "0s")}, parent); },
      chemin: function (fn, a, b, ox, oy, n) {
        var d = "", k = n || 80;
        for (var i = 0; i <= k; i++) { var t = a + (b - a) * i / k, v = fn(t); d += (i ? "L" : "M") + ox(t, v).toFixed(1) + " " + oy(t, v).toFixed(1); }
        return d;
      },
      // A plane frame: unit box [x0, x1] × [y0, y1] mapped to the pixel rectangle; draws grid, axes and ticks in group "repere".
      repere: function (o) {
        var px = o.px || [80, 400], py = o.py || [440, 120], xr = o.x || [0, 1], yr = o.y || [0, 1];
        var X = function (x) { return px[0] + (x - xr[0]) / (xr[1] - xr[0]) * (px[1] - px[0]); };
        var Y = function (y) { return py[0] + (y - yr[0]) / (yr[1] - yr[0]) * (py[1] - py[0]); };
        var g = F.groupe("repere");
        (o.grille || []).forEach(function (v) { s("line", {x1: X(v), y1: Y(yr[0]), x2: X(v), y2: Y(yr[1]), class: "fj-grid"}, g); });
        (o.grilleY || o.grille || []).forEach(function (v) { s("line", {x1: X(xr[0]), y1: Y(v), x2: X(xr[1]), y2: Y(v), class: "fj-grid"}, g); });
        var ox = X(Math.max(xr[0], 0)), oy = Y(Math.max(yr[0], 0));
        F.trait("M" + X(xr[0]) + " " + oy + "H" + (X(xr[1]) + 18), "fj-axis", "0s", g);
        F.trait("M" + ox + " " + Y(yr[0]) + "V" + (Y(yr[1]) - 18), "fj-axis", "0s", g);
        s("path", {d: "M" + (X(xr[1]) + 18) + " " + oy + "l-7 -4v8z", class: "fj-arrow"}, g);
        s("path", {d: "M" + ox + " " + (Y(yr[1]) - 18) + "l-4 7h8z", class: "fj-arrow"}, g);
        F.lab(X(xr[1]) + 22, oy + 5, o.nomX || "x", "fj-label fj-it", g);
        F.lab(ox - 5, Y(yr[1]) - 24, o.nomY || "y", "fj-label fj-it", g);
        (o.ticksX || []).forEach(function (t) { F.lab(X(t[0]) - 4 * String(t[1]).length, oy + 18, t[1], "fj-tick", g); });
        (o.ticksY || []).forEach(function (t) { F.lab(ox - 8 - 7 * String(t[1]).length, Y(t[0]) + 4, t[1], "fj-tick", g); });
        return {X: X, Y: Y, g: g};
      },
      pts: function (arr, X, Y) { return arr.map(function (p) { return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1); }).join(" "); }
    };

    // ---------- 3D board: orbit by drag or arrow keys; the figure draws with F.peindre ----------
    var vue = {az: -0.5, el: 0.45, centre: [0.5, 0.5, 0.3], echelle: 290, cx: 250, cy: 300, dessiner: null};
    var g3 = s("g", {}, svg3);
    function proj(x, y, z) {
      var u = x - vue.centre[0], v = y - vue.centre[1], w = z - vue.centre[2];
      var a = u * Math.cos(vue.az) - v * Math.sin(vue.az), b = u * Math.sin(vue.az) + v * Math.cos(vue.az);
      return {x: vue.cx + a * vue.echelle, y: vue.cy - (w * Math.cos(vue.el) + b * Math.sin(vue.el)) * vue.echelle, d: b * Math.cos(vue.el) - w * Math.sin(vue.el)};
    }
    function redessiner3d() { while (g3.firstChild) g3.removeChild(g3.firstChild); if (vue.dessiner) vue.dessiner(proj, g3); }
    F.vue3d = function (o) { for (var k in o) vue[k] = o[k]; redessiner3d(); };
    F.redessiner3d = redessiner3d;
    // Painter's algorithm: polygons [{p: [[x, y, z], …], cls, style}] sorted far to near.
    F.peindre = function (liste, g) {
      liste.map(function (f) {
        var q = f.p.map(function (p) { return proj(p[0], p[1], p[2]); });
        return {q: q, d: q.reduce(function (m, r) { return m + r.d; }, 0) / q.length, f: f};
      }).sort(function (a, b) { return b.d - a.d; }).forEach(function (o) {
        s("polygon", {points: o.q.map(function (r) { return r.x.toFixed(1) + "," + r.y.toFixed(1); }).join(" "),
          class: "fj-face " + (o.f.cls || ""), style: o.f.style || ""}, g);
      });
    };
    F.ligne3d = function (a, b, cls, g) {
      var p = proj(a[0], a[1], a[2]), q = proj(b[0], b[1], b[2]);
      return s("line", {x1: p.x, y1: p.y, x2: q.x, y2: q.y, class: cls}, g);
    };
    F.lab3d = function (p, txt, cls, g, dx, dy) { var q = proj(p[0], p[1], p[2]); return F.lab(q.x + (dx || 6), q.y + (dy || 4), txt, cls || "fj-label fj-it", g); };
    var glisse = null;
    svg3.addEventListener("pointerdown", function (ev) { glisse = {x: ev.clientX, y: ev.clientY, az: vue.az, el: vue.el}; svg3.setPointerCapture(ev.pointerId); });
    svg3.addEventListener("pointermove", function (ev) {
      if (!glisse) return;
      vue.az = glisse.az + (ev.clientX - glisse.x) * 0.01;
      vue.el = Math.max(0.05, Math.min(1.5, glisse.el + (ev.clientY - glisse.y) * 0.008));
      redessiner3d();
    });
    svg3.addEventListener("pointerup", function () { glisse = null; });
    svg3.addEventListener("keydown", function (ev) {
      var pas = {ArrowLeft: [-0.12, 0], ArrowRight: [0.12, 0], ArrowUp: [0, 0.08], ArrowDown: [0, -0.08]}[ev.key];
      if (!pas) return;
      ev.preventDefault(); vue.az += pas[0]; vue.el = Math.max(0.05, Math.min(1.5, vue.el + pas[1])); redessiner3d();
    });
    var aide3d = en ? "Drag the figure (or use the arrow keys) to turn it." : "Fais glisser la figure (ou utilise les flèches du clavier) pour la tourner.";
    svg3.setAttribute("aria-label", aide3d);

    // ---------- Scenes ----------
    var def = fabrique(F);
    root.setAttribute("aria-label", def.aria);
    var scenes = def.scenes, scene = -1, anim = null, etatBouton = false;
    var dots = scenes.map(function (sc, i) {
      var b = h("button", "fj-dot", points); b.type = "button";
      b.setAttribute("aria-label", (en ? "Step " : "Étape ") + (i + 1) + " · " + sc.t);
      b.addEventListener("click", function () { aller(i); });
      return b;
    });
    function balayer(c) {
      if (anim) cancelAnimationFrame(anim);
      var min = c.min == null ? 0 : c.min, max = c.max == null ? 1 : c.max;
      var pos = function (v) { curseur.value = String(Math.round((v - min) / (max - min) * 1000)); };
      if (calme || c.duree === 0) { c.maj(c.a); pos(c.a); return; }
      var t0 = null;
      function pas(t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / (c.duree || 3000)), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2, v = c.de + (c.a - c.de) * e;
        c.maj(v); pos(v);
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
      scene = Math.max(0, Math.min(scenes.length - 1, i));
      var sc = scenes[scene];
      compteur.textContent = (en ? "Step " : "Étape ") + (scene + 1) + (en ? " of " : " sur ") + scenes.length;
      titre.textContent = sc.t;
      texte.innerHTML = sc.p;
      formules.innerHTML = "";
      formules.style.display = sc.f && sc.f.length ? "" : "none";
      (sc.f || []).forEach(function (f, j) {
        var div = formules.appendChild(document.createElement("div"));
        if (sc.resultat && j === sc.f.length - 1) div.className = "fj-result";
        tex(div, f);
      });
      direct.innerHTML = "";
      var on = sc.groupes || [];
      Object.keys(groupes).forEach(function (k) { groupes[k].classList.toggle("on", k === "repere" ? !sc.vue3d && sc.repere !== false : on.indexOf(k) >= 0); });
      root.classList.toggle("fj-is-3d", !!sc.vue3d);
      root.setAttribute("data-scene", String(scene));
      controle.style.display = sc.curseur || sc.bouton ? "" : "none";
      curseur.style.display = sc.curseur ? "" : "none";
      bouton.style.display = sc.bouton ? "" : "none";
      exo.style.display = sc.exo ? "" : "none";
      retour.textContent = ""; retour.className = "fj-feedback"; champ.value = "";
      if (anim) cancelAnimationFrame(anim);
      if (sc.bouton) { etatBouton = false; bouton.textContent = sc.bouton.libelle; bouton.setAttribute("aria-pressed", "false"); }
      if (sc.entrer) sc.entrer();
      if (sc.vue3d) { direct.textContent = aide3d; redessiner3d(); }
      if (sc.curseur) { curseur.setAttribute("aria-label", sc.curseur.label || ""); balayer(sc.curseur); }
      dots.forEach(function (d, j) { d.classList.toggle("on", j === scene); d.classList.toggle("vu", j < scene); d.setAttribute("aria-current", j === scene ? "step" : "false"); });
      bPrev.disabled = scene === 0; bNext.disabled = scene === scenes.length - 1;
      rejouerTraces();
    }
    curseur.addEventListener("input", function () {
      var c = scenes[scene].curseur; if (!c) return;
      if (anim) cancelAnimationFrame(anim);
      var min = c.min == null ? 0 : c.min, max = c.max == null ? 1 : c.max, v = min + (max - min) * Number(curseur.value) / 1000;
      c.maj(Math.max(min + (max - min) * 0.004, Math.min(max - (max - min) * 0.004, v)));
    });
    bouton.addEventListener("click", function () {
      var b = scenes[scene].bouton; if (!b) return;
      etatBouton = !etatBouton; bouton.textContent = etatBouton ? b.libelle2 : b.libelle; bouton.setAttribute("aria-pressed", String(etatBouton));
      b.action(etatBouton);
    });
    exo.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var e = scenes[scene].exo; if (!e) return;
      var v = champ.value.trim().replace(",", ".").replace(/\s/g, ""), m = v.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/);
      var x = m ? parseFloat(m[1]) / parseFloat(m[2]) : parseFloat(v);
      var ok = Math.abs(x - e.reponse) <= (e.tolerance || 0.0015);
      retour.textContent = ok ? e.ok : e.ko;
      retour.className = "fj-feedback " + (ok ? "ok" : "ko");
      if (ok && e.solution) {
        var fin = formules.querySelector(".fj-result");
        if (!fin) { fin = formules.appendChild(document.createElement("div")); fin.className = "fj-result"; formules.style.display = ""; }
        tex(fin, e.solution);
      }
    });
    bPrev.addEventListener("click", function () { aller(scene - 1); });
    bNext.addEventListener("click", function () { aller(scene + 1); });
    bRejouer.addEventListener("click", function () { aller(scene); });
    root.addEventListener("keydown", function (ev) {
      if (ev.target.tagName === "INPUT" || ev.target === svg3) return;
      if (ev.key === "ArrowRight" || ev.key === "PageDown") { ev.preventDefault(); aller(scene + 1); }
      if (ev.key === "ArrowLeft" || ev.key === "PageUp") { ev.preventDefault(); aller(scene - 1); }
    });
    if (calme) root.classList.add("fj-calme");
    aller(0);
    return F;
  }
  window.ABFig = {monter: monter};
})();
