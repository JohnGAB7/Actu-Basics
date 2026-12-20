/* Light / dark mode shared by the whole Actu-Basics site and its paths (JG, 20/12/2026).
   The choice is kept in localStorage « ab-theme »; without a choice, the system setting applies. */
(function () {
  var KEY = "ab-theme", root = document.documentElement;
  function systeme() { return window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"; }
  function actuel() { return root.getAttribute("data-theme") || systeme(); }
  try { var t = localStorage.getItem(KEY); if (t === "light" || t === "dark") root.setAttribute("data-theme", t); } catch (e) {}
  function brancher() {
    document.querySelectorAll("[data-theme-toggle]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(actuel() === "dark"));
      b.addEventListener("click", function () {
        var t = actuel() === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", t);
        try { localStorage.setItem(KEY, t); } catch (e) {}
        document.querySelectorAll("[data-theme-toggle]").forEach(function (x) { x.setAttribute("aria-pressed", String(t === "dark")); });
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", brancher); else brancher();
})();
