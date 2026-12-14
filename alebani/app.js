/* alebani — app shell: storage, sign-in, home, progress. Lessons live in lesson.js. */
const App = (() => {
  const AVATARS = ["🦊", "🐼", "🦉", "🐸", "🦁", "🐨", "🐯", "🐧", "🦋", "🐙", "🦄", "🐢"];
  const BADGES = [
    { id: "first", icon: "🎯", name: "First step", desc: "Finish a lesson", ok: (p, s) => s.lessons >= 1 },
    { id: "s3", icon: "🔥", name: "On fire", desc: "3-day streak", ok: p => p.bestStreak >= 3 },
    { id: "s7", icon: "⚡", name: "Unstoppable", desc: "7-day streak", ok: p => p.bestStreak >= 7 },
    { id: "perf", icon: "🌟", name: "Flawless", desc: "A 3-star lesson", ok: (p, s) => s.perfect >= 1 },
    { id: "talk", icon: "🗣️", name: "Chatterbox", desc: "50 speaking reps", ok: (p, s) => s.reps >= 50 },
    { id: "w100", icon: "📚", name: "Wordsmith", desc: "Learn 100 words", ok: (p, s) => learnedCount(s) >= 100 },
    { id: "c10", icon: "💥", name: "On a roll", desc: "10-answer combo", ok: p => p.bestCombo >= 10 },
    { id: "lv1", icon: "🏆", name: "Level up", desc: "Clear Level 0", ok: (p, s, c) => c.levels[0].units.every(u => s.units[u.id]) },
    { id: "xp1k", icon: "💎", name: "1,000 XP", desc: "Earn 1,000 XP", ok: p => p.xp >= 1000 },
    { id: "poly", icon: "🌍", name: "Polyglot", desc: "Study both languages", ok: p => p.langs.de.lessons > 0 && p.langs.sq.lessons > 0 }
  ];

  const state = { profile: null, prog: null, view: "home", tab: "learn" };
  const $ = (s, r = document) => r.querySelector(s);
  const root = () => $("#root");
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const today = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const COURSE = () => COURSES[state.prog.lang];
  const L = () => state.prog.langs[state.prog.lang];

  /* ---------------- storage ---------------- */
  const Store = {
    profiles() { try { return JSON.parse(localStorage.getItem("ab_profiles") || "[]"); } catch (e) { return []; } },
    saveProfiles(l) { localStorage.setItem("ab_profiles", JSON.stringify(l)); },
    blankLang() { return { units: {}, words: {}, reps: 0, lessons: 0, perfect: 0, right: 0, total: 0 }; },
    blank() { return { xp: 0, streak: 0, bestStreak: 0, lastActive: null, goal: 50, lang: "de", history: {}, badges: [], bestCombo: 0, langs: { de: this.blankLang(), sq: this.blankLang() } }; },
    load(id) {
      try {
        const raw = JSON.parse(localStorage.getItem("ab_prog_" + id));
        const b = this.blank();
        return raw ? { ...b, ...raw, langs: { de: { ...b.langs.de, ...(raw.langs || {}).de }, sq: { ...b.langs.sq, ...(raw.langs || {}).sq } } } : b;
      } catch (e) { return this.blank(); }
    },
    save() { if (state.profile) localStorage.setItem("ab_prog_" + state.profile.id, JSON.stringify(state.prog)); Sync.schedule(); }
  };

  function toast(msg) {
    const t = document.createElement("div"); t.className = "toast"; t.textContent = msg;
    $("#toasts").appendChild(t); setTimeout(() => t.remove(), 3200);
  }
  function confetti(n = 70) {
    const cols = ["#2f6bff", "#e4002b", "#ffb800", "#1fa463", "#af52de", "#00c7be"];
    for (let i = 0; i < n; i++) {
      const c = document.createElement("div"); c.className = "confetti";
      c.style.left = Math.random() * 100 + "vw"; c.style.background = cols[i % cols.length];
      c.style.animationDuration = 1.6 + Math.random() * 1.6 + "s"; c.style.animationDelay = Math.random() * .5 + "s";
      c.style.borderRadius = Math.random() > .5 ? "50%" : "3px";
      document.body.appendChild(c); setTimeout(() => c.remove(), 4200);
    }
  }
  function modal({ title, body, actions }) {
    const s = document.createElement("div"); s.className = "scrim";
    s.innerHTML = `<div class="modal"><h3>${title}</h3><p>${body}</p><div class="acts"></div></div>`;
    const acts = $(".acts", s);
    actions.forEach(a => { const b = document.createElement("button"); b.className = "btn " + (a.cls || ""); b.textContent = a.label; b.onclick = () => { s.remove(); a.fn && a.fn(); }; acts.appendChild(b); });
    s.onclick = e => { if (e.target === s) s.remove(); };
    document.body.appendChild(s);
  }

  /* ---------------- progress helpers ---------------- */
  const learnedCount = s => Object.values(s.words).filter(w => w.c >= 2 && w.c >= w.w).length;
  const flatUnits = c => c.levels.flatMap(l => l.units.map(u => ({ ...u, levelId: l.id })));
  function nextUnit(c, s) { return flatUnits(c).find(u => !s.units[u.id]) || null; }
  function levelPct(l, s) { return Math.round(l.units.reduce((a, u) => { const r = s.units[u.id]; return a + (r ? (r.tested ? 1 : (r.stars || 1) / 3) : 0); }, 0) / l.units.length * 100); }
  function todayXp() { return (state.prog.history[today()] || {}).xp || 0; }

  function logActivity({ xp = 0, reps = 0, lesson = 0 }) {
    const p = state.prog, d = today(), h = p.history[d] || (p.history[d] = { xp: 0, lessons: 0, reps: 0 });
    h.xp += xp; h.reps += reps; h.lessons += lesson; p.xp += xp;
    if (p.lastActive !== d) {
      const y = new Date(); y.setDate(y.getDate() - 1);
      p.streak = p.lastActive === today(y) ? p.streak + 1 : 1; p.lastActive = d;
      p.bestStreak = Math.max(p.bestStreak || 0, p.streak);
    }
  }
  function checkBadges() {
    const p = state.prog, s = L(), c = COURSE(), got = [];
    BADGES.forEach(b => { if (!p.badges.includes(b.id) && b.ok(p, s, c)) { p.badges.push(b.id); got.push(b); } });
    return got;
  }
  function liveStreak() {
    const p = state.prog, y = new Date(); y.setDate(y.getDate() - 1);
    return p.lastActive === today() || p.lastActive === today(y) ? p.streak : 0;
  }
  function weakWords() {
    const w = L().words;
    return Object.entries(w).filter(([, v]) => v.w > 0 && v.w >= v.c).sort((a, b) => (b[1].w - b[1].c) - (a[1].w - a[1].c)).slice(0, 12).map(e => e[0]);
  }

  /* ---------------- views ---------------- */
  function go(view) { state.view = view; render(); window.scrollTo(0, 0); }
  function render() {
    document.body.dataset.lang = state.prog ? state.prog.lang : "de";
    if (state.view === "welcome") return welcome();
    if (state.view === "home") return home();
    if (state.view === "lesson") return;
  }

  function welcome() {
    state.profile = null; state.prog = null;
    const ps = Store.profiles(); let av = AVATARS[0];
    root().innerHTML = `<div class="welcome view"><div class="welcome-in">
      <div class="mark"><i>alebani</i></div>
      <p class="tag">Learn German and Albanian by speaking out loud. Beautifully simple. Free. Private.</p>
      ${ps.length ? `<div class="profiles">${ps.map(p => { const pr = Store.load(p.id); return `<button class="tile" data-id="${p.id}"><div class="av">${p.avatar}</div><b>${esc(p.name)}</b><small>${pr.xp} XP · 🔥 ${pr.streak}</small></button>`; }).join("")}</div>` : ""}
      <div class="panel"><input class="field" id="nm" maxlength="20" placeholder="Your name" autocomplete="off" />
        <div class="avs" id="avs">${AVATARS.map((a, i) => `<button data-a="${a}" class="${i ? "" : "on"}">${a}</button>`).join("")}</div>
        <button class="btn primary lg" id="go" style="width:100%">Start learning</button>
        ${Sync.ready() ? `<button class="btn ghost" id="pull" style="width:100%;margin-top:10px">I already have progress</button>` : ""}</div>
      <p class="fine">No account and no password. Progress is saved in this browser, and follows you between devices only if you switch sync on.</p></div></div>`;
    root().querySelectorAll(".tile").forEach(b => b.onclick = () => signIn(ps.find(p => p.id === b.dataset.id)));
    root().querySelectorAll("#avs button").forEach(b => b.onclick = () => { av = b.dataset.a; root().querySelectorAll("#avs button").forEach(x => x.classList.toggle("on", x === b)); });
    const create = () => {
      const name = $("#nm").value.trim(); if (!name) { toast("Please enter your name"); return $("#nm").focus(); }
      const p = { id: "u" + Date.now().toString(36), name, avatar: av };
      Store.saveProfiles([...Store.profiles(), p]); signIn(p);
    };
    $("#go").onclick = create; $("#nm").addEventListener("keydown", e => { if (e.key === "Enter") create(); });
    const pull = $("#pull"); if (pull) pull.onclick = () => Sync.restorePrompt();
  }

  function signIn(p) {
    state.profile = p; state.prog = Store.load(p.id); localStorage.setItem("ab_last", p.id);
    Speech.setLanguage(COURSE().lang); go("home"); Sync.afterSignIn();
  }
  /* Offer the whole level first, then the units still outstanding. */
  function testOutMenu(levelId) {
    const c = COURSE(), l = c.levels.filter(x => x.id === levelId)[0], s = L();
    const open = l.units.filter(u => !s.units[u.id]);
    if (!open.length) return toast("This level is already cleared");
    const rows = [`<button class="btn primary" data-u="" style="width:100%;margin-bottom:8px">The whole level \u2014 15 questions</button>`]
      .concat(open.map(u => `<button class="btn" data-u="${u.id}" style="width:100%;margin-bottom:8px">${esc(u.title)} \u2014 10 questions</button>`));
    modal({
      title: "Test out",
      body: `Answer 90% correctly and it counts as cleared \u2014 no XP, no stars. Most questions come from this level; some come from what is behind it.<div style="margin-top:16px">${rows.join("")}</div>`,
      actions: [{ label: "Cancel" }]
    });
    document.querySelectorAll(".scrim [data-u]").forEach(b => b.onclick = () => {
      const sc = document.querySelector(".scrim"); if (sc) sc.remove();
      Lesson.testOut(levelId, b.dataset.u || null);
    });
  }

  function setLang(l) {
    state.prog.lang = l; Store.save(); Speech.setLanguage(COURSES[l].lang); render();
  }

  function ring(pct, label, size = 96) { return `<div class="ring" style="--p:${pct};--s:${size}px"><span>${label}</span></div>`; }

  function nav() {
    const p = state.prog;
    return `<div class="nav"><div class="nav-in">
      <div class="mark">alebani</div>
      <div class="seg" id="lang">${Object.values(COURSES).map(c => `<button data-l="${c.id}" class="${p.lang === c.id ? "on" : ""}">${c.flag} ${c.native}</button>`).join("")}</div>
      <div class="grow"></div>
      <span class="pill" title="Total XP">⭐ ${p.xp}</span><span class="pill" title="Day streak">🔥 ${liveStreak()}</span>
      <button class="btn icon" id="snd" title="Sound">${Sound.isMuted() ? "🔇" : "🔊"}</button>
      <button class="btn sm" id="who">${state.profile.avatar} ${esc(state.profile.name)}</button></div></div>`;
  }
  function wireNav() {
    root().querySelectorAll("#lang button").forEach(b => b.onclick = () => setLang(b.dataset.l));
    $("#snd").onclick = e => { Sound.toggle(); e.currentTarget.textContent = Sound.isMuted() ? "🔇" : "🔊"; };
    $("#who").onclick = () => modal({ title: `${esc(state.profile.name)}`, body: "Switch to another learner, or delete this learner and all of their progress.",
      actions: [{ label: "Cancel" }, { label: "Delete learner", fn: () => modal({ title: "Delete this learner?", body: "This permanently removes their progress from this browser. Export first if you want a backup.",
        actions: [{ label: "Keep" }, { label: "Delete", cls: "primary", fn: () => { localStorage.removeItem("ab_prog_" + state.profile.id); Store.saveProfiles(Store.profiles().filter(x => x.id !== state.profile.id)); localStorage.removeItem("ab_last"); go("welcome"); } }] }) },
        { label: "Switch learner", cls: "primary", fn: () => { localStorage.removeItem("ab_last"); go("welcome"); } }] });
  }

  function home() {
    const p = state.prog, c = COURSE(), s = L(), nu = nextUnit(c, s);
    const total = flatUnits(c).length, done = Object.keys(s.units).length;
    const saved = Lesson.savedFor();
    const goalPct = Math.min(100, Math.round(todayXp() / p.goal * 100));
    root().innerHTML = nav() + `<div class="page view">
      <div class="tabs"><div class="seg" id="tabs"><button data-t="learn" class="${state.tab === "learn" ? "on" : ""}">Learn</button><button data-t="progress" class="${state.tab === "progress" ? "on" : ""}">Progress</button></div></div>
      ${state.tab === "learn" ? learnView(c, s, nu, done, total, saved, goalPct) : progressView(c, s, done, total)}</div>`;
    wireNav();
    root().querySelectorAll("#tabs button").forEach(b => b.onclick = () => { state.tab = b.dataset.t; home(); window.scrollTo(0, 0); });
    root().querySelectorAll("[data-unit]").forEach(b => b.onclick = () => Lesson.start(b.dataset.unit));
    root().querySelectorAll("[data-lvl]").forEach(b => b.onclick = () => testOutMenu(+b.dataset.lvl));
    root().querySelectorAll("[data-place]").forEach(b => b.onclick = () => Lesson.placement());
    const r = $("#resume"); if (r) r.onclick = () => Lesson.resume();
    const rv = $("#review"); if (rv) rv.onclick = () => Lesson.review();
    Sync.wire();
    const lk = $("#link"); if (lk) lk.onclick = transferLink;
    const ex = $("#export"); if (ex) ex.onclick = exportData;
    const im = $("#import"); if (im) im.onchange = importData;
    const rs = $("#reset"); if (rs) rs.onclick = () => modal({ title: `Reset ${c.name}?`, body: `This clears all ${c.name} progress for ${esc(state.profile.name)}. The other language is untouched.`,
      actions: [{ label: "Cancel" }, { label: "Reset", cls: "primary", fn: () => { state.prog.langs[p.lang] = Store.blankLang(); Store.save(); home(); } }] });
    const gl = $("#goal"); if (gl) gl.onchange = () => { p.goal = +gl.value; Store.save(); home(); };
  }

  /* Offered until a few units are done, so someone who arrives already
     speaking the language is not quietly funnelled through the alphabet. */
  function placeCard(c, s) {
    if (Object.keys(s.units).length >= 3) return "";
    return `<div class="card" style="margin:18px 0"><h3>Already know some ${esc(c.name)}?</h3>
      <p class="empty" style="margin-bottom:14px">Take the placement test. Six questions a level, speaking included, working up until you run out of road \u2014
      then it marks everything below as cleared. No XP, just the right starting point.</p>
      <button class="btn primary" data-place>Take the placement test</button></div>`;
  }

  function learnView(c, s, nu, done, total, saved, goalPct) {
    const p = state.prog, wk = [];
    for (let i = 6; i >= 0; i--) { const d = new Date(); d.setDate(d.getDate() - i); const k = today(d); wk.push({ d: "SMTWTFS"[d.getDay()], on: (p.history[k] || {}).xp > 0 }); }
    const weak = weakWords();
    const hero = nu ? `<div class="hero"><div><small>${saved ? "Pick up where you left off" : done ? "Up next" : "Start here"}</small><h2>${esc(nu.title)}</h2><p>${esc(c.levels[nu.levelId].title)} · ${esc(c.levels[nu.levelId].cefr)}</p></div>
        <div class="row">${ring(Math.round(done / total * 100), Math.round(done / total * 100) + "%", 84)}<button class="btn lg" ${saved ? 'id="resume"' : `data-unit="${nu.id}"`}>${saved ? "Resume" : done ? "Continue" : "Begin"}</button></div></div>`
      : `<div class="hero"><div><small>Course complete</small><h2>You finished ${c.name}.</h2><p>Keep it sharp with daily speaking review.</p></div><button class="btn lg" id="review">Review</button></div>`;
    const levels = c.levels.map(l => `<section class="lvl"><div class="lvl-h"><h2>${esc(l.title.replace(/^Level \d+ · /, ""))}</h2><span class="badge">${esc(l.cefr)}</span><span class="grow"></span><small class="empty">${levelPct(l, s)}%</small>${l.units.every(u => s.units[u.id]) ? "" : `<button class="btn sm" data-lvl="${l.id}">Test out</button>`}<p>${esc(l.subtitle)}</p></div>
      <div class="units">${l.units.map(u => { const r = s.units[u.id], isNext = nu && nu.id === u.id;
        return `<button class="unit ${r ? "done" : ""} ${isNext ? "next" : ""}" data-unit="${u.id}">${r ? '<span class="tick">✓</span>' : ""}<div class="ic">${u.icon}</div><b>${esc(u.title)}</b>
        <div class="meta"><span>${u.vocab.length} words</span>${r && r.tested ? `<span class="stars tested">tested out</span>` : `<span class="stars">${[1, 2, 3].map(n => n <= (r ? r.stars : 0) ? "★" : "<s>★</s>").join("")}</span>`}</div></button>`; }).join("")}</div></section>`).join("");
    return `<div class="grid2"><div>${Sync.strip()}${hero}${placeCard(c, s)}${levels}</div><aside class="side">
      <div class="card"><h3>Daily goal</h3><div class="row">${ring(goalPct, todayXp() + "", 88)}<div><div style="font-weight:700">${todayXp() >= p.goal ? "Goal reached 🎉" : `${p.goal - todayXp()} XP to go`}</div>
        <select id="goal" class="field" style="margin:8px 0 0;padding:6px 10px;width:auto">${[20, 50, 100, 150].map(g => `<option value="${g}" ${g === p.goal ? "selected" : ""}>${g} XP / day</option>`).join("")}</select></div></div></div>
      <div class="card"><h3>This week</h3><div class="big">🔥 ${liveStreak()} <span style="font-size:16px;font-weight:600;color:var(--mute)">day streak</span></div><div class="week">${wk.map(w => `<div>${w.d}<i class="${w.on ? "on" : ""}">${w.on ? "✓" : ""}</i></div>`).join("")}</div></div>
      <div class="card"><h3>Speaking review</h3><p style="color:var(--mute);font-size:14px;margin-bottom:14px">${weak.length ? `${weak.length} words need practice.` : "Quick mixed review of what you've learned."}</p><button class="btn primary" id="review" style="width:100%" ${learnedAny(s) ? "" : "disabled"}>Start review</button></div>
      <div class="card"><h3>Placement</h3><p class="empty" style="margin-bottom:14px">Know more than this? Sit one test across every level and start where you belong.</p><button class="btn" data-place style="width:100%">Take the placement test</button></div>
      <div class="card"><h3>Badges</h3><div class="badges">${BADGES.map(b => `<div class="bd ${p.badges.includes(b.id) ? "" : "off"}" title="${esc(b.name)} — ${esc(b.desc)}">${b.icon}</div>`).join("")}</div></div></aside></div>`;
  }
  const learnedAny = s => Object.keys(s.words).length >= 4;

  function progressView(c, s, done, total) {
    const p = state.prog, acc = s.total ? Math.round(s.right / s.total * 100) : 0, days = [];
    let max = 1; for (let i = 13; i >= 0; i--) { const d = new Date(); d.setDate(d.getDate() - i); const k = today(d), xp = (p.history[k] || {}).xp || 0; max = Math.max(max, xp); days.push({ d: d.getDate(), xp }); }
    const weak = weakWords(), cefr = [...c.levels].reverse().find(l => l.units.every(u => s.units[u.id]));
    return `<div class="h1">${c.flag} Your ${c.name}</div><p class="sub">${cefr ? `You've completed through ${esc(cefr.cefr)}.` : "Complete Level 0 to earn your first CEFR milestone."}</p><br>
      <div class="stat-grid">
        <div class="stat"><small>Words learned</small><span class="big">${learnedCount(s)}</span></div>
        <div class="stat"><small>Speaking reps</small><span class="big">${s.reps}</span></div>
        <div class="stat"><small>Accuracy</small><span class="big">${acc}%</span></div>
        <div class="stat"><small>Lessons</small><span class="big">${s.lessons}</span></div>
        <div class="stat"><small>Units cleared</small><span class="big">${done}/${total}</span></div>
        <div class="stat"><small>Best streak</small><span class="big">${p.bestStreak || 0}</span></div></div>
      <div class="card" style="margin-top:18px"><h3>XP — last 14 days</h3><div class="chart">${days.map(d => `<div><i class="${d.xp ? "" : "z"}" style="height:${Math.max(4, d.xp / max * 100)}%" title="${d.xp} XP"></i>${d.d}</div>`).join("")}</div></div>
      <div class="card" style="margin-top:18px"><h3>Mastery by level</h3>${c.levels.map(l => { const pc = levelPct(l, s); return `<div class="lvrow"><span>${esc(l.cefr)} · ${esc(l.title.replace(/^Level \d+ · /, ""))}</span><div class="bar"><i style="width:${pc}%"></i></div><span>${pc}%</span></div>`; }).join("")}</div>
      <div class="card" style="margin-top:18px"><h3>Words to practice</h3>${weak.length ? `<div class="weak">${weak.map(w => `<span>${esc(w)}</span>`).join("")}</div>` : `<p class="empty">Nothing here yet. Words you miss will show up here.</p>`}</div>
      <div class="card" style="margin-top:18px"><h3>Placement</h3><p class="empty" style="margin-bottom:14px">Sit the placement test whenever you like \u2014 after a summer away, or once a language has clicked. It only ever adds: a unit you have already finished is never overwritten, and it pays no XP.</p>
        <button class="btn" data-place>Take the placement test</button></div>
      <div class="card" style="margin-top:18px"><h3>Your data</h3><p class="empty" style="margin-bottom:14px">Copy a transfer link to carry this learner to another device in one tap, or export a backup file to keep.</p>
        <div class="row" style="flex-wrap:wrap"><button class="btn primary" id="link">Copy transfer link</button><button class="btn" id="export">Export backup</button><label class="btn">Import backup<input type="file" id="import" accept="application/json" hidden></label><button class="btn ghost" id="reset">Reset ${c.name}</button></div></div>${Sync.card()}${Sync.board()}`;
  }

  /* ---------------- moving progress between devices ----------------
     Storage is per-origin and per-browser, so a learner who opens the course
     on a second device starts empty. A transfer link carries the whole
     backup in the URL fragment: the fragment never reaches a server, so the
     progress goes from one browser to the other and nowhere else. */
  const HOME = "https://henryblair.online/alebani/";
  const packed = () => ({ app: "alebani", version: 1, profile: state.profile, progress: state.prog });
  const b64enc = str => btoa(String.fromCharCode(...new TextEncoder().encode(str)))
    .replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  const b64dec = str => new TextDecoder().decode(
    Uint8Array.from(atob(str.replace(/-/g, "+").replace(/_/g, "/")), ch => ch.charCodeAt(0)));

  function transferLink() {
    const url = HOME + "#import=" + b64enc(JSON.stringify(packed()));
    const show = () => modal({ title: "Transfer link",
      body: `Open this on the other device and ${esc(state.profile.name)}\u2019s progress moves across.<input class="field" style="margin-top:12px" value="${url}" readonly onclick="this.select()">`,
      actions: [{ label: "Done", cls: "primary" }] });
    if (navigator.clipboard) navigator.clipboard.writeText(url)
      .then(() => toast("Transfer link copied \u2014 open it on the other device"), show);
    else show();
  }

  function restoreFromLink(code) {
    let d = null;
    try { d = JSON.parse(b64dec(decodeURIComponent(code))); } catch (e) { d = null; }
    if (!d || d.app !== "alebani" || !d.progress || !d.profile) return toast("That transfer link isn\u2019t an alebani backup");
    const have = Store.profiles().find(x => x.id === d.profile.id);
    modal({
      title: have ? "Replace progress?" : "Restore progress here?",
      body: have
        ? `This browser already has ${esc(d.profile.name)}. Replace that progress with the link\u2019s (${d.progress.xp} XP)?`
        : `Add ${esc(d.profile.name)} to this browser with ${d.progress.xp} XP, their streak and their word history?`,
      actions: [{ label: "Not now" }, { label: have ? "Replace" : "Restore", cls: "primary", fn: () => {
        if (!have) Store.saveProfiles([...Store.profiles(), d.profile]);
        localStorage.setItem("ab_prog_" + d.profile.id, JSON.stringify(d.progress));
        signIn(have || d.profile); toast("Progress restored");
      } }]
    });
  }

  function exportData() {
    const data = { app: "alebani", version: 1, profile: state.profile, progress: state.prog };
    const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }));
    a.download = `alebani-${state.profile.name.toLowerCase().replace(/\W+/g, "-")}-${today()}.json`; a.click(); toast("Backup downloaded");
  }
  function importData(e) {
    const f = e.target.files[0]; if (!f) return;
    f.text().then(t => { const d = JSON.parse(t); if (d.app !== "alebani" || !d.progress) throw 0;
      modal({ title: "Replace progress?", body: `Replace ${esc(state.profile.name)}'s progress with this backup (${d.progress.xp} XP)?`, actions: [{ label: "Cancel" }, { label: "Replace", cls: "primary", fn: () => { localStorage.setItem("ab_prog_" + state.profile.id, JSON.stringify(d.progress)); state.prog = Store.load(state.profile.id); home(); toast("Backup restored"); } }] });
    }).catch(() => toast("That file isn't an alebani backup"));
  }

  function boot() {
    const moved = location.hash.indexOf("#import=") === 0 ? location.hash.slice(8) : null;
    if (moved) history.replaceState(null, "", location.pathname + location.search);
    const last = localStorage.getItem("ab_last"), p = Store.profiles().find(x => x.id === last);
    if (p) signIn(p); else go("welcome");
    if (moved) restoreFromLink(moved);
    document.addEventListener("keydown", e => { if (e.key === "Escape") document.querySelector(".scrim")?.remove(); });
    if (location.protocol === "file:") toast("Tip: open via the launcher (localhost) so the microphone permission sticks");
  }

  return { state, $, root, esc, today, toast, confetti, modal, Store, go, render, home, signIn, COURSE, L, logActivity, checkBadges, BADGES, boot, flatUnits, ring, weakWords };
})();
