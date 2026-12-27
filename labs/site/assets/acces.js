/* Access for every connection (DEC-136, JG, 27/12/2026): the full quality stays the normal version; a light mode is added.
 * - The « Léger / Lite » button in the header turns it on or off (localStorage "ab-leger", shared by the whole site).
 * - When the browser reports a slow connection or the data-saver setting, a banner suggests it; nothing changes by itself.
 * - Light mode: system fonts instead of web fonts, no YouTube thumbnails, animations start without the automatic sweep.
 * - Offline: a service worker keeps the pages and files already opened, so a lesson can be read again without a connection.
 */
(function () {
  "use strict";
  var d = document.documentElement, K = "ab-leger", fr = (d.lang || "fr").slice(0, 2) === "fr";
  var script = document.currentScript, base = (script && script.getAttribute("data-base")) || "";
  var lire = function () { try { return localStorage.getItem(K); } catch (e) { return null; } };
  var ecrire = function (v) { try { localStorage.setItem(K, v); } catch (e) { /* private mode */ } };
  var actif = function () { return d.getAttribute("data-leger") === "1"; };

  function synchroniser() {
    document.querySelectorAll("[data-leger-toggle]").forEach(function (b) {
      b.setAttribute("aria-pressed", actif() ? "true" : "false");
      b.title = actif() ? (fr ? "Mode léger activé : revenir à la qualité complète" : "Light mode on: back to full quality")
                        : (fr ? "Mode léger pour les connexions lentes" : "Light mode for slow connections");
      b.setAttribute("aria-label", b.title);
    });
  }
  function appliquer(oui) {
    ecrire(oui ? "1" : "0");
    // Fonts and thumbnails are chosen when the page loads: reload so that the page really becomes lighter (or complete again).
    location.reload();
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-leger-toggle]");
    if (b) appliquer(!actif());
  });

  // Suggestion on a slow connection, only when the reader has not chosen yet.
  function proposer() {
    var c = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
    if (!c || lire() !== null || actif()) return;
    if (!(c.saveData || /(^|-)2g$|^3g$/.test(c.effectiveType || ""))) return;
    var bandeau = document.createElement("div");
    bandeau.className = "leger-bandeau";
    bandeau.setAttribute("role", "region");
    bandeau.setAttribute("aria-label", fr ? "Connexion lente" : "Slow connection");
    bandeau.innerHTML = "<p>" + (fr ? "Ta connexion semble lente. Le mode léger charge les pages plus vite, sans changer les leçons."
      : "Your connection seems slow. Light mode loads pages faster, with the same lessons.") + "</p>";
    var oui = document.createElement("button"), non = document.createElement("button");
    oui.type = non.type = "button"; oui.className = "leger-oui"; non.className = "leger-non";
    oui.textContent = fr ? "Passer en mode léger" : "Switch to light mode";
    non.textContent = fr ? "Garder la qualité complète" : "Keep full quality";
    oui.addEventListener("click", function () { appliquer(true); });
    non.addEventListener("click", function () { ecrire("0"); bandeau.remove(); });
    bandeau.appendChild(oui); bandeau.appendChild(non);
    document.body.appendChild(bandeau);
  }

  // Offline reading of the pages already opened (the service worker sits at the root of the path).
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    window.addEventListener("load", function () { navigator.serviceWorker.register(base + "sw.js").catch(function () { /* optional */ }); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { synchroniser(); proposer(); });
  else { synchroniser(); proposer(); }
})();
