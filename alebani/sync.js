/* alebani — sync.js. Optional: the app works exactly as before without it.
 *
 * A learner turns sync on by choosing a name. From then on every save is
 * pushed to the alebani-sync Worker, which merges it with whatever other
 * devices have sent and returns the union; that union is what this browser
 * then holds. One request does both halves, so there is no pull/push ordering
 * to get wrong and no conflict dialog to answer.
 *
 * Set BUILT_IN_URL after deploying the Worker (see alebani-sync/README.md).
 * localStorage "ab_sync_url" overrides it, which is how you point a local copy
 * at `wrangler dev` without editing this file.
 */
const Sync = (() => {
  const BUILT_IN_URL = "https://alebani-sync.henrymblair.workers.dev";
  const NAME_RE = /^[a-z0-9][a-z0-9 ._-]{0,23}$/;
  const DEBOUNCE = 4000;      // a lesson ends with several saves in a row
  const REFRESH = 60000;      // don't re-pull on every tab switch

  let busy = false, timer = null, last = 0;

  const base = () => {
    let u = "";
    try { u = localStorage.getItem("ab_sync_url") || ""; } catch (e) { u = ""; }
    return (u || BUILT_IN_URL).replace(/\/+$/, "");
  };
  const ready = () => !!base();
  const clean = raw => String(raw || "").trim().toLowerCase();
  const nameOf = p => (p && p.sync) || "";
  const endpoint = name => base() + "/p/" + encodeURIComponent(name);

  function remember(profile, name) {
    profile.sync = name || undefined;
    App.Store.saveProfiles(App.Store.profiles().map(x => (x.id === profile.id ? profile : x)));
  }
  const packed = () => ({ app: "alebani", version: 1, profile: App.state.profile, progress: App.state.prog });

  async function send(name, body) {
    const r = await fetch(endpoint(name), {
      method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body)
    });
    if (!r.ok) throw new Error("sync " + r.status);
    return r.json();
  }
  async function fetchOne(name) {
    const r = await fetch(endpoint(name));
    if (r.status === 404) return null;
    if (!r.ok) throw new Error("sync " + r.status);
    return r.json();
  }
  function adopt(progress) {
    const p = App.state.profile;
    localStorage.setItem("ab_prog_" + p.id, JSON.stringify(progress));
    App.state.prog = App.Store.load(p.id);
  }

  /* push-and-pull in one request; quiet when it runs by itself */
  async function now(opts) {
    opts = opts || {};
    const p = App.state.profile, name = nameOf(p);
    if (!ready() || !p || !name || busy) return false;
    busy = true;
    try {
      const merged = await send(name, packed());
      adopt(merged.progress);
      last = Date.now();
      if (!opts.quiet) App.toast("Synced");
      if (App.state.view === "home") App.home();
      return true;
    } catch (e) {
      // Offline, or the Worker is down. The browser copy is untouched and
      // authoritative; the next save tries again.
      if (!opts.quiet) App.toast("Couldn’t reach sync — your progress is safe on this device");
      return false;
    } finally {
      busy = false;
    }
  }

  function schedule() {
    if (!ready() || !nameOf(App.state.profile)) return;
    clearTimeout(timer);
    timer = setTimeout(() => { timer = null; now({ quiet: true }); }, DEBOUNCE);
  }
  function afterSignIn() {
    if (nameOf(App.state.profile)) now({ quiet: true });
  }

  /* a device that has never seen this learner: fetch by name and sign in */
  async function restore(raw) {
    const name = clean(raw);
    if (!ready()) return App.toast("Sync isn’t set up yet");
    if (!NAME_RE.test(name)) return App.toast("Letters and numbers, up to 24 characters");
    try {
      const d = await fetchOne(name);
      if (!d || !d.progress) return App.toast("No progress saved under “" + name + "” yet");
      const prof = Object.assign({ id: "u" + Date.now().toString(36), name: name, avatar: "🦊" }, d.profile || {});
      prof.sync = name;
      App.Store.saveProfiles([...App.Store.profiles().filter(x => x.id !== prof.id), prof]);
      localStorage.setItem("ab_prog_" + prof.id, JSON.stringify(d.progress));
      App.signIn(prof);
      App.toast("Welcome back, " + prof.name);
    } catch (e) {
      App.toast("Couldn’t reach sync just now");
    }
  }

  function restorePrompt() {
    if (!ready()) return App.toast("Sync isn’t set up yet");
    let typed = "";
    const go = () => { const s = document.querySelector(".scrim"); if (s) s.remove(); restore(typed); };
    App.modal({
      title: "Restore your progress",
      body: 'Type the sync name you chose on your other device.<input class="field" id="rsname" style="margin-top:12px" maxlength="24" placeholder="e.g. henry" autocomplete="off">',
      actions: [{ label: "Cancel" }, { label: "Restore", cls: "primary", fn: () => restore(typed) }]
    });
    const el = document.getElementById("rsname");
    if (el) {
      el.focus();
      el.addEventListener("input", e => { typed = e.target.value; });
      el.addEventListener("keydown", e => { if (e.key === "Enter") go(); });
    }
  }


  /* ---------------- friends ----------------
     Two people learning the same thing want to know who is ahead. A friend is
     just another sync name: the app asks the Worker for that name's summary -
     totals, streak and fourteen days of XP, never word lists - and shows it
     beside yours. Summaries are cached for two minutes so the home screen can
     render them on every paint without hammering anything. */
  const FRIEND_TTL = 120000;
  const CACHE_KEY = "ab_friends_cache";
  const cache = {};
  try { Object.assign(cache, JSON.parse(localStorage.getItem(CACHE_KEY) || "{}")); } catch (e) {}
  const keepCache = () => { try { localStorage.setItem(CACHE_KEY, JSON.stringify(cache)); } catch (e) {} };

  const friends = () => ((App.state.profile || {}).friends || []).slice();
  function saveFriends(list) {
    const p = App.state.profile;
    p.friends = list;
    App.Store.saveProfiles(App.Store.profiles().map(x => (x.id === p.id ? p : x)));
  }

  const dayKey = back => { const d = new Date(); d.setDate(d.getDate() - back); return App.today(d); };
  const weekOf = h => { let t = 0; for (let i = 0; i < 7; i++) t += Number((h || {})[dayKey(i)] || 0); return t; };
  // a streak only counts if they were here today or yesterday
  const streakOf = s => (s.lastActive === dayKey(0) || s.lastActive === dayKey(1) ? Number(s.streak) || 0 : 0);

  async function summary(name) {
    const hit = cache[name];
    if (hit && Date.now() - hit.at < FRIEND_TTL) return hit.data;
    const r = await fetch(base() + "/s/" + encodeURIComponent(name));
    const data = r.ok ? await r.json() : null;
    cache[name] = { at: Date.now(), data };
    keepCache();
    return data;
  }

  let refreshing = false;
  async function refresh(force) {
    if (!ready() || refreshing) return;
    const list = friends();
    if (!list.length) return;
    if (force) list.forEach(n => delete cache[n]);
    const stale = list.filter(n => !cache[n] || Date.now() - cache[n].at > FRIEND_TTL);
    if (!stale.length) return;
    refreshing = true;
    try { await Promise.all(stale.map(n => summary(n).catch(() => null))); }
    finally { refreshing = false; }
    if (App.state.view === "home") App.home();
  }

  const langStat = (p, l) => {
    const x = (p.langs || {})[l] || {};
    return { units: Object.keys(x.units || {}).length, lessons: x.lessons || 0, reps: x.reps || 0 };
  };
  function mine() {
    const p = App.state.prog, who = App.state.profile;
    const history = {};
    Object.keys(p.history || {}).forEach(d => { history[d] = (p.history[d] || {}).xp || 0; });
    return {
      me: true, name: nameOf(who), display: who.name, avatar: who.avatar,
      xp: p.xp || 0, streak: p.streak || 0, badges: (p.badges || []).length,
      lastActive: p.lastActive, history, langs: { de: langStat(p, "de"), sq: langStat(p, "sq") }
    };
  }
  function rows() {
    const out = [mine()];
    friends().forEach(n => { const c = cache[n]; if (c && c.data) out.push(c.data); });
    return out.sort((a, b) => weekOf(b.history) - weekOf(a.history) || (b.xp || 0) - (a.xp || 0));
  }

  function line(r, leader) {
    const week = weekOf(r.history), st = streakOf(r), units = r.langs.de.units + r.langs.sq.units;
    const name = App.esc(r.display || r.name);
    return '<div class="fr' + (r.me ? " me" : "") + '">' +
      '<span class="fav">' + (r.avatar || "👤") + "</span>" +
      '<div class="fwho"><div class="fn">' + name +
        (r === leader && week > 0 ? ' <span class="badge">ahead</span>' : "") + "</div>" +
      '<div class="sub">' + (r.xp || 0).toLocaleString() + " XP · " + units + " units · " +
        (st ? "🔥 " + st + " day" + (st === 1 ? "" : "s") : "no streak") + "</div></div>" +
      '<div class="fwk"><div class="fn">' + week + '</div><div class="sub">this week</div></div>' +
      (r.me ? "" : '<button class="btn icon frx" data-n="' + App.esc(r.name) + '" title="Remove">×</button>') +
      "</div>";
  }

  function board() {
    if (!ready() || !nameOf(App.state.profile)) return "";
    const list = rows();
    const body = list.length < 2
      ? '<p class="empty">Add someone by the sync name they chose, and you will see each other’s week.</p>'
      : list.map(r => line(r, list[0])).join("");
    return '<div class="card" style="margin-top:18px"><h3>Friends</h3>' + body +
      '<div class="row" style="flex-wrap:wrap;margin-top:14px">' +
      '<input class="field" id="frname" maxlength="24" placeholder="their sync name" autocomplete="off" ' +
      'style="max-width:220px;margin-bottom:0"><button class="btn" id="fradd">Add</button>' +
      (list.length > 1 ? '<button class="btn ghost" id="frrefresh">Refresh</button>' : "") +
      "</div></div>";
  }

  function strip() {
    if (!ready() || !nameOf(App.state.profile)) return "";
    const list = rows();
    if (list.length < 2) return "";
    return '<div class="strip"><span class="striplabel">This week</span>' +
      list.map((r, i) => '<span class="pill' + (i === 0 ? " lead" : "") + '">' +
        (r.avatar || "👤") + " " + App.esc(String(r.display || r.name).split(" ")[0]) +
        " <b>" + weekOf(r.history) + "</b></span>").join("") + "</div>";
  }

  function wireFriends() {
    const add = App.$("#fradd");
    if (add) add.onclick = () => {
      const v = clean((App.$("#frname") || {}).value);
      if (!NAME_RE.test(v)) return App.toast("Letters and numbers, up to 24 characters");
      if (v === nameOf(App.state.profile)) return App.toast("That one’s you");
      if (friends().indexOf(v) >= 0) return App.toast("Already on your list");
      summary(v).then(d => {
        if (!d) return App.toast("Nobody is syncing under “" + v + "” yet");
        saveFriends(friends().concat([v]));
        App.home();
        App.toast("Added " + (d.display || v));
      }).catch(() => App.toast("Couldn’t reach sync just now"));
    };
    const again = App.$("#frrefresh");
    if (again) again.onclick = () => refresh(true).then(() => App.home());
    App.root().querySelectorAll(".frx").forEach(b => {
      b.onclick = () => { saveFriends(friends().filter(n => n !== b.dataset.n)); App.home(); };
    });
    refresh();
  }

  /* ---- the card in Progress -> Your data ---- */
  function card() {
    if (!ready()) return "";
    const n = nameOf(App.state.profile);
    const head = '<div class="card" style="margin-top:18px"><h3>Sync across devices</h3>';
    if (n) {
      return head +
        '<p class="empty" style="margin-bottom:14px">Syncing as <b>' + App.esc(n) + '</b>. ' +
        'On another phone or laptop, open the course and choose “I already have progress”, then type that name.</p>' +
        '<div class="row" style="flex-wrap:wrap"><button class="btn" id="syncnow">Sync now</button>' +
        '<button class="btn ghost" id="syncoff">Turn off here</button></div></div>';
    }
    return head +
      '<p class="empty" style="margin-bottom:14px">Choose a name and your progress follows you between devices. ' +
      'The name is the only key, so keep it to yourselves.</p>' +
      '<div class="row" style="flex-wrap:wrap"><input class="field" id="syncname" maxlength="24" ' +
      'placeholder="e.g. henry" autocomplete="off" style="max-width:220px"><button class="btn primary" id="syncon">Turn on sync</button></div></div>';
  }

  function wire() {
    const on = App.$("#syncon");
    if (on) on.onclick = () => {
      const v = clean((App.$("#syncname") || {}).value);
      if (!NAME_RE.test(v)) return App.toast("Letters and numbers, up to 24 characters");
      remember(App.state.profile, v);
      App.home();
      now();
    };
    const nw = App.$("#syncnow");
    if (nw) nw.onclick = () => now();
    wireFriends();
    const off = App.$("#syncoff");
    if (off) off.onclick = () => App.modal({
      title: "Turn off sync here?",
      body: "This device keeps its progress and stops sending it. Your other devices are untouched.",
      actions: [{ label: "Cancel" }, { label: "Turn off", cls: "primary", fn: () => {
        remember(App.state.profile, "");
        App.home();
        App.toast("Sync turned off on this device");
      } }]
    });
  }

  document.addEventListener("visibilitychange", () => {
    if (document.hidden) {
      if (timer) { clearTimeout(timer); timer = null; now({ quiet: true }); }
    } else if (Date.now() - last > REFRESH) {
      now({ quiet: true });
    }
  });

  return { ready, now, schedule, afterSignIn, restore, restorePrompt, card, wire, board, strip };
})();
