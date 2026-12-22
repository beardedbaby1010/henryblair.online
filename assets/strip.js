/* Arrows for the thumbnail strips. The strip scrolls natively, so this only
   adds a convenience: a click scrolls by one viewport of thumbnails, and the
   buttons disable themselves at each end. Nothing here is required for the
   strip to work. */
(function () {
  "use strict";
  function wire(strip) {
    var row = strip.querySelector(".striprow");
    var btns = strip.querySelectorAll(".stripbtn");
    if (!row || !btns.length) return;
    function sync() {
      var max = row.scrollWidth - row.clientWidth - 2;
      btns.forEach(function (b) {
        var d = Number(b.getAttribute("data-dir"));
        b.disabled = max <= 0 || (d < 0 ? row.scrollLeft <= 2 : row.scrollLeft >= max);
      });
    }
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        row.scrollBy({ left: Number(b.getAttribute("data-dir")) * Math.round(row.clientWidth * 0.9),
                       behavior: "smooth" });
      });
    });
    row.addEventListener("scroll", sync, { passive: true });
    window.addEventListener("resize", sync);
    sync();
  }
  function scan() { document.querySelectorAll(".strip").forEach(wire); }
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", scan);
  else scan();
})();
