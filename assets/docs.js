/* Ryause Docs: shared helpers (no build step). */
(function () {
  var q = document.getElementById("docs-search");
  if (!q) return;
  q.addEventListener("input", function () {
    var needle = q.value.trim().toLowerCase();
    var anyVisible = false;
    document.querySelectorAll("[data-search]").forEach(function (el) {
      var hay = el.getAttribute("data-search").toLowerCase();
      var show = !needle || hay.indexOf(needle) !== -1;
      el.classList.toggle("hidden", !show);
      if (show) anyVisible = true;
    });
    var none = document.getElementById("no-results");
    if (none) none.classList.toggle("hidden", anyVisible);
    // Expand category sections that contain a match.
    document.querySelectorAll("section[data-search-section]").forEach(function (sec) {
      var has = !needle || sec.querySelector("[data-search]:not(.hidden)");
      sec.classList.toggle("hidden", !!needle && !has);
    });
    var count = document.getElementById("result-count");
    if (count) {
      var visible = document.querySelectorAll("[data-search]:not(.hidden)").length;
      count.textContent = needle ? visible + " result(s) for \"" + q.value.trim() + "\"" : "";
    }
  });
  q.addEventListener("keydown", function (e) {
    if (e.key === "Enter") e.preventDefault();
  });
})();
