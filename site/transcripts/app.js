(() => {
  "use strict";

  const API_BASE = "/transcripts/api";
  const FALLBACK_STATS = "stats.json";
  const FILTERS = ["repo", "runtime", "month", "hour", "expletive", "pretends"];
  const PAGE = 200;

  const state = {
    stats: null,
    view: "",
    q: "",
    repo: "",
    runtime: "",
    month: "",
    hour: "",
    expletive: "",
    pretends: "",
    scope: "all",
    subagents: true,
    sort: "newest",
    limit: 25,
    total: 0,
    mode: "sessions",
    items: [],
    apiAvailable: true,
    reader: null,
    quoteIndex: 0,
    pick: null,
  };

  const $ = (id) => document.getElementById(id);
  const tipEl = $("tip");
  const readerEl = $("reader");
  const mouse = window.matchMedia("(hover: hover) and (pointer: fine)");

  function make(tag, className = "", text = "") {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text) el.textContent = text;
    return el;
  }
  function makeButton(className, text = "") {
    const el = make("button", className, text);
    el.type = "button";
    return el;
  }
  function encodeSeg(s) {
    return encodeURIComponent(s).replace(/[!'()*]/g, (c) => `%${c.charCodeAt(0).toString(16).toUpperCase()}`);
  }
  function sessionHref(id, seq = null, position = 0) {
    const raw = String(id || "");
    const colon = raw.indexOf(":");
    const path = colon >= 0
      ? `/transcripts/s/${encodeSeg(raw.slice(0, colon))}/${raw.slice(colon + 1).split("/").map(encodeSeg).join("/")}`
      : `/transcripts/s/${encodeSeg(raw)}`;
    // Standalone pages contain 400 published messages. seq also counts omitted turns.
    const page = 1 + Math.floor(position / 400);
    const suffix = page > 1 ? `?page=${page}` : "";
    return seq != null ? `${path}${suffix}#turn-${seq}` : path;
  }
  function makeSessionLink(className, id, seq = null, text = "") {
    const a = make("a", className, text);
    a.href = sessionHref(id, seq);
    a.addEventListener("click", (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return;
      e.preventDefault();
      openSession(id, seq);
    });
    return a;
  }

  function fmtNum(n) {
    return Number(n || 0).toLocaleString("en-US");
  }
  function fmtHour(h) {
    const n = Number(h);
    if (n === 0) return "12 AM";
    if (n === 12) return "12 PM";
    return n < 12 ? `${n} AM` : `${n - 12} PM`;
  }
  function fmtHourShort(h) {
    return fmtHour(h).replace(" AM", "a").replace(" PM", "p");
  }
  // The hours are Central time, so the dates are too. Swedish writes a date as 2026-12-22.
  const central = new Intl.DateTimeFormat("sv-SE", { timeZone: "America/Chicago" });
  function fmtDate(ts) {
    const when = new Date(ts || NaN);
    return Number.isNaN(when.getTime()) ? "" : central.format(when);
  }
  function cite(el, ...facts) {
    el.replaceChildren(...facts.map((text) => make("span", "", text)));
  }

  // --- Tooltips and keyboard ---
  // A tap can leave a pointer behind that wanders as the page scrolls.
  const byMouse = (e) => mouse.matches && e.pointerType === "mouse";
  function placeTip(text, x, y) {
    tipEl.textContent = text;
    tipEl.hidden = false;
    tipEl.style.left = `${Math.max(8, Math.min(window.innerWidth - tipEl.offsetWidth - 8, x))}px`;
    tipEl.style.top = `${Math.max(8, y - tipEl.offsetHeight - 10)}px`;
  }
  function hideTip() {
    tipEl.hidden = true;
  }
  function tipOn(el, text) {
    el.addEventListener("pointermove", (e) => {
      if (byMouse(e)) placeTip(text, e.clientX + 12, e.clientY);
    });
    el.addEventListener("pointerleave", hideTip);
    el.addEventListener("focus", () => {
      if (!el.matches(":focus-visible")) return;
      const box = el.getBoundingClientRect();
      placeTip(text, box.left, box.top);
    });
    el.addEventListener("blur", hideTip);
  }

  // One Tab stop for a whole chart; the arrow keys move along its marks.
  function arrowKeys(marks, start = 0) {
    marks.forEach((el, i) => {
      el.tabIndex = i === start ? 0 : -1;
      el.addEventListener("keydown", (e) => {
        const step = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
        if (!step) return;
        e.preventDefault();
        const next = marks[i + step];
        if (!next) return;
        el.tabIndex = -1;
        next.tabIndex = 0;
        next.focus();
      });
    });
  }

  // --- State and address bar ---
  function setView(view) {
    state.view = view;
    if (view) document.documentElement.dataset.view = view;
    else delete document.documentElement.dataset.view;
  }

  function readUrlState() {
    const p = new URLSearchParams(window.location.search);
    setView(p.has("q") || p.get("runtime") === "all-ears" ? "results" : "");
    state.q = p.get("q") || "";
    FILTERS.forEach((f) => { state[f] = p.get(f) || ""; });
    state.scope = p.get("scope") === "human" ? "human" : "all";
    state.subagents = p.get("subagents") !== "0";
    state.sort = p.get("sort") || (state.q ? "relevance" : "newest");
    const turn = p.get("turn");
    return { session: p.get("session"), turn: turn ? Number(turn) : null };
  }

  function writeUrlState(push = false) {
    const p = new URLSearchParams();
    if (state.view) p.set("q", state.q);
    FILTERS.forEach((f) => { if (state[f] !== "") p.set(f, state[f]); });
    if (state.scope === "human") p.set("scope", "human");
    if (!state.subagents) p.set("subagents", "0");
    if (state.sort && state.sort !== (state.q ? "relevance" : "newest")) p.set("sort", state.sort);
    if (state.reader) {
      p.set("session", state.reader.id);
      if (state.reader.seq != null) p.set("turn", String(state.reader.seq));
    }
    const qs = p.toString();
    const url = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
    if (push) history.pushState(null, "", url);
    else history.replaceState(null, "", url);
  }

  function clearFilters() {
    state.q = "";
    state.scope = "all";
    FILTERS.forEach((f) => { state[f] = ""; });
  }

  function syncControls() {
    if ($("q").value.trim() !== state.q) $("q").value = state.q;
    const scopes = document.querySelector(".seg");
    scopes.hidden = Boolean(state.pretends);
    scopes.querySelectorAll("button").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.scope === state.scope));
    });
    $("toggle-subagents").hidden = Boolean(state.pretends);
    $("toggle-subagents").setAttribute("aria-pressed", String(state.subagents));
    const sortSel = $("sort-select");
    const option = (value) => sortSel.querySelector(`option[value="${value}"]`);
    const isTurnMode = Boolean(state.q || state.expletive || state.pretends || state.hour !== "" || state.scope === "human");
    option("relevance").hidden = !state.q;
    option("turns").hidden = isTurnMode;
    option("colorful").hidden = isTurnMode;
    if (!state.q && state.sort === "relevance") state.sort = "newest";
    if (isTurnMode && (state.sort === "turns" || state.sort === "colorful")) state.sort = "newest";
    sortSel.value = state.sort;
  }

  // --- Pretends to have known ---
  const TALL = 196;
  const caseKey = (c) => `${c.session_id}#${c.seq}`;
  // Their words without the markdown, and with quote marks inside quote marks turned single.
  const said = (words) => `“${words.replace(/[*`]/g, "").replace(/“|(?<!\S)"/g, "‘").replace(/[”"]/g, "’")}”`;

  // The largest size that fits and still puts every drawn pixel on whole screen pixels.
  function markWidth(column, most) {
    const dpr = window.devicePixelRatio || 1;
    for (let k = Math.floor(2 * dpr); k >= 1; k--) {
      const w = (26 * k) / dpr;
      const across = Math.floor(column / w);
      if (across && Math.ceil(most / across) * w * (24 / 26) <= TALL) return w;
    }
    return Math.min(column, 18);
  }

  function renderPretends(s) {
    const p = s.pretends;
    $("card-pretends").hidden = !p;
    if (!p) return;
    const cases = p.cases;

    const legend = $("pretends-legend");
    legend.replaceChildren();
    [["human", "DEREK"], ["ai", "AI"]].forEach(([who, name]) => {
      const btn = makeButton("who-btn");
      btn.setAttribute("aria-pressed", String(state.pretends === who));
      btn.append(make("span", `mark ${who}`), make("span", "", `${name} ${fmtNum(cases.filter((c) => c.who === who).length)}`));
      btn.addEventListener("click", () => {
        const on = state.pretends !== who;
        clearFilters();
        state.pretends = on ? who : "";
        applyFilter(true);
      });
      legend.appendChild(btn);
    });

    const badge = $("badge-pretends");
    const last = cases[cases.length - 1];
    badge.hidden = !last;
    if (last) {
      const days = Math.max(0, Math.floor((Date.parse(s.built_at) - Date.parse(last.ts)) / 864e5));
      badge.replaceChildren(make("b", "", fmtNum(days)), ` ${days === 1 ? "DAY" : "DAYS"} SINCE LAST`);
      badge.onclick = () => openSession(last.session_id, last.seq);
    }

    const slot = $("chart-pretends");
    const months = p.months.slice(-12);
    const column = slot.clientWidth / months.length;
    const byMonth = new Map(months.map((m) => [m.month, []]));
    cases.forEach((c) => byMonth.get(c.month)?.push(c));
    const shown = [...byMonth.values()];
    const most = Math.max(1, ...shown.map((list) => list.length));
    const w = markWidth(column, most);
    const rows = Math.ceil(most / Math.max(1, Math.floor(column / w)));
    const tall = Math.min(TALL, Math.ceil(rows * w * (24 / 26)) + 20);

    const grid = make("div", "months");
    grid.style.cssText = `--n:${months.length};--w:${w}px;--tall:${tall}px`;
    const marks = [];
    months.forEach((m) => {
      const list = byMonth.get(m.month);
      const col = make("div", "month");
      const stack = make("div", "stack");
      list.forEach((c) => {
        const btn = makeButton(`mark ${c.who}`);
        btn.dataset.key = caseKey(c);
        btn.setAttribute("aria-label", `${c.who === "human" ? "Derek" : "AI"}, ${fmtDate(c.ts)}: ${said(c.after)}`);
        btn.addEventListener("pointerenter", (e) => { if (byMouse(e)) pickCase(c); });
        btn.addEventListener("focus", () => { if (btn.matches(":focus-visible")) pickCase(c); });
        btn.addEventListener("click", (e) => {
          // A tap shows the words first; the bubble or a second tap opens the chat.
          const seen = caseKey(c) === (state.pick && caseKey(state.pick));
          pickCase(c);
          if (mouse.matches || seen || e.detail === 0) openSession(c.session_id, c.seq);
        });
        marks.push(btn);
        stack.appendChild(btn);
      });
      const label = make("span", "month-label", m.label);
      tipOn(col, `${m.label} ${m.month.slice(0, 4)}: ${list.length} in ${fmtNum(m.turns)} messages`);
      col.append(stack, label);
      grid.appendChild(col);
    });
    slot.replaceChildren(grid);
    // Room for the longest pair, so nothing moves while the pointer crosses the heads.
    const bubble = $("pretends-quote");
    bubble.hidden = !last;
    bubble.style.minHeight = "";
    const heights = shown.flat().map((c) => { showWords(c); return bubble.offsetHeight; });
    bubble.style.minHeight = `${Math.max(0, ...heights)}px`;
    const picked = cases.find((c) => state.pick && caseKey(c) === caseKey(state.pick)) || last;
    arrowKeys(marks, Math.max(0, marks.findIndex((el) => picked && el.dataset.key === caseKey(picked))));
    if (picked) pickCase(picked);
  }

  function showWords(c) {
    $("pretends-before").textContent = said(c.before);
    $("pretends-after").textContent = said(c.after);
    cite($("pretends-cite"), c.repo, c.runtime, fmtDate(c.ts));
  }

  function pickCase(c) {
    state.pick = c;
    let at = null;
    $("chart-pretends").querySelectorAll(".stack .mark").forEach((el) => {
      const on = el.dataset.key === caseKey(c);
      if (on) at = el;
      if (on) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    const bubble = $("pretends-quote");
    if (at) {
      const head = at.getBoundingClientRect();
      bubble.style.setProperty("--tail", `${head.left + head.width / 2 - bubble.getBoundingClientRect().left}px`);
    }
    showWords(c);
    bubble.onclick = () => openSession(c.session_id, c.seq);
  }

  // --- The swear jar ---
  function svgEl(tag, attrs = {}) {
    const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
    return el;
  }

  function toggle(filter, value) {
    state[filter] = state[filter] === value ? "" : value;
    state.pretends = "";
    applyFilter(true);
  }

  function renderSwearJar(s) {
    const exp = s.expletives;
    const fams = exp.families || [];
    const total = exp.total || 1;
    $("badge-polite").textContent = `${exp.polite_ratio} "PLEASE" : 1`;
    $("badge-polite").onclick = () => toggle("expletive", "any");

    const size = 182;
    const cx = size / 2;
    const cy = size / 2;
    const rOut = 80;
    const rIn = 46;
    const svg = svgEl("svg", { viewBox: `0 0 ${size} ${size}`, role: "img", "aria-label": "Expletive breakdown" });

    let angle = -Math.PI / 2;
    const activeFam = state.expletive && state.expletive !== "any" ? state.expletive : "";

    fams.forEach((f) => {
      const a0 = angle;
      const a1 = angle + (f.count / total) * Math.PI * 2;
      const mid = (a0 + a1) / 2;
      angle = a1;

      const isActive = activeFam === f.key;
      const pop = isActive ? 7 : 0;
      const ox = cx + Math.cos(mid) * pop;
      const oy = cy + Math.sin(mid) * pop;
      const ro = rOut + (isActive ? 2 : 0);
      const at = (r, a) => `${(ox + r * Math.cos(a)).toFixed(2)} ${(oy + r * Math.sin(a)).toFixed(2)}`;
      const large = a1 - a0 > Math.PI ? 1 : 0;
      const path = svgEl("path", {
        d: `M ${at(ro, a0)} A ${ro} ${ro} 0 ${large} 1 ${at(ro, a1)} L ${at(rIn, a1)} A ${rIn} ${rIn} 0 ${large} 0 ${at(rIn, a0)} Z`,
        fill: f.color,
        stroke: "var(--ink)",
        "stroke-width": "1.8",
        class: "slice-path",
        opacity: activeFam && !isActive ? "0.4" : "1",
      });
      tipOn(path, `${f.label}: ${f.count} (${f.detail})`);
      path.addEventListener("click", () => toggle("expletive", f.key));
      svg.appendChild(path);
    });

    const selected = fams.find((f) => f.key === activeFam);
    const label = (y, sizePx, weight, fill, text) => {
      const el = svgEl("text", { x: cx, y, "text-anchor": "middle", "font-family": "Plex Mono, monospace", "font-weight": weight, "font-size": sizePx, fill });
      el.textContent = text;
      svg.appendChild(el);
    };
    label(cy - 3, 25, 700, "currentColor", String(selected ? selected.count : exp.total));
    label(cy + 14, 9.4, 600, "var(--dim)", selected ? selected.label : `${exp.per_1k_words}/1k words`);
    $("chart-swear").replaceChildren(svg);

    const leg = $("swear-legend");
    leg.replaceChildren();
    fams.forEach((f) => {
      const li = make("li");
      const btn = makeButton("leg-btn");
      btn.setAttribute("aria-pressed", String(state.expletive === f.key));
      const swatch = make("span", "swatch");
      swatch.style.background = f.color;
      btn.append(swatch, make("span", "", f.label), make("span", "leg-count", String(f.count)));
      btn.addEventListener("click", () => toggle("expletive", f.key));
      li.appendChild(btn);
      leg.appendChild(li);
    });

    const quotes = exp.sample_quotes || {};
    const list = (activeFam && quotes[activeFam]?.length) ? quotes[activeFam] : (quotes.all || []);
    const qBtn = $("swear-quote");
    qBtn.hidden = !list.length;
    if (list.length) {
      const q = list[state.quoteIndex % list.length];
      $("swear-quote-text").textContent = `“${q.text}”`;
      cite($("swear-quote-cite"), q.repo, q.runtime, q.date);
      qBtn.onclick = () => openSession(q.session_id, q.seq);
    }
  }

  // --- Human : AI ---
  // These are already Central calendar dates. Use UTC for date arithmetic so that
  // a week containing a daylight saving change still takes in seven whole dates.
  const dayMs = 864e5;
  const shortDate = new Intl.DateTimeFormat("en-US", { timeZone: "UTC", month: "short", day: "numeric" });
  const monthName = new Intl.DateTimeFormat("en-US", { timeZone: "UTC", month: "short", year: "numeric" });
  function wordPeriod(label, rows, agents) {
    let human = 0, total = 0, subagents = 0;
    for (const row of rows) {
      human += row.human_words;
      total += row.assistant_words;
      subagents += row.subagent_words || 0;
    }
    // A quiet day mustn't weigh as much as a long conversation.
    const ai = agents ? total : total - subagents;
    const ratio = human ? ai / human : null;
    const text = ratio === null ? (ai ? "AI only" : "No words") : `1 : ${ratio.toFixed(1)}`;
    return { label, human, ai, ratio, text, fullRatio: human ? total / human : 0 };
  }

  function wordSeries(stats, range, agents) {
    const days = stats.words_by_day;
    const byDate = new Map(days.map((row) => [Date.parse(row.date), row]));
    const end = Date.parse(fmtDate(stats.built_at) || days.at(-1).date);
    const period = (start, finish, label) => {
      const rows = [];
      for (let t = start; t <= finish; t += dayMs) {
        if (byDate.has(t)) rows.push(byDate.get(t));
      }
      return wordPeriod(label, rows, agents);
    };
    // Keep empty periods on the axis and leave a break in the line.
    if (range === "months") {
      let start = Date.parse(days[0].date.slice(0, 7) + "-01");
      const points = [];
      while (start <= end) {
        const first = new Date(start);
        const next = first.setUTCMonth(first.getUTCMonth() + 1);
        points.push(period(start, next - dayMs, monthName.format(start)));
        start = next;
      }
      return points;
    }
    const span = range === "weeks" ? 7 : 1;
    const count = span === 7 ? 12 : 14;
    return Array.from({ length: count }, (_, i) => {
      const finish = end - (count - i - 1) * span * dayMs;
      const start = finish - (span - 1) * dayMs;
      return period(start, finish, shortDate.formatRange(start, finish).replace(/\s*–\s*/, "–"));
    });
  }

  function drawWordPlot(points, range, show, pinned) {
    const slot = $("word-plot");
    const n = points.length;
    // Keep the scale fixed when switching subagents on and off.
    const peak = Math.max(1, ...points.map((p) => p.fullRatio));
    const step = Math.max(2, 10 ** Math.floor(Math.log10(peak / 5)));
    const top = Math.ceil(peak / step) * step;
    const graph = make("div", "word-graph");
    graph.style.setProperty("--n", n);
    const svg = svgEl("svg", { viewBox: `0 0 ${n} 100`, preserveAspectRatio: "none", "aria-hidden": "true" });
    for (const value of [0, top / 2, top]) {
      const tick = make("span", "word-tick", `1:${+value.toFixed(1)}`);
      tick.style.bottom = `${value / top * 100}%`;
      tick.setAttribute("aria-hidden", "true");
      graph.append(tick);
    }
    graph.append(svg);
    let d = "", join = false;
    const marks = points.map((p, i) => {
      const btn = makeButton("word-point");
      btn.setAttribute("aria-label", `${p.label}, ${p.text}. Derek ${fmtNum(p.human)} words, AI ${fmtNum(p.ai)} words`);
      btn.setAttribute("aria-pressed", String(i === pinned));
      if (p.ratio !== null) {
        const y = p.ratio / top * 100;
        d += `${join ? "L" : "M"}${i + 0.5} ${100 - y} `;
        btn.style.setProperty("--y", `${y}%`);
        btn.append(make("i"));
        if (i === n - 1 && range !== "weeks") {
          // Keep the latest label clear of the line, including on narrow screens.
          const near = Math.ceil(72 * n / Math.max(1, slot.clientWidth)) + 1;
          const high = Math.max(...points.slice(-near).map((point) => point.ratio || 0));
          btn.style.setProperty("--label-y", `${high / top * 100}%`);
          btn.append(make("span", "point-value", p.text));
        }
      }
      join = p.ratio !== null;
      btn.addEventListener("pointerenter", (e) => { if (byMouse(e)) pick(i); });
      btn.addEventListener("focus", () => { if (btn.matches(":focus-visible")) pick(i); });
      btn.addEventListener("click", () => {
        pin(pinned === i ? -1 : i);
      });
      graph.append(btn);
      return btn;
    });
    svg.append(svgEl("path", { d, "vector-effect": "non-scaling-stroke" }));
    const axis = make("div", "word-axis");
    axis.setAttribute("aria-hidden", "true");
    const everyMonth = range === "months" && n <= 9;
    const ticks = everyMonth ? n : Math.min(n, 4);
    for (let j = 0; j < ticks; j++) {
      const i = Math.round((n - 1) * j / Math.max(1, ticks - 1));
      const label = points[i].label;
      const tick = make("span", "", everyMonth ? label.slice(0, 3) : label.split("–")[0]);
      tick.style.left = `${(i + 0.5) * 100 / n}%`;
      axis.append(tick);
    }
    function pick(i) {
      marks.forEach((mark, j) => mark.classList.toggle("current", j === i));
      show(i);
    }
    function pin(i) {
      pinned = i;
      marks.forEach((mark, j) => mark.setAttribute("aria-pressed", String(j === i)));
      pick(i);
    }
    graph.addEventListener("keydown", (e) => { if (e.key === "Escape") pin(-1); });
    graph.addEventListener("pointerleave", (e) => { if (byMouse(e)) pick(pinned); });
    graph.addEventListener("focusout", (e) => { if (!graph.contains(e.relatedTarget)) pick(pinned); });
    arrowKeys(marks, pinned >= 0 ? pinned : n - 1);
    slot.replaceChildren(graph, axis);
    pick(pinned);
  }

  // Word widths, two apart, that fill a line of 64. Both bubbles use the same scale.
  const TEXT_LINES = [
    [10, 6, 14, 10, 16],
    [5, 12, 9, 4, 11, 13],
    [16, 7, 5, 18, 10],
    [8, 11, 6, 15, 4, 10],
    [13, 4, 17, 12, 10],
    [6, 9, 14, 5, 8, 12],
    [19, 8, 13, 18],
  ];
  const BUBBLE_ROWS = 8;
  function textLines(count, empty) {
    const rows = empty ? BUBBLE_ROWS : Math.max(1, Math.ceil(count));
    const svg = svgEl("svg", { viewBox: `0 0 64 ${rows * 5 - 2}`, "aria-hidden": "true" });
    for (let row = 0; row < count; row++) {
      const end = 64 * Math.min(1, count - row);
      let x = 0;
      TEXT_LINES[row % TEXT_LINES.length].forEach((w) => {
        const width = Math.min(w, end - x);
        if (width > 0) svg.appendChild(svgEl("rect", { x, y: row * 5, width, height: 3, fill: "currentColor" }));
        x += w + 2;
      });
    }
    return svg;
  }

  function renderTalk(s) {
    // Search filters redraw the other posters. Keep the reader's place in this one.
    if ($("chart-talk").childElementCount) return;
    const talker = (el) => {
      const bubble = make("span", "bubble");
      const who = make("span", "who");
      const total = make("span");
      total.append(make("b"), make("small", "", "words"));
      who.append(make("span", "face"), total);
      el.append(bubble, who);
      el.addEventListener("pointerenter", (e) => { if (byMouse(e)) talk(el); });
      el.addEventListener("animationend", () => {
        if (!el.getAnimations({ subtree: true }).some((a) => a.playState === "running")) el.classList.remove("talking", "after-you");
      });
      return el;
    };
    const talk = (el) => {
      if (el.classList.contains("talking")) return;
      el.classList.add("talking");
    };

    const you = talker(makeButton("talker you"));
    you.addEventListener("click", () => {
      state.scope = state.scope === "human" ? "all" : "human";
      state.pretends = "";
      applyFilter(true);
    });
    tipOn(you, "Show Derek’s messages");
    const ai = talker(make("div", "talker ai"));
    ai.setAttribute("role", "img");

    const toolsRow = (cls, items) => {
      const row = make("div", `tools ${cls}`);
      items.forEach(([file, label, width, height]) => {
        const img = make("img", "tool-art");
        img.src = file;
        img.width = width;
        img.height = height;
        img.alt = label;
        tipOn(img, label);
        row.appendChild(img);
      });
      return row;
    };

    const youSide = make("div", "talk-side you");
    youSide.append(
      you,
      toolsRow("you", [
        ["phone.png", "iPhone", 32, 52],
        ["welder.png", "Laser welding gun", 72, 52],
        ["canon.png", "Canon EOS R50 V", 64, 52],
      ]),
    );
    const aiSide = make("div", "talk-side ai");
    aiSide.append(
      ai,
      toolsRow("ai", [
        ["terminal.png", "Terminal", 50, 52],
        ["agents.png", "Agents", 50, 52],
        ["laptop.png", "Laptop", 50, 52],
      ]),
    );

    const wrap = make("div", "talk");
    wrap.append(youSide, aiSide);
    $("chart-talk").replaceChildren(wrap);

    function show(now, prev) {
      $("word-period").textContent = now.label;
      $("word-ratio").textContent = now.text;
      const previous = $("word-previous");
      previous.replaceChildren();
      if (prev) previous.append(make("span", "", prev.label), make("span", "", prev.text));
      // A fixed height keeps the pointer over the same day while scrubbing.
      const max = Math.max(1, now.human, now.ai);
      const empty = !now.human && !now.ai;
      wrap.classList.toggle("silent", empty);
      for (const [el, words] of [[you, now.human], [ai, now.ai]]) {
        const rows = BUBBLE_ROWS * words / max;
        el.style.cssText = `--rows:${Math.max(1, rows)};--steps:${Math.max(1, Math.ceil(rows))}`;
        el.querySelector(".bubble").replaceChildren(textLines(rows, empty));
        el.querySelector("b").textContent = fmtNum(words);
      }
      you.setAttribute("aria-label", `Derek: ${fmtNum(now.human)} words. Show his messages`);
      ai.setAttribute("aria-label", `AI: ${fmtNum(now.ai)} words`);
    }

    const agents = $("word-agents");
    const ranges = $("word-history").querySelectorAll("button[data-range]");
    let range = "days";
    function draw(pinned = -1) {
      const all = wordPeriod("All time", [s.totals], agents.checked);
      $("badge-talk").textContent = `ALL TIME  ${all.text}`;
      if (!s.words_by_day?.length) {
        show(all);
        return;
      }
      ranges.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.range === range)));
      const points = wordSeries(s, range, agents.checked);
      const weeks = range === "days" ? wordSeries(s, "weeks", agents.checked) : points;
      drawWordPlot(points, range, (i) => {
        if (i >= 0) show(points[i], points[i - 1]);
        else if (range === "months") show(all);
        else show(weeks.at(-1), weeks.at(-2));
      }, pinned);
    }
    if (s.words_by_day?.length) {
      $("word-history").hidden = false;
      $("word-foot").hidden = false;
      const time = new Date(s.built_at).toLocaleString("en-US", {
        month: "short", day: "numeric", year: "numeric", hour: "numeric", minute: "2-digit", timeZone: "America/Chicago",
      });
      $("word-as-of").textContent = `Public chats · ${time} CT`;
      ranges.forEach((b) => b.addEventListener("click", () => {
        range = b.dataset.range;
        draw();
      }));
      agents.addEventListener("change", () => {
        const marks = [...$("word-plot").querySelectorAll(".word-point")];
        draw(marks.findIndex((b) => b.getAttribute("aria-pressed") === "true"));
      });
    }
    draw();

    new IntersectionObserver((seen, watch) => {
      if (!seen.some((x) => x.isIntersecting)) return;
      watch.disconnect();
      talk(you);
      ai.classList.add("after-you");
      talk(ai);
    }, { threshold: 0.6 }).observe(wrap);
  }

  // --- By hour ---
  function renderHours(s) {
    const hours = s.by_hour || [];
    const most = Math.max(1, ...hours.map((h) => h.turns));
    const peak = s.peak_turn_hour ?? 23;
    const swear = s.expletives.peak_hour_ct ?? 1;
    $("badge-hour").textContent = `PEAK ${fmtHour(peak)}`;

    const chart = make("div", `hours${state.hour !== "" ? " picked" : ""}`);
    chart.setAttribute("role", "group");
    chart.setAttribute("aria-label", "Derek's messages by hour, Central Time");
    const marks = hours.map((item, i) => {
      const night = i <= 2 || i >= 21;
      const btn = makeButton(`hour${night ? " night" : ""}${i === swear ? " swear" : ""}${i === peak ? " peak" : ""}`);
      const rate = item.turns ? ((item.expletives / item.turns) * 100).toFixed(1) : "0.0";
      const text = `${fmtHour(i)}: ${fmtNum(item.turns)} messages · ${item.expletives} swears (${rate}%)`;
      btn.style.setProperty("--v", (item.turns / most).toFixed(4));
      btn.setAttribute("aria-label", text);
      btn.setAttribute("aria-pressed", String(state.hour === String(i)));
      btn.appendChild(make("i"));
      tipOn(btn, text);
      btn.addEventListener("click", () => toggle("hour", String(i)));
      return btn;
    });
    chart.append(...marks);
    arrowKeys(marks, state.hour === "" ? 0 : Number(state.hour));

    const axis = make("div", "hour-axis");
    axis.setAttribute("aria-hidden", "true");
    [0, 6, 12, 18, 23].forEach((h) => {
      const label = make("span", "", fmtHourShort(h));
      label.style.setProperty("--h", h);
      axis.appendChild(label);
    });
    const whole = make("div", "hour-chart");
    whole.append(chart, axis);
    $("chart-hour").replaceChildren(whole);

    const key = (color, text) => {
      const el = make("span");
      const swatch = make("i", "swatch");
      swatch.style.background = color;
      el.append(swatch, text);
      return el;
    };
    $("foot-hour").replaceChildren(
      key("var(--night-band)", `9 PM–2 AM: ${s.night_pct}%`),
      key("var(--red)", `${fmtHour(swear)}: ${s.expletives.peak_hour_rate}% swear rate`),
    );
  }

  function renderCharts() {
    const s = state.stats;
    if (!s || state.view) return;
    hideTip();
    if (s.built_at) $("foot-updated").textContent = `Updated ${fmtDate(s.built_at)}`;
    renderPretends(s);
    renderSwearJar(s);
    renderTalk(s);
    renderHours(s);
  }

  // --- The list ---
  function renderChips() {
    const wrap = $("active-chips");
    wrap.replaceChildren();
    const names = {
      repo: (v) => `collection: ${v}`,
      runtime: (v) => `app: ${v}`,
      month: (v) => `month: ${v}`,
      hour: (v) => `hour: ${fmtHour(v)}`,
      expletive: (v) => `swear: ${v}`,
      pretends: (v) => `pretends: ${v === "human" ? "Derek" : "AI"}`,
    };
    const list = FILTERS.filter((f) => state[f] !== "").map((f) => ({ label: names[f](state[f]), clear: () => { state[f] = ""; } }));
    if (state.q) list.unshift({ label: `“${state.q}”`, clear: () => { state.q = ""; } });

    list.forEach((c) => {
      const b = makeButton("chip", `${c.label} ×`);
      b.onclick = () => {
        c.clear();
        applyFilter();
      };
      wrap.appendChild(b);
    });
    if (list.length > 1) {
      const clr = makeButton("chip chip-clear", "Clear all");
      clr.onclick = () => {
        clearFilters();
        applyFilter();
      };
      wrap.appendChild(clr);
    }
  }

  const EXP_HIGHLIGHT_RE = /\b(motherfuck\w*|clusterfuck|fuck\w*|bullshit\w*|shit\w*|goddamn\w*|damn\w*|asshole\w*|dumbass|jackass|smartass|half-?ass\w*|crap\w*|piss\w*|bitch\w*|bastard\w*|wtf|hell)\b/gi;

  function appendMarkedSnippet(el, raw) {
    const str = String(raw || "");
    if (str.includes("\u001e")) {
      // Convert server \u001e ... \u001f highlight markers safely into DOM nodes (zero HTML injection).
      const parts = str.split("\u001e");
      parts.forEach((part, idx) => {
        if (idx === 0) {
          if (part) el.append(part);
          return;
        }
        const close = part.indexOf("\u001f");
        if (close === -1) {
          el.append(part);
        } else {
          el.append(make("mark", "", part.slice(0, close)), part.slice(close + 1));
        }
      });
      return;
    }
    if (state.expletive) {
      let last = 0;
      for (const m of str.matchAll(EXP_HIGHLIGHT_RE)) {
        el.append(str.slice(last, m.index), make("mark", "", m[0]));
        last = m.index + m[0].length;
      }
      el.append(str.slice(last));
      return;
    }
    el.append(str);
  }

  const appName = runtime => runtime === "all-ears" ? "All Ears" : runtime;
  function speaker(turn, runtime) {
    if (turn.is_human) return "Derek";
    if (runtime === "all-ears" && turn.origin === "test_answer") return "Test answer";
    if (turn.role === "assistant") return appName(runtime) || "AI";
    return (turn.origin || turn.role).replaceAll("_", " ");
  }

  function sessionRow(item) {
    const link = makeSessionLink("session-row", item.id);
    const meta = make("span", "r-meta");
    if (item.is_subagent) meta.appendChild(make("span", "pill-sub", "sub"));
    if (item.expletive_count > 0) meta.appendChild(make("span", "pill-swear", `#! ${item.expletive_count}`));
    meta.appendChild(make("span", "", `${fmtNum(item.turn_count)}t`));
    link.append(
      make("span", "r-date", fmtDate(item.started_at)),
      make("span", "r-repo", item.repo),
      make("span", "r-rt", appName(item.runtime)),
      make("span", "r-title", item.title),
      meta,
    );
    return link;
  }

  function hitTop(isHuman, who, item, when, title) {
    const top = make("div", "hit-top");
    top.append(
      make("span", `hit-role${isHuman ? " you" : ""}`, isHuman ? "DEREK" : who),
      make("span", "r-repo", item.repo),
      make("span", "", when),
      make("span", "hit-title", title),
    );
    return top;
  }

  function turnRow(item) {
    const link = makeSessionLink("turn-hit", item.session_id, item.seq);
    if (item.permalink) link.href = item.permalink;
    const who = speaker(item, item.runtime).toUpperCase();
    const when = fmtDate(item.timestamp) + (item.hour_ct != null ? ` · ${fmtHour(item.hour_ct)}` : "");
    const top = hitTop(item.is_human, who, item, when, item.session_title);
    if (item.expletives && item.expletives.length) top.appendChild(make("span", "pill-swear", item.expletives.join(", ")));
    const snip = make("div", "hit-snippet");
    appendMarkedSnippet(snip, item.snippet);
    link.append(top, snip);
    return link;
  }

  function caseRow(c) {
    const link = makeSessionLink("turn-hit", c.session_id, c.seq);
    const line = (name, words) => {
      const el = make("span", "pair-line");
      el.append(make("b", "", name), make("span", "", said(words)));
      return el;
    };
    link.append(
      hitTop(c.who === "human", c.runtime.toUpperCase(), c, fmtDate(c.ts), c.title),
      line("BEFORE", c.before),
      line("AFTER", c.after),
    );
    return link;
  }

  const ROWS = { sessions: sessionRow, turns: turnRow, cases: caseRow };
  const UNITS = { sessions: ["session", "sessions"], turns: ["match", "matches"], cases: ["time", "times"] };

  function renderResults(append = false) {
    const wrap = $("results");
    if (!append) wrap.replaceChildren();

    if (!state.apiAvailable) {
      $("result-count").textContent = "RETRYING…";
      const empty = make("div", "empty-state");
      const retry = makeButton("btn-more", "RETRY");
      retry.style.marginTop = "12px";
      retry.onclick = () => runSearch();
      empty.append(make("div", "", "Search server is updating — try again in a moment."), retry);
      wrap.appendChild(empty);
      $("btn-more").hidden = true;
      return;
    }

    $("result-count").textContent = `${fmtNum(state.total)} ${UNITS[state.mode][state.total === 1 ? 0 : 1]}`;
    if (!state.items.length) {
      wrap.appendChild(make("div", "empty-state", state.mode === "cases" ? "None yet." : "No matching transcripts."));
      $("btn-more").hidden = true;
      return;
    }
    const start = append ? wrap.children.length : 0;
    wrap.append(...state.items.slice(start).map(ROWS[state.mode]));
    $("btn-more").hidden = state.items.length >= state.total;
  }

  function filterParams() {
    const p = new URLSearchParams();
    if (state.q) p.set("q", state.q);
    FILTERS.forEach((f) => { if (state[f] !== "" && f !== "pretends") p.set(f, state[f]); });
    if (state.scope === "human") p.set("scope", "human");
    if (!state.subagents) p.set("subagents", "0");
    if (state.sort) p.set("sort", state.sort);
    return p;
  }

  async function getJson(url) {
    const resp = await fetch(url);
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    return resp.json();
  }

  let searchSeq = 0;
  let retryTimer = null;
  async function runSearch(append = false, attempt = 0) {
    clearTimeout(retryTimer);
    const mySeq = ++searchSeq;

    if (state.pretends) {
      const cases = (state.stats?.pretends?.cases || [])
        .filter((c) => c.who === state.pretends && ["repo", "runtime", "month"].every((f) => !state[f] || c[f] === state[f]));
      if (state.sort !== "oldest") cases.reverse();
      Object.assign(state, { apiAvailable: true, mode: "cases", items: cases, total: cases.length });
      renderResults();
      return;
    }

    const p = filterParams();
    p.set("limit", String(state.limit));
    p.set("offset", String(append ? state.items.length : 0));
    try {
      const data = await getJson(`${API_BASE}/search?${p}`);
      if (mySeq !== searchSeq) return;
      state.apiAvailable = true;
      state.mode = data.mode;
      state.total = data.total;
      state.items = append ? state.items.concat(data.items || []) : (data.items || []);
      renderResults(append);
    } catch (_err) {
      if (mySeq !== searchSeq) return;
      Object.assign(state, { apiAvailable: false, items: [], total: 0 });
      renderResults();
      if (attempt < 3) retryTimer = setTimeout(() => runSearch(false, attempt + 1), 3000);
    }
  }

  function applyFilter(scrollToArchive = false, push = false) {
    syncControls();
    renderCharts();
    renderChips();
    writeUrlState(push);
    runSearch();
    if (!scrollToArchive) return;
    const el = $("archive");
    if (el.getBoundingClientRect().top > window.innerHeight * 0.78) {
      el.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function search(q) {
    const entering = !state.view;
    if (entering) {
      clearFilters();
      setView("results");
      window.scrollTo({ top: 0, behavior: "instant" });
    }
    state.q = q;
    if (q && state.sort === "newest") state.sort = "relevance";
    applyFilter(false, entering);
  }

  // Opens the best match for what is typed, or any conversation at all.
  async function lucky() {
    const q = $("q").value.trim();
    const p = new URLSearchParams({ limit: "1" });
    if (state.runtime === "all-ears") p.set("runtime", state.runtime);
    if (q) {
      p.set("q", q);
    } else if (!state.runtime) {
      p.set("subagents", "0");
      p.set("offset", String(Math.floor(Math.random() * (state.stats?.totals.main_sessions || 1))));
    }
    try {
      const hit = (await getJson(`${API_BASE}/search?${p}`)).items[0];
      if (hit) openSession(hit.session_id || hit.id, hit.seq ?? null);
    } catch (_err) {
      search(q);
    }
  }

  // --- Transcript reader ---
  function casesIn(id) {
    return (state.stats?.pretends?.cases || []).filter((c) => c.session_id === id);
  }

  // Preserve the source text even when a citation is live. Match render_prose
  // on standalone pages, including its exclusions for code and redactions.
  function appendProse(el, text) {
    const pattern = /\]\((https:\/\/([a-zA-Z0-9.-]+)(?:[/?#][^()\[\]<>"'`\\\s\x00-\x1f\x7f]*)?)\)/g;
    let start = 0;
    for (const match of text.matchAll(pattern)) {
      const url = match[1];
      if (!match[2].includes(".")) continue;
      const link = make("a", "", url);
      link.href = url;
      link.rel = "nofollow noreferrer";
      el.append(text.slice(start, match.index + 2), link);
      start = match.index + 2 + url.length;
    }
    el.append(text.slice(start));
  }

  function appendMarked(el, text, quotes) {
    const at = quotes.map((q) => [text.indexOf(q), q]).filter(([i]) => i >= 0).sort((a, b) => a[0] - b[0])[0];
    if (!at) {
      appendProse(el, text);
      return;
    }
    const [i, q] = at;
    appendProse(el, text.slice(0, i));
    el.append(make("mark", "", q));
    appendMarked(el, text.slice(i + q.length), quotes);
  }

  function renderMessageBody(container, text, quotes) {
    // Split fenced code blocks cleanly using DOM nodes (never innerHTML).
    String(text || "").split(/```(?:[a-zA-Z0-9_-]*\n)?/).forEach((part, idx) => {
      if (!part) return;
      if (idx % 2 === 1) container.appendChild(make("pre", "", part.replace(/\n$/, "")));
      else appendMarked(container, part, quotes);
    });
  }

  function turnCard(t, session, target) {
    const card = make("article", `msg${t.is_human ? " human" : ""}${t.seq === target ? " target" : ""}`);
    card.id = `turn-${t.seq}`;
    const head = make("div", "msg-head");
    const role = speaker(t, session.runtime);
    head.append(
      make("span", "msg-role", role),
      make("span", "", `#${t.seq}${t.timestamp ? ` · ${fmtDate(t.timestamp)}` : ""}${t.hour_ct != null ? ` ${fmtHour(t.hour_ct)}` : ""}`),
    );
    const body = make("div", "msg-text");
    const quotes = casesIn(session.id).flatMap((c) => [[c.before_seq, c.before], [c.seq, c.after]]);
    if (session.runtime === "all-ears" && t.origin === "recording" &&
        /^https:\/\/derekbreden\.com\/transcripts\/audio\/[a-p]{32}\.m4a$/.test(t.text)) {
      const audio = make("audio");
      audio.controls = true;
      audio.preload = "none";
      audio.src = new URL(t.text).pathname;
      audio.setAttribute("aria-label", "Question recording");
      const link = make("a", "", "Open recording");
      link.href = audio.src;
      body.append(audio, " ", link);
    } else {
      renderMessageBody(body, t.text, quotes.filter(([seq]) => seq === t.seq).map(([, words]) => words));
    }
    card.append(head, body);
    return card;
  }

  const getTurns = (id, offset) => getJson(`${API_BASE}/session?id=${encodeURIComponent(id)}&offset=${offset}&limit=${PAGE}`);

  // Turn numbers count tool calls that the archive leaves out, so a late turn is found by halving the range it can be in.
  async function getTurnsAround(id, seq) {
    const known = casesIn(id).find((c) => c.seq === seq);
    let start = known ? Math.max(0, known.offset - PAGE / 2) : 0;
    let data = await getTurns(id, start);
    let low = 0;
    let high = data.total_turns;
    while (seq != null && data.turns.length) {
      if (seq < data.turns[0].seq) high = start;
      else if (seq > data.turns[data.turns.length - 1].seq) low = start + data.turns.length;
      else break;
      if (low >= high) break;
      start = Math.max(low, Math.floor((low + high - PAGE) / 2));
      data = await getTurns(id, start);
    }
    return { start, data };
  }

  function renderReaderHead(data, seq) {
    const s = data.session;
    $("reader-title").textContent = s.title;
    $("reader-badges").replaceChildren(
      ...[s.repo, s.runtime, fmtDate(s.started_at), s.model, `${fmtNum(s.turn_count)} ${s.turn_count === 1 ? "turn" : "turns"}`]
        .filter(Boolean)
        .map((text) => make("span", "", text)),
    );

    const rel = $("reader-rel");
    rel.replaceChildren();
    const link = (text, id, turn = null) => {
      const a = makeSessionLink("rel-link", id, turn, text);
      rel.appendChild(a);
      return a;
    };
    const c = casesIn(s.id).find((x) => x.seq === seq || x.before_seq === seq);
    if (c) {
      [["BEFORE", c.before_seq], ["AFTER", c.seq]].forEach(([name, turn]) => {
        link(`${name} #${turn}`, s.id, turn).setAttribute("aria-pressed", String(turn === seq));
      });
    }
    if (data.parent) {
      rel.appendChild(make("span", "", "Parent:"));
      link(`↑ ${data.parent.title}`, data.parent.id);
    }
    if (data.children && data.children.length) {
      rel.appendChild(make("span", "", `Subagents (${data.children.length}):`));
      // Here a helper needs only its job. The rest of its name is this chat.
      data.children.slice(0, 12).forEach((x) => link(x.title.split(" · ")[0], x.id));
    }
    rel.hidden = !rel.children.length;
  }

  function showTurnButtons() {
    const r = state.reader;
    $("reader-earlier").hidden = !r || r.start <= 0;
    $("reader-foot").hidden = !r || r.end >= r.total;
  }

  async function openSession(id, seq = null) {
    if (!id) return;
    const r = { id, seq, start: 0, end: 0, total: 0 };
    state.reader = r;
    hideTip();
    writeUrlState(true);
    const pageLink = $("reader-page");
    if (pageLink) pageLink.href = sessionHref(id, seq);
    $("reader-title").textContent = "Loading…";
    $("reader-badges").replaceChildren();
    $("reader-rel").hidden = true;
    $("reader-turns").replaceChildren();
    showTurnButtons();
    if (!readerEl.open) readerEl.showModal();

    try {
      const { start, data } = await getTurnsAround(id, seq);
      if (state.reader !== r) return;
      r.start = start;
      r.end = start + data.turns.length;
      r.total = data.total_turns;
      r.session = data.session;
      const index = data.turns.findIndex((t) => t.seq === seq);
      r.permalink = sessionHref(id, seq, index < 0 ? 0 : start + index);
      if (pageLink) pageLink.href = r.permalink;
      renderReaderHead(data, seq);
      $("reader-turns").replaceChildren(...data.turns.map((t) => turnCard(t, data.session, seq)));
      showTurnButtons();
      $("reader-body").scrollTop = 0;
      const target = $(`turn-${seq}`);
      (target?.querySelector("mark") || target?.firstChild)?.scrollIntoView({ block: "center", behavior: "instant" });
    } catch (_err) {
      if (state.reader === r) $("reader-title").textContent = "Could not load session";
    }
  }

  async function moreTurns(earlier) {
    const r = state.reader;
    if (!r || !r.session || r.busy) return;
    r.busy = true;
    const body = $("reader-body");
    const start = earlier ? Math.max(0, r.start - PAGE) : r.end;
    try {
      const data = await getTurns(r.id, start);
      if (state.reader !== r) return;
      const cards = (earlier ? data.turns.slice(0, r.start - start) : data.turns).map((t) => turnCard(t, r.session, r.seq));
      const below = body.scrollHeight - body.scrollTop;
      $("reader-turns")[earlier ? "prepend" : "append"](...cards);
      if (earlier) r.start = start;
      else r.end = start + data.turns.length;
      showTurnButtons();
      if (earlier) body.scrollTop = body.scrollHeight - below;
    } catch (_err) {
      // The button stays, so another click tries again.
    } finally {
      r.busy = false;
    }
  }

  readerEl.addEventListener("play", event => {
    readerEl.querySelectorAll("audio").forEach(clip => { if (clip !== event.target) clip.pause(); });
  }, true);
  readerEl.addEventListener("close", () => {
    if (!readerEl.open) readerEl.querySelectorAll("audio").forEach(clip => clip.pause());
  });

  function closeReader() {
    if (readerEl.open) readerEl.close();
    state.reader = null;
    writeUrlState();
  }

  // --- Wire UI events ---
  $("search-form").addEventListener("submit", (e) => {
    e.preventDefault();
    clearTimeout(debounceTimer);
    search($("q").value.trim());
  });
  $("lucky").addEventListener("click", lucky);
  $("home").addEventListener("click", (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    clearFilters();
    setView("");
    applyFilter(false, true);
    window.scrollTo({ top: 0 });
  });

  let debounceTimer = null;
  $("q").addEventListener("input", () => {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      const next = $("q").value.trim();
      if (next !== state.q) search(next);
    }, 220);
  });

  document.querySelectorAll(".seg button").forEach((b) => {
    b.addEventListener("click", () => {
      state.scope = b.dataset.scope;
      applyFilter();
    });
  });
  $("toggle-subagents").addEventListener("click", () => {
    state.subagents = !state.subagents;
    applyFilter();
  });
  $("sort-select").addEventListener("change", (e) => {
    state.sort = e.target.value;
    applyFilter();
  });

  $("btn-more").addEventListener("click", () => runSearch(true));
  $("reader-close").addEventListener("click", closeReader);
  $("reader-more").addEventListener("click", () => moreTurns(false));
  $("reader-earlier").addEventListener("click", () => moreTurns(true));
  $("reader-copy").addEventListener("click", () => {
    const url = state.reader
      ? new URL(state.reader.permalink || sessionHref(state.reader.id, state.reader.seq), window.location.origin).href
      : window.location.href;
    navigator.clipboard?.writeText(url).then(() => {
      const btn = $("reader-copy");
      btn.textContent = "Copied";
      setTimeout(() => { btn.textContent = "Link"; }, 1400);
    });
  });
  readerEl.addEventListener("cancel", (e) => {
    e.preventDefault();
    closeReader();
  });
  readerEl.addEventListener("click", (e) => {
    if (e.target === readerEl) closeReader();
  });

  window.addEventListener("popstate", () => {
    const deep = readUrlState();
    syncControls();
    renderCharts();
    renderChips();
    runSearch();
    if (deep.session) {
      openSession(deep.session, deep.turn);
    } else {
      state.reader = null;
      if (readerEl.open) readerEl.close();
    }
  });

  let width = window.innerWidth;
  window.addEventListener("resize", () => {
    if (window.innerWidth === width) return;
    width = window.innerWidth;
    if (state.stats && !state.view) renderPretends(state.stats);
  });

  async function init() {
    const deep = readUrlState();
    syncControls();
    renderChips();
    if (mouse.matches && !deep.session && !location.hash) $("q").focus({ preventScroll: true });

    for (const url of [`${API_BASE}/stats`, FALLBACK_STATS]) {
      try {
        state.stats = await getJson(url);
        break;
      } catch (_err) {
        // The page's own copy of the numbers stands in for the server's.
      }
    }
    renderCharts();
    if (!state.view && location.hash === "#card-talk") {
      $("card-talk").scrollIntoView({ block: "center", behavior: "instant" });
    }
    await runSearch();
    if (deep.session) openSession(deep.session, deep.turn);
  }

  init();
})();
