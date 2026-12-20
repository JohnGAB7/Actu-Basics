/* Light / dark switch shared by the Actu-Basics site and its Labs (same key, same origin): JG, 20/12/2026.
   The choice is kept in localStorage ("ab-theme"); without a choice, the system preference applies. */
(function () {
  var d = document.documentElement, K = "ab-theme";
  function systeme() { return window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"; }
  function actuel() { return d.getAttribute("data-theme") || systeme(); }
  function libelle(t) {
    var fr = (d.lang || "fr").slice(0, 2) === "fr";
    return t === "dark" ? (fr ? "Passer en mode clair" : "Switch to light mode") : (fr ? "Passer en mode sombre" : "Switch to dark mode");
  }
  function synchroniser() {
    var t = actuel();
    // Site header: official logo variant suited to the background (dark disc on a dark background).
    document.querySelectorAll(".site-header .brand img").forEach(function (img) {
      var src = img.getAttribute("src") || "";
      img.setAttribute("src", src.replace(/logo-(light|dark)(-en)?\.png/, "logo-" + (t === "dark" ? "dark" : "light") + "$2.png"));
    });
    document.querySelectorAll("[data-theme-toggle]").forEach(function (b) {
      b.setAttribute("aria-pressed", t === "dark" ? "true" : "false");
      b.setAttribute("aria-label", libelle(t));
      b.title = libelle(t);
    });
    document.dispatchEvent(new CustomEvent("ab-theme", { detail: t }));
  }
  function appliquer(t) {
    d.setAttribute("data-theme", t);
    try { localStorage.setItem(K, t); } catch (e) {}
    synchroniser();
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-theme-toggle]");
    if (b) appliquer(actuel() === "dark" ? "light" : "dark");
  });
  if (window.matchMedia) {
    var mq = matchMedia("(prefers-color-scheme: dark)");
    (mq.addEventListener ? mq.addEventListener.bind(mq, "change") : mq.addListener.bind(mq))(function () {
      var choix = null; try { choix = localStorage.getItem(K); } catch (e) {}
      if (!choix) { d.setAttribute("data-theme", systeme()); synchroniser(); }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", synchroniser); else synchroniser();
})();
