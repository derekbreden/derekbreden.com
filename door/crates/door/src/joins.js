/* Appends a whisper-light, infinitely scrollable trail of truce.net Join presses past the
   bottom of a page, fed same-origin from this site's own door server (/-/joins and
   /-/joins/stream). Never runs on locked viewports, embeds, print views, or pure text pages. */
(function (w, d) {
  "use strict";
  if (w.__doorJoins || w.top !== w || w.location.protocol === "file:") return;
  if (!w.fetch || !w.IntersectionObserver || !d.createElement) return;

  var host = (w.location.hostname || "").toLowerCase();
  var path = w.location.pathname || "/";
  var skip = [
    /^\/abrleth(\/|$)/,
    /^\/words(\/|$)/,
    /^\/grail(\/|$)/,
    /^\/arrivals(\/|$)/,
    /^\/joins(\/|$)/,
    /^\/-\//,
    /^\/solo(\/|$)/,
    /^\/subway-3d(\/|$)/,
    /^\/shuffler-physics(\/|$)/,
    /^\/demo-report(\.html)?$/
  ];
  for (var i = 0; i < skip.length; i++) {
    if (skip[i].test(path)) return;
  }
  if (
    (host === "howmuchshouldichargefor.com" || host === "howmuchshouldichargefor.derekbreden.com") &&
    path !== "/" &&
    path !== "/index.html"
  ) {
    return;
  }

  function formatPlace(j) {
    if (j.app) return "In the " + j.app;
    return j.place || "Place not known";
  }

  function formatTime(iso) {
    if (!iso) return { text: "", title: "" };
    var dt = new Date(iso);
    if (isNaN(dt.getTime())) return { text: "", title: "" };
    var opts = { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" };
    if (dt.getFullYear() !== new Date().getFullYear()) opts.year = "numeric";
    return {
      text: dt.toLocaleString(undefined, opts),
      title: dt.toLocaleString(undefined, { dateStyle: "full", timeStyle: "short" })
    };
  }

  function mount() {
    if (w.__doorJoins || d.querySelector("[data-door-joins]")) return;
    var bodyStyle = w.getComputedStyle ? w.getComputedStyle(d.body) : null;
    var htmlStyle = w.getComputedStyle ? w.getComputedStyle(d.documentElement) : null;
    if (
      (bodyStyle && (bodyStyle.overflow === "hidden" || bodyStyle.overflowY === "hidden")) ||
      (htmlStyle && (htmlStyle.overflow === "hidden" || htmlStyle.overflowY === "hidden"))
    ) {
      return;
    }
    w.__doorJoins = 1;

    var guard = d.createElement("style");
    guard.textContent =
      "@media print{[data-door-joins]{display:none!important}}" +
      "body:has(#solo:target) [data-door-joins]{display:none!important}";
    (d.head || d.documentElement).appendChild(guard);

    var hostEl = d.createElement("aside");
    hostEl.setAttribute("data-door-joins", "");
    hostEl.setAttribute("aria-label", "Recent Truce joins");
    hostEl.style.display = "block";
    hostEl.style.width = "100%";
    hostEl.style.color = "inherit";

    var container = d.querySelector("main > .collection") || d.body;
    container.appendChild(hostEl);

    var root = hostEl.attachShadow ? hostEl.attachShadow({ mode: "open" }) : hostEl;
    var style = d.createElement("style");
    style.textContent =
      ":host{display:block;color:inherit;margin:36px auto 0;padding:24px 16px 40px;max-width:760px;" +
      "border-top:1px solid color-mix(in srgb,currentColor 14%,transparent);" +
      "font:400 12px/1.85 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;text-align:center}" +
      ".rows{display:flex;flex-direction:column;gap:2px}" +
      ".row{display:flex;justify-content:center;flex-wrap:wrap;gap:0 6px;opacity:.34;" +
      "transition:opacity .18s ease;font-variant-numeric:tabular-nums}" +
      ".row:hover{opacity:.82}" +
      ".sep{opacity:.55}" +
      ".foot{margin-top:16px;font-size:11px;opacity:.3;display:flex;justify-content:center;flex-wrap:wrap;gap:4px 12px}" +
      ".foot a{color:inherit;text-decoration:none;border-bottom:1px solid transparent}" +
      ".foot a:hover{opacity:1;border-bottom-color:currentColor}" +
      ".sentinel{height:1px}";
    root.appendChild(style);

    var list = d.createElement("div");
    list.className = "rows";
    root.appendChild(list);

    var sentinel = d.createElement("div");
    sentinel.className = "sentinel";
    root.appendChild(sentinel);

    var foot = d.createElement("div");
    foot.className = "foot";
    foot.hidden = true;
    root.appendChild(foot);

    var ids = Object.create(null);
    var nextBefore = null;
    var finished = false;
    var loading = false;
    var started = false;
    var stream = null;
    var hasGeo = false;

    function makeRow(j) {
      var row = d.createElement("div");
      row.className = "row";
      var p = d.createElement("span");
      p.textContent = formatPlace(j);
      var sep = d.createElement("span");
      sep.className = "sep";
      sep.textContent = "\u00b7";
      var t = d.createElement("time");
      var tf = formatTime(j.create_date);
      if (j.create_date) t.dateTime = j.create_date;
      if (tf.title) t.title = tf.title;
      t.textContent = tf.text;
      row.appendChild(p);
      row.appendChild(sep);
      row.appendChild(t);
      return row;
    }

    function ensureFoot(attr, attrUrl) {
      if (!foot.hidden) return;
      foot.hidden = false;
      var links = [
        ["truce.net/joins", "https://truce.net/joins"],
        ["derekbreden.com/joins", "https://derekbreden.com/joins/"]
      ];
      if (hasGeo && attr) {
        links.push([attr, attrUrl || "https://db-ip.com"]);
      }
      for (var k = 0; k < links.length; k++) {
        var a = d.createElement("a");
        a.href = links[k][1];
        a.textContent = links[k][0];
        a.rel = "noopener";
        foot.appendChild(a);
      }
    }

    function loadMore() {
      if (loading || finished) return;
      loading = true;
      var q = nextBefore ? "/-/joins?limit=30&before=" + encodeURIComponent(nextBefore) : "/-/joins?limit=20";
      w.fetch(q, { credentials: "omit" })
        .then(function (r) {
          if (!r.ok) throw new Error("status " + r.status);
          return r.json();
        })
        .then(function (data) {
          var items = data && Array.isArray(data.joins) ? data.joins : [];
          for (var k = 0; k < items.length; k++) {
            var j = items[k];
            if (!j || ids[j.id]) continue;
            ids[j.id] = 1;
            if (j.place) hasGeo = true;
            list.appendChild(makeRow(j));
          }
          if (data && data.next_before) nextBefore = data.next_before;
          if (!data || !data.has_more || !items.length) finished = true;
          if (items.length) ensureFoot(data.attribution, data.attribution_url);
          loading = false;
        })
        .catch(function () {
          loading = false;
          finished = true;
        });
    }

    function openStream() {
      if (stream || !w.EventSource) return;
      try {
        stream = new w.EventSource("/-/joins/stream");
        stream.addEventListener("join", function (ev) {
          try {
            var j = JSON.parse(ev.data);
            if (!j || ids[j.id]) return;
            ids[j.id] = 1;
            if (j.place) hasGeo = true;
            list.insertBefore(makeRow(j), list.firstChild);
            ensureFoot("IP Geolocation by DB-IP", "https://db-ip.com");
          } catch (_) {}
        });
      } catch (_) {}
    }

    var io = new w.IntersectionObserver(
      function (entries) {
        for (var k = 0; k < entries.length; k++) {
          if (entries[k].isIntersecting) {
            if (!started) {
              started = true;
              openStream();
            }
            loadMore();
            break;
          }
        }
      },
      { rootMargin: "260px 0px" }
    );
    io.observe(sentinel);

    w.addEventListener("pagehide", function () {
      if (stream) {
        stream.close();
        stream = null;
      }
    });
  }

  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", mount, { once: true });
  else mount();
})(window, document);
