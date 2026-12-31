// Pages de navigation (accueil, domaines, modules) : progression lue dans ce navigateur et bouton « Reprendre ».
// Le plan (ordre conseillé, nombre d'étapes par séance) est intégré à la page par tools/construire.py.
// YouTube thumbnails: shown straight away, as before the Labs, so a video looks like a video (JG, 24/12/2026).
// Only the image comes from YouTube (i.ytimg.com, no cookie); the player itself still loads on click.
// A missing thumbnail (private or scheduled video) comes back as a 120 px placeholder: the plain card stays then.
(function () {
  "use strict";
  // Light mode (DEC-136): no thumbnail, the plain card stays; the video still plays on click.
  var leger = document.documentElement.getAttribute("data-leger") === "1";
  document.querySelectorAll("img[data-yt-thumb]").forEach(function (img) {
    if (leger) { img.remove(); return; }
    var id = img.getAttribute("data-yt-thumb");
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) { img.remove(); return; }
    var tailles = img.hasAttribute("data-yt-small") ? ["mqdefault"] : ["maxresdefault", "hqdefault"];
    var essai = function () {
      if (!tailles.length) { img.remove(); return; }
      img.src = "https://i.ytimg.com/vi/" + id + "/" + tailles.shift() + ".jpg";
    };
    img.addEventListener("load", function () {
      if (img.naturalWidth <= 120) { essai(); return; }
      var porteur = img.closest(".video-play, .sea");
      if (porteur) porteur.classList.add("has-thumb");
    });
    img.addEventListener("error", essai);
    essai();
  });
})();

(function () {
  "use strict";
  var EN = document.documentElement.lang === "en";
  var tr = function (fr, en) { return EN ? en : fr; };
  var plan = [];
  try { plan = JSON.parse(document.getElementById("plan").textContent); } catch (e) { return; }
  var faites = function (sid) {
    try {
      var v = JSON.parse(localStorage.getItem("parcours:" + sid + ":etapes") || "{}");
      return Object.keys(v).filter(function (k) { return v[k] === true; }).length;
    } catch (e) { return 0; }
  };

  // Scheduled YouTube videos stay private until their release time: show the date instead of a dead link.
  document.querySelectorAll("[data-sortie]").forEach(function (a) {
    var sortie = new Date(a.getAttribute("data-sortie"));
    if (!(Date.now() < sortie.getTime())) return;
    var jour = sortie.toLocaleDateString(EN ? "en-GB" : "fr-FR", { day: "numeric", month: "long", year: "numeric" }).replace(EN ? /$^/ : /^1 /, "1er ");
    var etat = a.querySelector("[data-sortie-etat]");
    if (etat) {
      etat.textContent = (etat.getAttribute("data-sortie-prefixe") || tr("En ligne le", "Online on")) + " " + jour;
      etat.classList.remove("play");
      etat.classList.add("pill");
    }
    if (a.tagName === "BUTTON") a.disabled = true;
    a.removeAttribute("href");
    a.setAttribute("aria-disabled", "true");
    a.classList.add("a-venir");
  });

  // Featured video: nothing is loaded from YouTube until the click (privacy-enhanced mode, no cookie before that).
  document.querySelectorAll("button[data-yt]").forEach(function (b) {
    b.addEventListener("click", function () {
      if (b.disabled || !/^[A-Za-z0-9_-]{11}$/.test(b.getAttribute("data-yt"))) return;
      var f = document.createElement("iframe");
      f.className = "video-frame home-video-card";
      f.title = b.getAttribute("data-yt-titre") || "";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      f.referrerPolicy = "strict-origin-when-cross-origin";
      f.src = "https://www.youtube-nocookie.com/embed/" + b.getAttribute("data-yt") + "?autoplay=1&rel=0";
      b.replaceWith(f);
    });
  });

  function afficher() {
    var etat = plan.map(function (p) { return { p: p, f: Math.min(faites(p.s), p.n) }; });
    var somme = function (filtre) {
      var f = 0, n = 0;
      etat.forEach(function (x) { if (filtre(x.p)) { f += x.f; n += x.p.n; } });
      return n ? f / n : 0;
    };
    var barre = function (el, r) {
      var i = el.querySelector(".barre i"); if (i) i.style.width = Math.round(r * 100) + "%";
      el.classList.toggle("commence", r > 0); el.classList.toggle("fini", r >= 1);
    };
    document.querySelectorAll("[data-domaine]").forEach(function (el) { barre(el, somme(function (p) { return p.d === el.dataset.domaine; })); });
    document.querySelectorAll("[data-module]").forEach(function (el) { barre(el, somme(function (p) { return p.m === el.dataset.module; })); });
    document.querySelectorAll("[data-seance]").forEach(function (el) {
      var r = somme(function (p) { return p.s === el.dataset.seance; });
      barre(el, r);
      var t = el.querySelector("[data-etat]");
      if (t) t.textContent = r >= 1 ? tr("Terminée ✓", "Finished ✓") : r > 0 ? tr("Continuer →", "Continue →") : tr("Commencer →", "Start →");
    });
    var cta = document.querySelector("[data-reprendre]");
    if (cta && etat.length) {
      var commence = etat.some(function (x) { return x.f > 0; });
      var suite = etat.filter(function (x) { return x.f < x.p.n; })[0];
      var base = BASE + (EN ? "en/" : "");
      if (suite) {
        cta.href = base + suite.p.s + "/index.html";
        cta.textContent = (commence ? tr("Reprendre la séance", "Resume session") : tr("Commencer la première séance", "Start first session")) + " →";
      } else {
        cta.textContent = tr("Tout est terminé. Revoir le parcours →", "All done. Review the path →");
      }
    }
  }
  var BASE = (document.currentScript && document.currentScript.dataset.base) || "";
  afficher();
  // Progression arrivée du compte (compte.js) : on met à jour les barres.
  document.addEventListener("parcours:remote", afficher);
  addEventListener("pageshow", afficher);

  // Menu mobile : se ferme avec Échap ou un clic à l'extérieur.
  var menu = document.querySelector(".nav-menu");
  if (menu) {
    var summary = menu.querySelector("summary");
    var synchroniserEtat = function () { summary.setAttribute("aria-expanded", menu.open ? "true" : "false"); };
    synchroniserEtat();
    menu.addEventListener("toggle", synchroniserEtat);
    document.addEventListener("click", function (ev) {
      if (menu.open && !menu.contains(ev.target)) menu.open = false;
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && menu.open) {
        menu.open = false;
        summary.focus();
      }
    });
  }
})();

// Smarter header and homepage (JG, 24/12/2026: « la barre de menu peut être plus intelligente »).
// 1. Domain links that do not fit move into a « Plus ▾ » menu instead of being cut off.
// 2. On the homepage, a domain link opens and scrolls to that domain of the list, and the link of the
//    domain being read is lit while scrolling.
// 3. Domains of the list fold; the learner's current domain opens by itself; one button folds or unfolds all.
(function () {
  "use strict";
  document.querySelectorAll(".nav-links").forEach(function (nav) {
    var plus = nav.nextElementSibling;
    if (!plus || !plus.classList.contains("nav-more")) return;
    var feuille = plus.querySelector(".nav-more-sheet");
    var liens = Array.prototype.slice.call(nav.querySelectorAll("a"));
    var repartir = function () {
      liens.forEach(function (a) { nav.appendChild(a); });
      plus.hidden = true;
      plus.open = false;
      if (getComputedStyle(nav).display === "none") return;
      if (nav.scrollWidth <= nav.clientWidth + 1) return;
      plus.hidden = false;
      // Move links from the end until the rest fits; the current domain stays visible when possible.
      for (var i = liens.length - 1; i >= 0 && nav.scrollWidth > nav.clientWidth + 1; i--) {
        if (liens[i].getAttribute("aria-current") === "page" && i > 0) continue;
        feuille.insertBefore(liens[i], feuille.firstChild);
      }
    };
    var attente;
    addEventListener("resize", function () { clearTimeout(attente); attente = setTimeout(repartir, 120); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(repartir);
    repartir();
    document.addEventListener("click", function (ev) { if (plus.open && !plus.contains(ev.target)) plus.open = false; });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && plus.open) { plus.open = false; plus.querySelector("summary").focus(); } });
  });

  var domaines = Array.prototype.slice.call(document.querySelectorAll("details.pl-dom"));
  if (!domaines.length) return;

  // Open the domain where the learner stands (first session started and not finished), after progress is drawn.
  var ouvrirCourant = function () {
    var ligne = document.querySelector(".pl-row.commence:not(.fini)");
    if (ligne) { var d = ligne.closest("details.pl-dom"); if (d) d.open = true; }
  };
  setTimeout(ouvrirCourant, 0);
  document.addEventListener("parcours:remote", ouvrirCourant);

  var bouton = document.querySelector(".pl-all");
  var majBouton = function () {
    if (!bouton) return;
    var tous = domaines.every(function (d) { return d.open; });
    bouton.textContent = tous ? bouton.dataset.fermer : bouton.dataset.ouvrir;
    bouton.setAttribute("aria-pressed", tous ? "true" : "false");
  };
  domaines.forEach(function (d) { d.addEventListener("toggle", majBouton); });
  if (bouton) bouton.addEventListener("click", function () {
    var ouvrir = !domaines.every(function (d) { return d.open; });
    domaines.forEach(function (d) { d.open = ouvrir; });
    majBouton();
  });
  majBouton();

  // Header links lead to the domain inside this page.
  var parId = {};
  domaines.forEach(function (d) { parId[d.dataset.dom] = d; });
  var liensNav = Array.prototype.slice.call(document.querySelectorAll(".nav-links a, .nav-more-sheet a, .nav-sheet a"));
  liensNav.forEach(function (a) {
    var m = /(?:^|\/)([^\/]+)\/index\.html$/.exec(a.getAttribute("href") || "");
    var d = m && parId[m[1]];
    if (!d) return;
    a.dataset.dom = m[1];
    a.addEventListener("click", function (ev) {
      ev.preventDefault();
      d.open = true;
      d.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
      if (history.replaceState) history.replaceState(null, "", "#dom-" + d.dataset.dom);
      var menu = a.closest("details"); if (menu) menu.open = false;
    });
  });
  if (location.hash && /^#dom-/.test(location.hash)) {
    var cible = document.getElementById(location.hash.slice(1));
    if (cible && cible.tagName === "DETAILS") cible.open = true;
  }
  if ("IntersectionObserver" in window) {
    var allumer = function (id) {
      liensNav.forEach(function (a) { a.classList.toggle("ici", a.dataset.dom === id); });
    };
    var obs = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (x) { if (x.isIntersecting) allumer(x.target.dataset.dom); });
    }, { rootMargin: "-30% 0px -60% 0px" });
    domaines.forEach(function (d) { obs.observe(d); });
  }
})();
