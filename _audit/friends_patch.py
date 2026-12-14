# -*- coding: utf-8 -*-
"""Adds the friends board to sync.js, app.js and style.css. One-off."""
import io, sys

def edit(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for tag, old, new in pairs:
        assert s.count(old) == 1, "%s in %s: %d" % (tag, path, s.count(old))
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("patched", path)

FRIENDS = r'''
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
'''

edit("sync.js", [
    ("friends block", "  /* ---- the card in Progress -> Your data ---- */", FRIENDS + "\n  /* ---- the card in Progress -> Your data ---- */"),
    ("wire", "    const off = App.$(\"#syncoff\");",
     "    wireFriends();\n    const off = App.$(\"#syncoff\");"),
    ("exports", "  return { ready, now, schedule, afterSignIn, restore, restorePrompt, card, wire };",
     "  return { ready, now, schedule, afterSignIn, restore, restorePrompt, card, wire, board, strip };"),
])

edit("app.js", [
    ("strip", 'return `<div class="grid2"><div>${hero}${levels}</div><aside class="side">',
     'return `<div class="grid2"><div>${Sync.strip()}${hero}${levels}</div><aside class="side">'),
    ("board", '<button class="btn ghost" id="reset">Reset ${c.name}</button></div></div>${Sync.card()}`;',
     '<button class="btn ghost" id="reset">Reset ${c.name}</button></div></div>${Sync.card()}${Sync.board()}`;'),
])

CSS = """
/* friends board */
.fr{display:flex;align-items:center;gap:12px;padding:12px 0;border-top:1px solid var(--line)}
.fr:first-of-type{border-top:0;padding-top:0}
.fav{font-size:26px;line-height:1}
.fwho{flex:1;min-width:0}
.fn{font-weight:800;letter-spacing:-.01em}
.fwk{text-align:right}
.fwk .fn{font-size:22px}
.fr.me .fn{color:var(--accent)}
.frx{padding:4px 10px;color:var(--faint)}
.strip{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.striplabel{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}
.strip .pill{display:flex;align-items:center;gap:6px;background:var(--card);border:1px solid var(--line);
  border-radius:999px;padding:7px 14px;font-weight:600;box-shadow:var(--shadow);font-size:14px}
.strip .pill b{font-weight:800}
.strip .pill.lead{border-color:var(--accent);color:var(--accent)}
"""
with io.open("style.css", "a", encoding="utf-8") as f:
    f.write(CSS)
print("patched style.css")
