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

  return { ready, now, schedule, afterSignIn, restore, restorePrompt, card, wire };
})();
