/* Theme switch, download button by system, "/" for search. Self-hosted, no requests. */
(function () {
  var d = document.documentElement;
  function mark() {
    var cur = d.dataset.theme || "auto";
    document.querySelectorAll("[data-theme-set]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.themeSet === cur));
    });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-theme-set]");
    if (!b) return;
    var v = b.dataset.themeSet;
    try { if (v === "auto") localStorage.removeItem("theme"); else localStorage.setItem("theme", v); } catch (_) {}
    d.classList.add("no-tr");
    if (v === "auto") delete d.dataset.theme; else d.dataset.theme = v;
    mark();
    void d.offsetWidth;
    requestAnimationFrame(function () { d.classList.remove("no-tr"); });
    document.dispatchEvent(new Event("themechange"));
  });
  mark();

  var ua = navigator.userAgent || "";
  var pl = (navigator.userAgentData && navigator.userAgentData.platform) || "";
  var os = "other";
  if (!/Android|iPhone|iPad|iPod|CrOS/i.test(ua + " " + pl)) {
    if (/^Windows/i.test(pl) || (!pl && /Windows/.test(ua))) os = "win";
    else if (/^Linux/i.test(pl) || (!pl && /Linux/.test(ua))) os = "linux";
    else if (/^mac/i.test(pl) || (!pl && /Macintosh/.test(ua) && !(navigator.maxTouchPoints > 1))) os = "mac";
  }
  document.querySelectorAll(".dl").forEach(function (el) {
    var row = el.querySelector(".dl-row");
    el.dataset.os = os === "mac" && !el.querySelector(".dl-mac") ? "other" : os;
    var x = row && (os === "linux" ? row.querySelector(".dl-linux, .dl-nolinux") : os === "mac" && row.querySelector(".dl-mac"));
    if (x) row.insertBefore(x, row.firstChild);
  });

  document.addEventListener("click", function (e) {
    document.querySelectorAll(".langmenu[open]").forEach(function (m) { if (!m.contains(e.target)) m.open = false; });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") document.querySelectorAll(".langmenu[open]").forEach(function (m) { m.open = false; });
    if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target, q = document.getElementById("q");
    if (!q || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable) return;
    e.preventDefault();
    q.focus();
    q.select();
  });
})();
