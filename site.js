/* TallyBin site: small progressive enhancements. The site works without this file. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Media slots: show a real screenshot or loop only once it has loaded;
     until then (or if the file is missing) the CSS placeholder stays. */
  document.querySelectorAll(".media").forEach(function (fig) {
    fig.querySelectorAll("img.real").forEach(function (img) {
      var done = function () { if (img.naturalWidth) img.classList.add("is-ready"); else img.remove(); };
      if (img.complete) done(); else { img.addEventListener("load", done); img.addEventListener("error", function () { img.remove(); }); }
    });
    fig.querySelectorAll("video.real").forEach(function (video) {
    if (reduce) { video.remove(); return; } // the poster still (img.real-poster) shows instead
    var label = fig.getAttribute("data-label") || "animation";
    video.addEventListener("loadeddata", function () {
      video.classList.add("is-ready");
      var b = document.createElement("button");
      b.type = "button";
      b.className = "media-toggle";
      var setState = function () {
        var paused = video.paused;
        b.setAttribute("aria-label", (paused ? "Play " : "Pause ") + label);
        b.innerHTML = paused
          ? '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5v11l9-5.5z" fill="currentColor"/></svg>'
          : '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5h3v11H4zM9 2.5h3v11H9z" fill="currentColor"/></svg>';
      };
      b.addEventListener("click", function () { if (video.paused) video.play(); else video.pause(); setState(); });
      setState();
      video.closest(".device").appendChild(b);
      document.addEventListener("viewchange", setState);
    });
    // If every <source> fails, drop the element so the placeholder remains.
    var sources = video.querySelectorAll("source"), failed = 0;
    sources.forEach(function (s) { s.addEventListener("error", function () { if (++failed === sources.length) video.remove(); }); });
    });
  });

  /* iPhone or iPad: one choice changes every demo on the page. Nothing is saved. */
  var root = document.documentElement;
  var groups = document.querySelectorAll(".views");
  if (groups.length) {
    var small = window.matchMedia("(max-width: 46rem)");
    var mark = function () {
      var view = root.dataset.view || (small.matches ? "iphone" : "ipad");
      groups.forEach(function (group) {
        group.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.view === view)); });
      });
      document.dispatchEvent(new Event("viewchange"));
    };
    groups.forEach(function (group) {
      group.hidden = false;
      group.addEventListener("click", function (event) {
        var button = event.target.closest("button");
        if (!button) return;
        // Demos above this one can change height, so keep the switch where it was.
        var before = group.getBoundingClientRect().top;
        root.dataset.view = button.dataset.view;
        mark();
        window.scrollBy({ top: group.getBoundingClientRect().top - before, behavior: "instant" });
      });
    });
    small.addEventListener("change", mark);
    mark();
  }

  /* Pricing: monthly / yearly toggle. Without JS both prices show. */
  var plans = document.querySelector(".plans");
  var toggle = document.querySelector(".billing");
  if (plans && toggle) {
    toggle.hidden = false;
    var buttons = toggle.querySelectorAll("button");
    var set = function (mode) {
      plans.setAttribute("data-billing", mode);
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.value === mode)); });
    };
    buttons.forEach(function (b) { b.addEventListener("click", function () { set(b.value); }); });
    set("monthly");
  }
})();
