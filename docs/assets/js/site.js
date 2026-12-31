/* Site général Actu-Basics (labs/tools/site_general.py, JG 30/12/2026).
   Menu, version légère (même clé « ab-leger » que les parcours, DEC-136), vignettes, dates de sortie
   (une vidéo programmée s'affiche « Sortie le … » puis passe en ligne d'elle-même), filtres et recherche. */
(function () {
  var d = document.documentElement;
  var fr = (d.lang || "fr").slice(0, 2) === "fr";
  var maintenant = Date.now();

  function leger() { return d.getAttribute("data-leger") === "1"; }

  function vignettes() {
    if (leger()) return;
    document.querySelectorAll("img[data-src]").forEach(function (img) {
      img.onerror = function () { img.remove(); };
      img.src = img.getAttribute("data-src");
      img.removeAttribute("data-src");
    });
  }

  function boutonsLeger() {
    document.querySelectorAll("[data-leger-toggle]").forEach(function (b) {
      b.setAttribute("aria-pressed", leger() ? "true" : "false");
    });
  }

  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-leger-toggle]");
    if (b) {
      var actif = !leger();
      if (actif) d.setAttribute("data-leger", "1"); else d.removeAttribute("data-leger");
      try { localStorage.setItem("ab-leger", actif ? "1" : "0"); } catch (e) {}
      boutonsLeger();
      vignettes();
      return;
    }
    var m = ev.target.closest && ev.target.closest(".menu-toggle");
    if (m) {
      var nav = document.querySelector(".nav-links");
      var ouvert = nav.classList.toggle("is-open");
      m.setAttribute("aria-expanded", ouvert ? "true" : "false");
    }
  });

  function quand(iso) {
    var t = Date.parse(iso);
    if (isNaN(t)) return "";
    var date = new Date(t);
    var jour = date.toLocaleDateString(fr ? "fr-FR" : "en-GB", { day: "numeric", month: "long", year: "numeric" });
    var heure = date.toLocaleTimeString(fr ? "fr-FR" : "en-GB", { hour: "2-digit", minute: "2-digit" });
    if (fr) {  // « 1er janvier », « 9 h », « 9 h 30 »
      jour = jour.replace(/^1 /, "1er ");
      heure = heure.replace(/^0/, "").replace(":", "\u00a0h\u00a0").replace(/\u00a000$/, "");
    }
    return { t: t, jour: jour, heure: heure };
  }

  function sorties() {
    var cle = fr ? "fr" : "en";
    document.querySelectorAll("[data-sortie]").forEach(function (el) {
      var q = quand(el.getAttribute("data-sortie"));
      if (!q) return;
      var avenir = q.t > maintenant;
      el.classList.toggle("a-venir", avenir);
      var etat = el.querySelector("[data-sortie-etat]");
      if (!etat) return;
      if (avenir && etat.hasAttribute("data-court")) {
        var dt = new Date(q.t);
        etat.textContent = " · " + dt.toLocaleDateString(fr ? "fr-FR" : "en-GB", { day: "2-digit", month: "2-digit" }) + " " + q.heure;
      } else if (avenir) etat.textContent = " " + etat.getAttribute("data-" + cle + "-avant") + " " + q.jour + (fr ? " à " : " at ") + q.heure;
      else etat.textContent = etat.getAttribute("data-" + cle + "-apres") ? etat.getAttribute("data-" + cle + "-apres") + " " + q.jour : "";
    });
    document.querySelectorAll("[data-compte-sorties]").forEach(function (el) {
      var n = parseInt(el.getAttribute("data-compte-sans-date") || "0", 10);
      (el.getAttribute("data-compte-sorties") || "").split(",").forEach(function (s) {
        if (s && Date.parse(s) <= maintenant) n++;
      });
      el.textContent = n;
      var nom = el.nextElementSibling;  // « 1 vidéo », « 2 vidéos »
      if (nom && nom.hasAttribute("data-un")) nom.textContent = nom.getAttribute((fr ? n < 2 : n === 1) ? "data-un" : "data-plusieurs");
    });
    document.querySelectorAll("[data-dernieres]").forEach(function (g) {
      var max = parseInt(g.getAttribute("data-dernieres"), 10) - (window.innerWidth < 600 ? 2 : 0), vus = 0, prochaine = null;
      g.querySelectorAll(".vc").forEach(function (c) {
        if (c.classList.contains("a-venir")) {
          c.hidden = true;
          prochaine = c;  // cartes triées de la plus récente à la plus ancienne : la dernière vue est la plus proche
        } else {
          vus++;
          c.hidden = vus > max;
        }
      });
      g.classList.add("pret");
      var p = g.parentNode.querySelector("[data-prochaine]");
      if (p && prochaine) {
        var q = quand(prochaine.getAttribute("data-sortie"));
        var titre = prochaine.querySelector("h3 a");
        p.textContent = (fr ? "Prochaine vidéo : " : "Next video: ") + (titre ? titre.textContent : "") + (fr ? ", le " : ", on ") + q.jour + (fr ? " à " : " at ") + q.heure + ".";
        p.hidden = false;
      }
    });
  }

  function filtresVideos() {
    var puces = document.querySelectorAll("[data-filtre-lab]");
    if (!puces.length) return;
    function choisir(lab) {
      puces.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-filtre-lab") === lab ? "true" : "false"); });
      document.querySelectorAll(".vg").forEach(function (s) { s.hidden = !!lab && s.getAttribute("data-lab") !== lab; });
    }
    puces.forEach(function (b) { b.addEventListener("click", function () { choisir(b.getAttribute("data-filtre-lab")); }); });
    var h = location.hash.slice(1);
    if (h && document.querySelector('.vg[data-lab="' + h + '"]')) choisir(h);
  }

  function bibliotheque() {
    var champ = document.querySelector("[data-recherche]");
    if (!champ) return;
    var lab = document.querySelector('[data-filtre-select="lab"]'), type = document.querySelector('[data-filtre-select="type"]');
    var cartes = document.querySelectorAll(".bib"), res = document.querySelector("[data-resultat]"), vide = document.querySelector("[data-vide]");
    function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
    function filtrer() {
      var mots = norm(champ.value).split(/\s+/).filter(Boolean), n = 0;
      cartes.forEach(function (c) {
        var texte = norm(c.getAttribute("data-texte") + " " + c.textContent);
        var ok = mots.every(function (m) { return texte.indexOf(m) >= 0; })
          && (!lab.value || c.getAttribute("data-lab") === lab.value)
          && (!type.value || (" " + c.getAttribute("data-types") + " ").indexOf(" " + type.value + " ") >= 0);
        c.hidden = !ok;
        if (ok) n++;
      });
      res.textContent = n + " module" + (n > 1 ? "s" : "");
      vide.hidden = n > 0;
    }
    [champ, lab, type].forEach(function (el) { el.addEventListener("input", filtrer); });
    var q = new URLSearchParams(location.search).get("q");
    if (q) champ.value = q;
    filtrer();
  }

  function demarrer() {
    boutonsLeger();
    vignettes();
    sorties();
    filtresVideos();
    bibliotheque();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", demarrer); else demarrer();
})();
