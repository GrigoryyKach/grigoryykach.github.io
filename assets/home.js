/* Search and tag filters on the home page. The state lives in the URL: ?q=...&tag=a,b */
(function () {
  var form = document.querySelector(".search"), grid = document.getElementById("grid");
  var q = document.getElementById("q");
  if (!form || !grid || !q) return;
  var cells = [].slice.call(grid.children), chips = [].slice.call(document.querySelectorAll(".chip[data-tag]"));
  var status = document.querySelector(".status"), empty = document.querySelector(".empty");
  var known = chips.map(function (c) { return c.dataset.tag; }).filter(Boolean), tags = [];
  var d = form.dataset;
  function norm(s) { return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function apply(user) {
    var words = norm(q.value).split(/\s+/).filter(Boolean), n = 0;
    cells.forEach(function (c) {
      var ct = c.dataset.tags.split(" "), s = c.dataset.s;
      var ok = tags.every(function (t) { return ct.indexOf(t) > -1; }) && words.every(function (w) { return s.indexOf(w) > -1; });
      c.hidden = !ok;
      if (ok) n++;
    });
    chips.forEach(function (c) {
      c.setAttribute("aria-pressed", String(c.dataset.tag ? tags.indexOf(c.dataset.tag) > -1 : !tags.length));
    });
    if (user || tags.length || q.value.trim()) status.textContent = d.count.replace("{n}", n).replace("{total}", d.total);
    empty.hidden = n > 0;
    if (!n) empty.firstElementChild.textContent = q.value.trim() ? d.empty.replace("{q}", q.value.trim()) : d.emptyTags;
    var qs = [];
    if (q.value.trim()) qs.push("q=" + encodeURIComponent(q.value.trim()));
    if (tags.length) qs.push("tag=" + tags.join(","));
    history.replaceState(null, "", location.pathname + (qs.length ? "?" + qs.join("&") : "") + location.hash);
    if (user) { grid.classList.remove("fx"); void grid.offsetWidth; grid.classList.add("fx"); }
  }
  var p = new URLSearchParams(location.search);
  q.value = p.get("q") || "";
  tags = (p.get("tag") || "").split(",").filter(function (t) { return known.indexOf(t) > -1; });
  q.addEventListener("input", function () { apply(true); });
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  document.addEventListener("click", function (e) {
    var c = e.target.closest && e.target.closest(".chip[data-tag]");
    if (c) {
      var t = c.dataset.tag;
      if (!t) tags = [];
      else if (tags.indexOf(t) > -1) tags.splice(tags.indexOf(t), 1);
      else tags.push(t);
      apply(true);
    } else if (e.target.closest && e.target.closest("[data-reset]")) {
      tags = []; q.value = ""; apply(true); q.focus();
    }
  });
  apply(false);
  if (matchMedia("(hover: hover) and (pointer: fine)").matches && !location.hash) q.focus({ preventScroll: true });
})();
