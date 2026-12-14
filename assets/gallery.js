/* Screenshot viewer (a <dialog>) and the light/dark switch of the gallery. */
(function () {
  var sec = document.querySelector(".shots");
  if (!sec) return;
  var links = [].slice.call(sec.querySelectorAll("a.shot")), dlg = sec.querySelector("dialog");
  var img = dlg.querySelector(".lb-img"), count = dlg.querySelector(".lb-count"), i = 0, x0 = null;
  var segs = [].slice.call(sec.querySelectorAll(".seg button"));
  function mode() {
    if (sec.dataset.mode) return sec.dataset.mode;
    var t = document.documentElement.dataset.theme;
    return t || (matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
  }
  function mark() { segs.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.mode === mode())); }); }
  segs.forEach(function (b) { b.addEventListener("click", function () { sec.dataset.mode = b.dataset.mode; mark(); }); });
  document.addEventListener("themechange", mark);
  mark();
  function show(n) {
    i = (n + links.length) % links.length;
    var a = links[i].dataset;
    img.src = (mode() === "light" && a.light) || a.dark;
    img.alt = a.alt;
    count.textContent = (i + 1) + " / " + links.length;
  }
  links.forEach(function (a, n) {
    a.addEventListener("click", function (e) { e.preventDefault(); show(n); dlg.showModal(); });
  });
  dlg.querySelector(".lb-x").addEventListener("click", function () { dlg.close(); });
  dlg.querySelector(".lb-prev").addEventListener("click", function () { show(i - 1); });
  dlg.querySelector(".lb-next").addEventListener("click", function () { show(i + 1); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") show(i - 1);
    else if (e.key === "ArrowRight") show(i + 1);
  });
  img.addEventListener("pointerdown", function (e) { x0 = e.clientX; });
  img.addEventListener("pointerup", function (e) {
    if (x0 !== null && Math.abs(e.clientX - x0) > 50) show(i + (e.clientX < x0 ? 1 : -1));
    x0 = null;
  });
})();
