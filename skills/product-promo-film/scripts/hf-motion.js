/* Shared anime.js motion layer for a HyperFrames film.
 * hfMotion(sceneId, opts) adds, inside one scene:
 *   - an LED wall behind the content that ripples out from a point when the scene starts
 *   - an optional red shockwave ring
 *   - a letter cascade on heading text
 * HyperFrames seeks anime.js with ROOT time, so each scene's timeline is wrapped
 * with that scene's start offset (read from its host's data-start).
 */
(function () {
  var style = document.createElement("style");
  style.textContent =
    ".hfm-wall{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;z-index:0}" +
    ".hfm-led{position:absolute;width:34px;height:10px;border-radius:3px;background:#e8231a;opacity:0.05}" +
    ".hfm-shock{position:absolute;width:260px;height:260px;border-radius:50%;border:6px solid #ff3b30;opacity:0;pointer-events:none;" +
    "box-shadow:0 0 60px rgba(232,35,26,0.8),inset 0 0 40px rgba(232,35,26,0.5);z-index:50}" +
    ".hfm-ch{display:inline-block;opacity:0;transform:translateY(0.7em) rotate(14deg)}";
  document.head.appendChild(style);

  function splitChars(el) {
    var out = [];
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      var txt = n.nodeValue;
      if (!txt || !txt.trim()) return;
      var frag = document.createElement("span");
      frag.style.display = "inline";
      // keep words together so lines never break inside a word
      txt.split(/(\s+)/).forEach(function (part) {
        if (!part) return;
        if (/^\s+$/.test(part)) { var sp = document.createElement("span"); sp.style.display = "inline-block"; sp.style.width = "0.28em"; frag.appendChild(sp); return; }
        var word = document.createElement("span");
        word.style.display = "inline-block";
        word.style.whiteSpace = "nowrap";
        Array.from(part).forEach(function (c) {
          var s = document.createElement("span");
          s.className = "hfm-ch";
          s.textContent = c;
          word.appendChild(s);
          out.push(s);
        });
        frag.appendChild(word);
      });
      n.parentNode.replaceChild(frag, n);
    });
    return out;
  }

  window.hfMotion = function (sceneId, opts) {
    opts = opts || {};
    var A = window.anime;
    var roots = document.querySelectorAll('[data-composition-id="' + sceneId + '"]:not([data-composition-src])');
    var root = roots[roots.length - 1];
    if (!root) return;
    var host = root.hasAttribute("data-start") ? root : (root.parentElement && root.parentElement.closest("[data-start]"));
    var offsetMs = host ? (parseFloat(host.getAttribute("data-start")) || 0) * 1000 : 0;
    var tl = A.createTimeline({ autoplay: false, defaults: { ease: "outQuad" } });
    var fx = opts.from || [960, 540];

    if (opts.wall !== false) {
      var wall = document.createElement("div");
      wall.className = "hfm-wall";
      wall.setAttribute("data-layout-ignore", "");
      var cols = 36, rows = 26;
      for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
        var d = document.createElement("i");
        d.className = "hfm-led";
        d.style.left = (c * 54 - 6) + "px";
        d.style.top = (r * 42 + 6) + "px";
        wall.appendChild(d);
      }
      root.insertBefore(wall, root.firstChild);
      var fromIdx = Math.round(fx[1] / 42) * cols + Math.round(fx[0] / 54);
      tl.add(wall.querySelectorAll(".hfm-led"), {
        opacity: [{ from: 0.05, to: opts.wallPeak || 0.55, duration: 110 }, { to: opts.wallRest || 0.05, duration: 420 }],
        scaleX: [{ from: 1, to: 1.5, duration: 110 }, { to: 1, duration: 420 }],
        delay: A.stagger(opts.wallStagger || 9, { grid: [cols, rows], from: Math.min(cols * rows - 1, Math.max(0, fromIdx)) }),
      }, opts.wallAt || 0);
    }

    if (opts.shockAt != null) {
      var ring = document.createElement("div");
      ring.className = "hfm-shock";
      ring.setAttribute("data-layout-ignore", "");
      ring.style.left = (fx[0] - 130) + "px";
      ring.style.top = (fx[1] - 130) + "px";
      root.appendChild(ring);
      tl.add(ring, {
        scale: { from: 0.5, to: 9, duration: 650, ease: "outExpo" },
        opacity: [{ from: 0, to: 1, duration: 60 }, { to: 0, duration: 580 }],
      }, opts.shockAt);
    }

    (opts.split || []).forEach(function (item) {
      var sel = typeof item === "string" ? item : item.sel;
      var at = typeof item === "string" ? (opts.splitAt || 150) : item.at;
      var el = root.querySelector(sel);
      if (!el) return;
      var chars = splitChars(el);
      if (!chars.length) return;
      tl.add(chars, {
        y: { from: "0.7em", to: 0, duration: 420, ease: "outExpo" },
        rotate: { from: 14, to: 0, duration: 420, ease: "outExpo" },
        opacity: { from: 0, to: 1, duration: 180 },
        delay: A.stagger(item.stagger || 18),
      }, at);
    });

    if (typeof opts.extra === "function") opts.extra(tl, A, root);

    window.__hfAnime = window.__hfAnime || [];
    window.__hfAnime.push({
      seek: function (t) { tl.seek(Math.max(0, t - offsetMs)); },
      pause: function () { tl.pause(); },
      play: function () {},
    });
    return tl;
  };
})();
