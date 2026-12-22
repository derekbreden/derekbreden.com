(() => {
  "use strict";

  const API_BASE = "/transcripts/api";
  const FALLBACK_STATS = "stats.json";
  const RUNTIME_SERIES = [
    { key: "claude", label: "Claude", color: "#d97757" },
    { key: "codex", label: "Codex", color: "#1d63b8" },
    { key: "antigravity", label: "Antigravity", color: "#167a5b" },
    { key: "other", label: "Other", color: "#8d877a" },
  ];

  const state = {
    stats: null,
    q: "",
    repo: "",
    runtime: "",
    month: "",
    hour: "",
    expletive: "",
    scope: "all",
    subagents: true,
    sort: "newest",
    offset: 0,
    limit: 25,
    total: 0,
    mode: "sessions",
    items: [],
    loading: false,
    apiAvailable: true,
    readerSession: null,
    readerOffset: 0,
    readerTotal: 0,
    readerTargetSeq: null,
    quoteIndex: 0,
  };

  const $ = (id) => document.getElementById(id);
  const tipEl = $("tip");
  const readerEl = $("reader");

  function fmtNum(n) {
    return Number(n || 0).toLocaleString("en-US");
  }
  function fmtCompact(n) {
    const v = Number(n || 0);
    if (v >= 1_000_000) return `${(v / 1_000_000).toFixed(2)}M`;
    if (v >= 1_000) return `${Math.round(v / 1_000)}k`;
    return String(v);
  }
  function fmtHour(h) {
    const n = Number(h);
    if (n === 0) return "12 AM";
    if (n === 12) return "12 PM";
    return n < 12 ? `${n} AM` : `${n - 12} PM`;
  }
  function fmtHourShort(h) {
    const n = Number(h);
    if (n === 0) return "12a";
    if (n === 12) return "12p";
    return n < 12 ? `${n}a` : `${n - 12}p`;
  }
  function fmtDate(ts) {
    return ts ? String(ts).slice(0, 10) : "";
  }

  function showTip(evt, text) {
    tipEl.textContent = text;
    tipEl.hidden = false;
    const x = Math.min(window.innerWidth - tipEl.offsetWidth - 12, evt.clientX + 12);
    const y = Math.max(8, evt.clientY - tipEl.offsetHeight - 10);
    tipEl.style.left = `${Math.max(8, x)}px`;
    tipEl.style.top = `${y}px`;
  }
  function hideTip() {
    tipEl.hidden = true;
  }

  function readUrlState() {
    const p = new URLSearchParams(window.location.search);
    state.q = p.get("q") || "";
    state.repo = p.get("repo") || "";
    state.runtime = p.get("runtime") || "";
    state.month = p.get("month") || "";
    state.hour = p.get("hour") || "";
    state.expletive = p.get("expletive") || "";
    state.scope = p.get("scope") === "human" ? "human" : "all";
    state.subagents = p.get("subagents") !== "0";
    state.sort = p.get("sort") || (state.q ? "relevance" : "newest");
    const sess = p.get("session");
    const turn = p.get("turn");
    return { session: sess, turn: turn ? Number(turn) : null };
  }

  function writeUrlState(push = false) {
    const p = new URLSearchParams();
    if (state.q) p.set("q", state.q);
    if (state.repo) p.set("repo", state.repo);
    if (state.runtime) p.set("runtime", state.runtime);
    if (state.month) p.set("month", state.month);
    if (state.hour !== "") p.set("hour", state.hour);
    if (state.expletive) p.set("expletive", state.expletive);
    if (state.scope === "human") p.set("scope", "human");
    if (!state.subagents) p.set("subagents", "0");
    if (state.sort && state.sort !== (state.q ? "relevance" : "newest")) p.set("sort", state.sort);
    if (state.readerSession) p.set("session", state.readerSession);
    if (state.readerSession && state.readerTargetSeq) p.set("turn", String(state.readerTargetSeq));
    const qs = p.toString();
    const url = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
    if (push) history.pushState(null, "", url);
    else history.replaceState(null, "", url);
  }

  function syncControls() {
    $("q").value = state.q;
    document.querySelectorAll(".seg button").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.scope === state.scope));
    });
    $("toggle-subagents").setAttribute("aria-pressed", String(state.subagents));
    const sortSel = $("sort-select");
    const relOpt = sortSel.querySelector('option[value="relevance"]');
    const turnOpt = sortSel.querySelector('option[value="turns"]');
    const colOpt = sortSel.querySelector('option[value="colorful"]');
    const isTurnMode = Boolean(state.q || state.expletive || state.hour !== "" || state.scope === "human");
    relOpt.hidden = !state.q;
    turnOpt.hidden = isTurnMode;
    colOpt.hidden = isTurnMode;
    if (!state.q && state.sort === "relevance") state.sort = "newest";
    if (isTurnMode && (state.sort === "turns" || state.sort === "colorful")) state.sort = "newest";
    sortSel.value = state.sort;
  }

  // --- SVG Chart Renderers ---
  function svgEl(tag, attrs = {}) {
    const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
    return el;
  }

  function renderTicker(s) {
    $("stat-sessions").textContent = fmtNum(s.totals.sessions);
    $("stat-streak").textContent = `${s.totals.streak_days}d`;
    $("stat-ratio").textContent = `${s.totals.ratio}×`;
    $("stat-polite").textContent = `${s.expletives.polite_ratio}:1`;
    if (s.built_at) {
      $("foot-updated").textContent = `Updated ${fmtDate(s.built_at)}`;
    }
  }

  function renderSwearJar(s) {
    const exp = s.expletives;
    const fams = exp.families || [];
    const total = exp.total || 1;
    $("badge-polite").textContent = `${exp.polite_ratio} "PLEASE" : 1`;
    $("badge-polite").onclick = () => {
      state.expletive = state.expletive === "any" ? "" : "any";
      applyFilter(true);
    };

    const size = 182;
    const cx = size / 2;
    const cy = size / 2;
    const rOut = 80;
    const rIn = 46;
    const svg = svgEl("svg", { viewBox: `0 0 ${size} ${size}`, width: size, height: size, role: "img", "aria-label": "Expletive breakdown" });

    let angle = -Math.PI / 2;
    const activeFam = state.expletive && state.expletive !== "any" ? state.expletive : "";

    fams.forEach((f) => {
      const frac = f.count / total;
      const a0 = angle;
      const a1 = angle + frac * Math.PI * 2;
      const mid = (a0 + a1) / 2;
      angle = a1;

      const isActive = activeFam === f.key;
      const pop = isActive ? 7 : 0;
      const ox = Math.cos(mid) * pop;
      const oy = Math.sin(mid) * pop;
      const ro = rOut + (isActive ? 2 : 0);
      const x0 = cx + ox + ro * Math.cos(a0);
      const y0 = cy + oy + ro * Math.sin(a0);
      const x1 = cx + ox + ro * Math.cos(a1);
      const y1 = cy + oy + ro * Math.sin(a1);
      const ix1 = cx + ox + rIn * Math.cos(a1);
      const iy1 = cy + oy + rIn * Math.sin(a1);
      const ix0 = cx + ox + rIn * Math.cos(a0);
      const iy0 = cy + oy + rIn * Math.sin(a0);
      const large = a1 - a0 > Math.PI ? 1 : 0;

      const d = `M ${x0.toFixed(2)} ${y0.toFixed(2)} A ${ro} ${ro} 0 ${large} 1 ${x1.toFixed(2)} ${y1.toFixed(2)} L ${ix1.toFixed(2)} ${iy1.toFixed(2)} A ${rIn} ${rIn} 0 ${large} 0 ${ix0.toFixed(2)} ${iy0.toFixed(2)} Z`;
      const path = svgEl("path", {
        d,
        fill: f.color,
        stroke: "var(--ink)",
        "stroke-width": "1.8",
        class: "slice-path",
        opacity: activeFam && !isActive ? "0.4" : "1",
      });
      path.addEventListener("mousemove", (e) => showTip(e, `${f.label}: ${f.count} (${f.detail})`));
      path.addEventListener("mouseleave", hideTip);
      path.addEventListener("click", () => {
        state.expletive = state.expletive === f.key ? "" : f.key;
        applyFilter(true);
      });
      svg.appendChild(path);
    });

    const selectedObj = fams.find((f) => f.key === activeFam);
    const centerTop = svgEl("text", {
      x: cx,
      y: cy - 3,
      "text-anchor": "middle",
      "font-family": "Plex Mono, monospace",
      "font-weight": "700",
      "font-size": "25",
      fill: "currentColor",
    });
    centerTop.textContent = selectedObj ? String(selectedObj.count) : String(exp.total);
    const centerSub = svgEl("text", {
      x: cx,
      y: cy + 15,
      "text-anchor": "middle",
      "font-family": "Plex Mono, monospace",
      "font-size": "10.5",
      fill: "var(--dim)",
    });
    centerSub.textContent = selectedObj ? selectedObj.label : `${exp.per_1k_words}/1k words`;
    svg.appendChild(centerTop);
    svg.appendChild(centerSub);

    const slot = $("chart-swear");
    slot.replaceChildren(svg);

    // Legend buttons
    const leg = $("swear-legend");
    leg.replaceChildren();
    fams.forEach((f) => {
      const li = document.createElement("li");
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "leg-btn";
      btn.setAttribute("aria-pressed", String(state.expletive === f.key));
      btn.innerHTML = `<span class="swatch" style="background:${f.color}"></span><span></span><span class="leg-count"></span>`;
      btn.children[1].textContent = f.label;
      btn.children[2].textContent = String(f.count);
      btn.addEventListener("click", () => {
        state.expletive = state.expletive === f.key ? "" : f.key;
        applyFilter(true);
      });
      li.appendChild(btn);
      leg.appendChild(li);
    });

    // Sample quote bubble
    const quotesMap = exp.sample_quotes || {};
    const list = (activeFam && quotesMap[activeFam] && quotesMap[activeFam].length) ? quotesMap[activeFam] : (quotesMap.all || []);
    const qBtn = $("swear-quote");
    if (list.length) {
      const q = list[state.quoteIndex % list.length];
      $("swear-quote-text").textContent = `“${q.text}”`;
      $("swear-quote-cite").textContent = `${q.repo} · ${q.runtime} · ${q.date}`;
      qBtn.hidden = false;
      qBtn.onclick = () => openSession(q.session_id, q.seq);
    } else {
      qBtn.hidden = true;
    }
  }

  function renderHourlyChart(s) {
    const hours = s.by_hour || [];
    const maxV = Math.max(1, ...hours.map((h) => h.turns));
    const peakH = s.peak_turn_hour ?? 23;
    const swearH = s.expletives.peak_hour_ct ?? 1;
    $("badge-hour").textContent = `PEAK ${fmtHour(peakH)}`;

    const w = 520;
    const h = 166;
    const padL = 8, padR = 8, padT = 14, padB = 24;
    const cw = w - padL - padR;
    const ch = h - padT - padB;
    const bw = cw / 24;

    const svg = svgEl("svg", { viewBox: `0 0 ${w} ${h}`, role: "img", "aria-label": "Messages by hour in Central Time" });
    // Night band (0..2 and 21..23)
    svg.appendChild(svgEl("rect", { x: padL, y: padT, width: bw * 3, height: ch, fill: "var(--night-band)", rx: 3 }));
    svg.appendChild(svgEl("rect", { x: padL + bw * 21, y: padT, width: bw * 3, height: ch, fill: "var(--night-band)", rx: 3 }));

    [0.33, 0.66].forEach((f) => {
      const gy = padT + ch * (1 - f);
      svg.appendChild(svgEl("line", { x1: padL, y1: gy, x2: w - padR, y2: gy, stroke: "currentColor", opacity: "0.12", "stroke-dasharray": "3 3" }));
    });

    hours.forEach((item, i) => {
      const bh = Math.max(3, (item.turns / maxV) * ch);
      const x = padL + i * bw + 2;
      const y = padT + ch - bh;
      const isSelected = state.hour !== "" && Number(state.hour) === i;
      let fill = "var(--blue)";
      if (i === swearH) fill = "var(--red)";
      if (i === peakH) fill = "var(--ink)";
      if (isSelected) fill = "var(--gold)";

      const rect = svgEl("rect", {
        x: x.toFixed(1),
        y: y.toFixed(1),
        width: (bw - 4).toFixed(1),
        height: bh.toFixed(1),
        rx: 2,
        fill,
        stroke: isSelected ? "var(--ink)" : "none",
        "stroke-width": isSelected ? "1.8" : "0",
        opacity: state.hour !== "" && !isSelected ? "0.35" : "1",
        class: "bar-hit",
      });
      const rate = item.turns ? ((item.expletives / item.turns) * 100).toFixed(1) : "0.0";
      rect.addEventListener("mousemove", (e) => showTip(e, `${fmtHour(i)}: ${fmtNum(item.turns)} prompts · ${item.expletives} swears (${rate}%)`));
      rect.addEventListener("mouseleave", hideTip);
      rect.addEventListener("click", () => {
        state.hour = state.hour === String(i) ? "" : String(i);
        applyFilter(true);
      });
      svg.appendChild(rect);
    });

    [0, 6, 12, 18, 23].forEach((hr) => {
      const t = svgEl("text", {
        x: (padL + (hr + 0.5) * bw).toFixed(1),
        y: h - 5,
        "text-anchor": "middle",
        "font-family": "Plex Mono, monospace",
        "font-size": "10.5",
        fill: "var(--dim)",
      });
      t.textContent = fmtHourShort(hr);
      svg.appendChild(t);
    });

    $("chart-hour").replaceChildren(svg);
    const foot = $("foot-hour");
    foot.replaceChildren();
    const l = document.createElement("span");
    l.textContent = `9 PM–2 AM: ${s.night_pct}%`;
    const r = document.createElement("span");
    r.className = "hot";
    r.textContent = `${fmtHour(swearH)}: ${s.expletives.peak_hour_rate}% swear rate`;
    foot.append(l, r);
  }

  function renderMonthlyChart(s) {
    const months = s.by_month || [];
    const maxV = Math.max(1, ...months.map((m) => m.total));
    const lastM = months[months.length - 1];
    const swarmRatio = lastM && lastM.main ? (lastM.subagents / lastM.main).toFixed(1) : "0";
    $("badge-month").textContent = `${swarmRatio}× SWARMS IN ${lastM ? lastM.label.toUpperCase() : ""}`;

    // Runtime legend filter buttons
    const leg = $("runtime-legend");
    leg.replaceChildren();
    RUNTIME_SERIES.forEach((rt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "rt-btn";
      btn.setAttribute("aria-pressed", String(state.runtime === rt.key));
      btn.innerHTML = `<span class="swatch" style="background:${rt.color}"></span><span></span>`;
      btn.children[1].textContent = rt.label;
      btn.addEventListener("click", () => {
        state.runtime = state.runtime === rt.key ? "" : rt.key;
        applyFilter(true);
      });
      leg.appendChild(btn);
    });

    const w = 520;
    const h = 166;
    const padL = 10, padR = 10, padT = 18, padB = 24;
    const cw = w - padL - padR;
    const ch = h - padT - padB;
    const slot = cw / Math.max(1, months.length);
    const bw = Math.min(36, slot * 0.62);

    const svg = svgEl("svg", { viewBox: `0 0 ${w} ${h}`, role: "img", "aria-label": "Sessions per month by harness" });
    [0.33, 0.66, 1].forEach((f) => {
      const gy = padT + ch * (1 - f);
      svg.appendChild(svgEl("line", { x1: padL, y1: gy, x2: w - padR, y2: gy, stroke: "currentColor", opacity: "0.11", "stroke-dasharray": "3 3" }));
    });

    months.forEach((m, i) => {
      const cx = padL + (i + 0.5) * slot;
      const x = cx - bw / 2;
      const mSelected = state.month === m.month;
      const dimMonth = Boolean(state.month && !mSelected);
      let acc = 0;

      const g = svgEl("g", { class: "bar-hit", opacity: dimMonth ? "0.35" : "1" });
      RUNTIME_SERIES.forEach((rt) => {
        const val = m[rt.key] || 0;
        if (val <= 0) return;
        const dimRt = Boolean(state.runtime && state.runtime !== rt.key);
        const y0 = padT + ch - ((acc + val) / maxV) * ch;
        const bh = Math.max(2, (val / maxV) * ch);
        g.appendChild(svgEl("rect", {
          x: x.toFixed(1),
          y: y0.toFixed(1),
          width: bw.toFixed(1),
          height: bh.toFixed(1),
          rx: 1.5,
          fill: rt.color,
          opacity: dimRt ? "0.25" : "1",
        }));
        acc += val;
      });

      if (mSelected && acc > 0) {
        const yTop = padT + ch - (acc / maxV) * ch;
        g.appendChild(svgEl("rect", {
          x: (x - 2).toFixed(1),
          y: (yTop - 2).toFixed(1),
          width: (bw + 4).toFixed(1),
          height: ((acc / maxV) * ch + 4).toFixed(1),
          rx: 3,
          fill: "none",
          stroke: "var(--ink)",
          "stroke-width": "2",
        }));
      }

      if (acc > 0) {
        const num = svgEl("text", {
          x: cx.toFixed(1),
          y: (padT + ch - (acc / maxV) * ch - 4).toFixed(1),
          "text-anchor": "middle",
          "font-family": "Plex Mono, monospace",
          "font-size": "9.5",
          fill: "var(--dim)",
        });
        num.textContent = fmtNum(acc);
        g.appendChild(num);
      }

      // Invisible hit target across the column so short months are easy to click
      g.appendChild(svgEl("rect", { x: (cx - slot / 2).toFixed(1), y: padT, width: slot.toFixed(1), height: ch + padB, fill: "transparent" }));
      g.addEventListener("mousemove", (e) => {
        showTip(e, `${m.month}: ${fmtNum(m.total)} (${fmtNum(m.main)} main · ${fmtNum(m.subagents)} subagents)`);
      });
      g.addEventListener("mouseleave", hideTip);
      g.addEventListener("click", () => {
        state.month = state.month === m.month ? "" : m.month;
        applyFilter(true);
      });
      svg.appendChild(g);

      const lbl = svgEl("text", {
        x: cx.toFixed(1),
        y: h - 5,
        "text-anchor": "middle",
        "font-family": "Plex Mono, monospace",
        "font-size": "10.5",
        fill: mSelected ? "var(--ink)" : "var(--dim)",
        "font-weight": mSelected ? "700" : "400",
      });
      lbl.textContent = m.label;
      svg.appendChild(lbl);
    });

    $("chart-month").replaceChildren(svg);
  }

  function renderRepoBars(s) {
    const repos = (s.by_repo || []).slice(0, 7);
    const maxV = Math.max(1, ...repos.map((r) => r.sessions));
    $("badge-repo").textContent = `${s.totals.repos} REPOS`;

    const wrap = $("chart-repo");
    wrap.replaceChildren();
    repos.forEach((r) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "repo-btn";
      btn.setAttribute("aria-pressed", String(state.repo === r.repo));
      const pct = Math.max(2.5, (r.sessions / maxV) * 100);
      btn.innerHTML = `<span class="repo-name"></span><span class="repo-track"><span class="repo-fill" style="width:${pct.toFixed(1)}%"></span></span><span class="repo-val"></span>`;
      btn.children[0].textContent = r.repo;
      btn.children[2].textContent = fmtNum(r.sessions);
      btn.addEventListener("mousemove", (e) => {
        showTip(e, `${r.repo}: ${fmtNum(r.sessions)} sessions (${fmtNum(r.main)} main · ${fmtCompact(r.words)} words)`);
      });
      btn.addEventListener("mouseleave", hideTip);
      btn.addEventListener("click", () => {
        state.repo = state.repo === r.repo ? "" : r.repo;
        applyFilter(true);
      });
      wrap.appendChild(btn);
    });
  }

  function renderMeters(s) {
    const hw = s.totals.human_words || 0;
    const aw = s.totals.assistant_words || 0;
    const totW = Math.max(1, hw + aw);
    $("meter-words-nums").innerHTML = `<strong>${fmtCompact(hw)}</strong> Derek · <strong>${fmtCompact(aw)}</strong> AI`;
    $("meter-words-track").innerHTML =
      `<span class="meter-seg" style="width:${(hw / totW * 100).toFixed(1)}%;background:var(--gold)"></span>` +
      `<span class="meter-seg" style="width:${(aw / totW * 100).toFixed(1)}%;background:var(--blue)"></span>`;

    const ms = s.totals.main_sessions || 0;
    const ss = s.totals.subagents || 0;
    const totS = Math.max(1, ms + ss);
    $("meter-agents-nums").innerHTML = `<strong>${fmtNum(ms)}</strong> main · <strong>${fmtNum(ss)}</strong> subagents`;
    $("meter-agents-track").innerHTML =
      `<span class="meter-seg" style="width:${(ms / totS * 100).toFixed(1)}%;background:var(--ink)"></span>` +
      `<span class="meter-seg" style="width:${(ss / totS * 100).toFixed(1)}%;background:var(--green)"></span>`;
  }

  function renderCharts() {
    if (!state.stats) return;
    renderTicker(state.stats);
    renderSwearJar(state.stats);
    renderHourlyChart(state.stats);
    renderMonthlyChart(state.stats);
    renderRepoBars(state.stats);
    renderMeters(state.stats);
  }

  function renderChips() {
    const wrap = $("active-chips");
    wrap.replaceChildren();
    const list = [];
    if (state.q) list.push({ label: `“${state.q}”`, clear: () => { state.q = ""; } });
    if (state.repo) list.push({ label: `repo: ${state.repo}`, clear: () => { state.repo = ""; } });
    if (state.runtime) list.push({ label: `harness: ${state.runtime}`, clear: () => { state.runtime = ""; } });
    if (state.month) list.push({ label: `month: ${state.month}`, clear: () => { state.month = ""; } });
    if (state.hour !== "") list.push({ label: `hour: ${fmtHour(state.hour)}`, clear: () => { state.hour = ""; } });
    if (state.expletive) list.push({ label: `swear: ${state.expletive}`, clear: () => { state.expletive = ""; } });

    list.forEach((c) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "chip";
      b.textContent = `${c.label} ×`;
      b.onclick = () => {
        c.clear();
        applyFilter(false);
      };
      wrap.appendChild(b);
    });
    if (list.length > 1) {
      const clr = document.createElement("button");
      clr.type = "button";
      clr.className = "chip chip-clear";
      clr.textContent = "Clear all";
      clr.onclick = () => {
        state.q = "";
        state.repo = "";
        state.runtime = "";
        state.month = "";
        state.hour = "";
        state.expletive = "";
        applyFilter(false);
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
          if (part) el.appendChild(document.createTextNode(part));
          return;
        }
        const close = part.indexOf("\u001f");
        if (close === -1) {
          el.appendChild(document.createTextNode(part));
        } else {
          const mark = document.createElement("mark");
          mark.textContent = part.slice(0, close);
          el.appendChild(mark);
          const rest = part.slice(close + 1);
          if (rest) el.appendChild(document.createTextNode(rest));
        }
      });
      return;
    }
    if (state.expletive) {
      let last = 0;
      EXP_HIGHLIGHT_RE.lastIndex = 0;
      let m;
      while ((m = EXP_HIGHLIGHT_RE.exec(str)) !== null) {
        if (m.index > last) el.appendChild(document.createTextNode(str.slice(last, m.index)));
        const mark = document.createElement("mark");
        mark.textContent = m[0];
        el.appendChild(mark);
        last = m.index + m[0].length;
      }
      if (last < str.length) el.appendChild(document.createTextNode(str.slice(last)));
      return;
    }
    el.appendChild(document.createTextNode(str));
  }

  function renderResults(append = false) {
    const wrap = $("results");
    if (!append) wrap.replaceChildren();

    if (!state.apiAvailable) {
      $("result-count").textContent = "RETRYING…";
      const empty = document.createElement("div");
      empty.className = "empty-state";
      const msg = document.createElement("div");
      msg.textContent = "Search server is updating — try again in a moment.";
      const retry = document.createElement("button");
      retry.type = "button";
      retry.className = "btn-more";
      retry.style.marginTop = "12px";
      retry.textContent = "RETRY";
      retry.onclick = () => runSearch(false, 0);
      empty.append(msg, retry);
      wrap.appendChild(empty);
      $("btn-more").hidden = true;
      return;
    }

    const unit = state.mode === "turns" ? (state.total === 1 ? "match" : "matches") : (state.total === 1 ? "session" : "sessions");
    $("result-count").textContent = `${fmtNum(state.total)} ${unit}`;

    if (!state.items.length) {
      const empty = document.createElement("div");
      empty.className = "empty-state";
      empty.textContent = "No matching transcripts.";
      wrap.appendChild(empty);
      $("btn-more").hidden = true;
      return;
    }

    const startIdx = append ? wrap.children.length : 0;
    const frag = document.createDocumentFragment();

    for (let i = startIdx; i < state.items.length; i++) {
      const item = state.items[i];
      if (state.mode === "sessions") {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "session-row";
        btn.onclick = () => openSession(item.id, null);

        const dt = document.createElement("span");
        dt.className = "r-date";
        dt.textContent = fmtDate(item.started_at);

        const rp = document.createElement("span");
        rp.className = "r-repo";
        rp.textContent = item.repo;

        const rt = document.createElement("span");
        rt.className = "r-rt";
        rt.textContent = item.runtime;

        const tt = document.createElement("span");
        tt.className = "r-title";
        tt.textContent = item.title;

        const mt = document.createElement("span");
        mt.className = "r-meta";
        if (item.is_subagent) {
          const sp = document.createElement("span");
          sp.className = "pill-sub";
          sp.textContent = "sub";
          mt.appendChild(sp);
        }
        if (item.expletive_count > 0) {
          const sw = document.createElement("span");
          sw.className = "pill-swear";
          sw.textContent = `#! ${item.expletive_count}`;
          mt.appendChild(sw);
        }
        const tc = document.createElement("span");
        tc.textContent = `${fmtNum(item.turn_count)}t`;
        mt.appendChild(tc);

        btn.append(dt, rp, rt, tt, mt);
        frag.appendChild(btn);
      } else {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "turn-hit";
        btn.onclick = () => openSession(item.session_id, item.seq);

        const top = document.createElement("div");
        top.className = "hit-top";

        const role = document.createElement("span");
        role.className = `hit-role${item.is_human ? " you" : ""}`;
        role.textContent = item.is_human ? "DEREK" : (item.role === "assistant" ? item.runtime.toUpperCase() : item.origin.toUpperCase());

        const rp = document.createElement("span");
        rp.className = "r-repo";
        rp.textContent = item.repo;

        const dt = document.createElement("span");
        dt.textContent = fmtDate(item.timestamp) + (item.hour_ct != null ? ` · ${fmtHour(item.hour_ct)}` : "");

        const tt = document.createElement("span");
        tt.className = "hit-title";
        tt.textContent = item.session_title;

        top.append(role, rp, dt, tt);
        if (item.expletives && item.expletives.length) {
          const sw = document.createElement("span");
          sw.className = "pill-swear";
          sw.textContent = item.expletives.join(", ");
          top.appendChild(sw);
        }

        const snip = document.createElement("div");
        snip.className = "hit-snippet";
        appendMarkedSnippet(snip, item.snippet);

        btn.append(top, snip);
        frag.appendChild(btn);
      }
    }

    wrap.appendChild(frag);
    $("btn-more").hidden = state.items.length >= state.total;
  }

  let searchSeq = 0;
  let retryTimer = null;
  async function runSearch(append = false, attempt = 0) {
    clearTimeout(retryTimer);
    const mySeq = ++searchSeq;
    state.loading = true;
    const p = new URLSearchParams();
    if (state.q) p.set("q", state.q);
    if (state.repo) p.set("repo", state.repo);
    if (state.runtime) p.set("runtime", state.runtime);
    if (state.month) p.set("month", state.month);
    if (state.hour !== "") p.set("hour", state.hour);
    if (state.expletive) p.set("expletive", state.expletive);
    if (state.scope === "human") p.set("scope", "human");
    if (!state.subagents) p.set("subagents", "0");
    if (state.sort) p.set("sort", state.sort);
    p.set("limit", String(state.limit));
    p.set("offset", String(append ? state.items.length : 0));

    try {
      const resp = await fetch(`${API_BASE}/search?${p.toString()}`);
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      if (mySeq !== searchSeq) return;
      state.apiAvailable = true;
      state.mode = data.mode;
      state.total = data.total;
      if (append) {
        state.items = state.items.concat(data.items || []);
      } else {
        state.items = data.items || [];
      }
      renderResults(append);
    } catch (_err) {
      if (mySeq !== searchSeq) return;
      state.apiAvailable = false;
      state.items = [];
      state.total = 0;
      renderResults(false);
      if (attempt < 3) {
        retryTimer = setTimeout(() => runSearch(false, attempt + 1), 3000);
      }
    } finally {
      if (mySeq === searchSeq) state.loading = false;
    }
  }

  function applyFilter(scrollToArchive = false) {
    syncControls();
    renderCharts();
    renderChips();
    writeUrlState(false);
    runSearch(false);
    if (scrollToArchive) {
      const el = $("archive");
      const rect = el.getBoundingClientRect();
      if (rect.top > window.innerHeight * 0.78) {
        el.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }
  }

  // --- Transcript Reader ---
  function renderMessageBody(container, text) {
    // Split fenced code blocks cleanly using DOM nodes (never innerHTML).
    const parts = String(text || "").split(/```(?:[a-zA-Z0-9_-]*\n)?/);
    parts.forEach((part, idx) => {
      if (!part) return;
      if (idx % 2 === 1) {
        const pre = document.createElement("pre");
        pre.textContent = part.replace(/\n$/, "");
        container.appendChild(pre);
      } else {
        container.appendChild(document.createTextNode(part));
      }
    });
  }

  async function openSession(id, targetSeq = null, append = false) {
    if (!id) return;
    if (!append) {
      state.readerSession = id;
      state.readerTargetSeq = targetSeq;
      state.readerOffset = 0;
      writeUrlState(true);
      $("reader-title").textContent = "Loading…";
      $("reader-badges").replaceChildren();
      $("reader-rel").hidden = true;
      $("reader-body").replaceChildren();
      $("reader-foot").hidden = true;
      if (!readerEl.open) readerEl.showModal();
    }

    const limit = 200;
    const offset = append ? state.readerOffset : 0;
    try {
      const resp = await fetch(`${API_BASE}/session?id=${encodeURIComponent(id)}&offset=${offset}&limit=${limit}`);
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      if (state.readerSession !== id) return;

      if (!append) {
        const s = data.session;
        $("reader-title").textContent = s.title;
        const badges = $("reader-badges");
        badges.replaceChildren();
        [s.repo, s.runtime, fmtDate(s.started_at), s.model, `${fmtNum(s.turn_count)} ${s.turn_count === 1 ? "turn" : "turns"}`]
          .filter(Boolean)
          .forEach((txt) => {
            const sp = document.createElement("span");
            sp.textContent = txt;
            badges.appendChild(sp);
          });

        const rel = $("reader-rel");
        rel.replaceChildren();
        let hasRel = false;
        if (data.parent) {
          hasRel = true;
          const lbl = document.createElement("span");
          lbl.textContent = "Parent:";
          const a = document.createElement("button");
          a.type = "button";
          a.className = "rel-link";
          a.textContent = `↑ ${data.parent.title}`;
          a.onclick = () => openSession(data.parent.id, null);
          rel.append(lbl, a);
        }
        if (data.children && data.children.length) {
          hasRel = true;
          const lbl = document.createElement("span");
          lbl.textContent = `Subagents (${data.children.length}):`;
          rel.appendChild(lbl);
          data.children.slice(0, 12).forEach((c) => {
            const a = document.createElement("button");
            a.type = "button";
            a.className = "rel-link";
            a.textContent = c.title.slice(0, 42);
            a.onclick = () => openSession(c.id, null);
            rel.appendChild(a);
          });
        }
        rel.hidden = !hasRel;
      }

      const body = $("reader-body");
      const frag = document.createDocumentFragment();
      let targetEl = null;

      (data.turns || []).forEach((t) => {
        const card = document.createElement("article");
        card.className = `msg${t.is_human ? " human" : ""}`;
        card.id = `turn-${t.seq}`;
        if (targetSeq != null && t.seq === targetSeq) {
          card.classList.add("target");
          targetEl = card;
        }

        const head = document.createElement("div");
        head.className = "msg-head";
        const role = document.createElement("span");
        role.className = "msg-role";
        if (t.is_human) role.textContent = "DEREK";
        else if (t.role === "assistant") role.textContent = (data.session.runtime || "AI").toUpperCase();
        else role.textContent = (t.origin || t.role).replace("_", " ").toUpperCase();
        const meta = document.createElement("span");
        meta.textContent = `#${t.seq}` + (t.timestamp ? ` · ${fmtDate(t.timestamp)}` : "") + (t.hour_ct != null ? ` ${fmtHour(t.hour_ct)}` : "");
        head.append(role, meta);

        const txt = document.createElement("div");
        txt.className = "msg-text";
        renderMessageBody(txt, t.text);

        card.append(head, txt);
        frag.appendChild(card);
      });

      body.appendChild(frag);
      state.readerOffset = offset + (data.turns || []).length;
      state.readerTotal = data.total_turns || state.readerOffset;
      $("reader-foot").hidden = state.readerOffset >= state.readerTotal;

      if (targetEl) {
        targetEl.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    } catch (_err) {
      $("reader-title").textContent = "Could not load session";
    }
  }

  function closeReader() {
    if (readerEl.open) readerEl.close();
    state.readerSession = null;
    state.readerTargetSeq = null;
    writeUrlState(false);
  }

  // --- Wire UI events ---
  $("search-form").addEventListener("submit", (e) => {
    e.preventDefault();
    state.q = $("q").value.trim();
    if (state.q && state.sort === "newest") state.sort = "relevance";
    applyFilter(true);
  });

  let debounceTimer = null;
  $("q").addEventListener("input", () => {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      const next = $("q").value.trim();
      if (next !== state.q) {
        state.q = next;
        if (state.q && state.sort === "newest") state.sort = "relevance";
        applyFilter(false);
      }
    }, 220);
  });

  document.querySelectorAll(".seg button").forEach((b) => {
    b.addEventListener("click", () => {
      state.scope = b.dataset.scope;
      applyFilter(false);
    });
  });

  $("toggle-subagents").addEventListener("click", () => {
    state.subagents = !state.subagents;
    applyFilter(false);
  });

  $("sort-select").addEventListener("change", (e) => {
    state.sort = e.target.value;
    applyFilter(false);
  });

  $("btn-more").addEventListener("click", () => runSearch(true));
  $("reader-close").addEventListener("click", closeReader);
  $("reader-more").addEventListener("click", () => openSession(state.readerSession, null, true));
  $("reader-copy").addEventListener("click", () => {
    navigator.clipboard?.writeText(window.location.href).then(() => {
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
    runSearch(false);
    if (deep.session) openSession(deep.session, deep.turn);
    else if (readerEl.open) readerEl.close();
  });

  async function init() {
    const deep = readUrlState();
    syncControls();
    renderChips();

    // Load live stats from door API, falling back immediately to static stats.json.
    try {
      const resp = await fetch(`${API_BASE}/stats`);
      if (resp.ok) state.stats = await resp.json();
    } catch (_err) {
      // Fallback below
    }
    if (!state.stats) {
      try {
        const resp = await fetch(FALLBACK_STATS);
        if (resp.ok) state.stats = await resp.json();
      } catch (_err) {}
    }

    renderCharts();
    await runSearch(false);
    if (deep.session) {
      openSession(deep.session, deep.turn);
    }
  }

  init();
})();
