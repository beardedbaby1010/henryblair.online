/* alebani-sync — the smallest backend that lets one learner use several devices.
 *
 *   GET  /s/:name   -> a summary of that learner for a friends board: totals,
 *                      streak and fourteen days of XP, but no word-level data
 *   GET  /p/:name   -> the stored document, or 404 if that name has never synced
 *   PUT  /p/:name   -> merge the posted document into the stored one, store it,
 *                      and return the merged result
 *   GET  /health    -> ok
 *
 * There is no password: the learner's name IS the key. That is a deliberate
 * choice for a two-person course - anyone who knows the Worker URL and guesses
 * the name can read or overwrite that progress. The previous version of every
 * document is kept for 30 days under ":prev" so an accident is recoverable.
 *
 * Every merge keeps the better of the two values rather than the newer one, so
 * the order in which devices sync does not matter and nothing is lost. That
 * also makes KV's eventual consistency harmless: a device that reads a stale
 * copy merges onto it and pushes, and the result still contains everything.
 */

const MAX_BYTES = 256 * 1024;
const NAME_RE = /^[a-z0-9][a-z0-9 ._-]{0,23}$/;
const ALLOWED = [
  "https://henryblair.online",
  "http://localhost:8744",
  "http://127.0.0.1:8744",
];

const num = (v) => (Number.isFinite(Number(v)) ? Number(v) : 0);

/* What one learner is allowed to see of another: totals, not word lists.
   Fourteen days of day-by-day XP is enough for "who is ahead this week". */
function summarize(doc) {
  const p = doc.progress || {};
  const history = {};
  for (const day of Object.keys(p.history || {}).sort().slice(-14)) history[day] = num((p.history[day] || {}).xp);
  const lang = (l) => {
    const x = (p.langs || {})[l] || {};
    return { units: Object.keys(x.units || {}).length, lessons: num(x.lessons), reps: num(x.reps) };
  };
  return {
    name: doc.name,
    display: (doc.profile || {}).name || doc.name,
    avatar: (doc.profile || {}).avatar || "",
    xp: num(p.xp),
    streak: num(p.streak),
    bestStreak: num(p.bestStreak),
    badges: (p.badges || []).length,
    lastActive: p.lastActive || null,
    langs: { de: lang("de"), sq: lang("sq") },
    history,
    updatedAt: doc.updatedAt || null,
  };
}
const best = (a, b) => Math.max(num(a), num(b));
const keys = (...objs) => [...new Set(objs.flatMap((o) => Object.keys(o || {})))];

function mergeLang(a, b) {
  a = a || {};
  b = b || {};
  const out = { units: {}, words: {}, reps: 0, lessons: 0, perfect: 0, right: 0, total: 0 };
  for (const id of keys(a.units, b.units)) {
    const x = (a.units || {})[id] || {};
    const y = (b.units || {})[id] || {};
    out.units[id] = { stars: best(x.stars, y.stars), acc: best(x.acc, y.acc), attempts: best(x.attempts, y.attempts) };
  }
  for (const word of keys(a.words, b.words)) {
    const x = (a.words || {})[word] || {};
    const y = (b.words || {})[word] || {};
    // c = times right, w = times wrong; both only ever grow
    out.words[word] = { c: best(x.c, y.c), w: best(x.w, y.w) };
  }
  for (const k of ["reps", "lessons", "perfect", "right", "total"]) out[k] = best(a[k], b[k]);
  return out;
}

export function mergeProgress(a, b) {
  if (!a) return b;
  if (!b) return a;
  // "newer" decides the handful of fields where best-of makes no sense: which
  // language you were last in, what your daily goal is, the running streak.
  const newer = String(b.lastActive || "") >= String(a.lastActive || "") ? b : a;
  const history = {};
  for (const day of keys(a.history, b.history)) {
    const x = (a.history || {})[day] || {};
    const y = (b.history || {})[day] || {};
    history[day] = { xp: best(x.xp, y.xp), lessons: best(x.lessons, y.lessons), reps: best(x.reps, y.reps) };
  }
  // Total XP is the better of the two running totals and the sum of the merged
  // day-by-day history, which recovers XP earned on two devices on different
  // days. Two devices on the SAME day still keep only the larger of that day.
  const fromHistory = Object.values(history).reduce((t, d) => t + num(d.xp), 0);
  const streak = num(newer.streak);
  const out = {
    xp: Math.max(num(a.xp), num(b.xp), fromHistory),
    streak,
    bestStreak: Math.max(best(a.bestStreak, b.bestStreak), streak),
    lastActive: String(a.lastActive || "") > String(b.lastActive || "") ? a.lastActive : b.lastActive,
    goal: num(newer.goal) || 50,
    lang: newer.lang === "sq" ? "sq" : "de",
    history,
    badges: [...new Set([...(a.badges || []), ...(b.badges || [])])],
    bestCombo: best(a.bestCombo, b.bestCombo),
    langs: { de: mergeLang((a.langs || {}).de, (b.langs || {}).de), sq: mergeLang((a.langs || {}).sq, (b.langs || {}).sq) },
  };
  return out;
}

function cors(origin) {
  const allow = ALLOWED.includes(origin) ? origin : ALLOWED[0];
  return {
    "Access-Control-Allow-Origin": allow,
    "Access-Control-Allow-Methods": "GET,PUT,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}

const json = (body, status, origin) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...cors(origin) },
  });

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const url = new URL(request.url);

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (url.pathname === "/health") return json({ ok: true }, 200, origin);

    const match = url.pathname.match(/^\/(p|s)\/([^/]+)$/);
    if (!match) return json({ error: "not found" }, 404, origin);

    const summaryOnly = match[1] === "s";
    const name = decodeURIComponent(match[2]).trim().toLowerCase();
    if (!NAME_RE.test(name)) return json({ error: "bad name" }, 400, origin);
    const key = "p:" + name;

    try {
      if (request.method === "GET") {
        const stored = await env.PROGRESS.get(key, "json");
        if (!stored) return json({ error: "no such learner" }, 404, origin);
        return json(summaryOnly ? summarize(stored) : stored, 200, origin);
      }

      if (summaryOnly) return json({ error: "method not allowed" }, 405, origin);

      if (request.method === "PUT") {
        const text = await request.text();
        if (text.length > MAX_BYTES) return json({ error: "too large" }, 413, origin);
        let incoming;
        try {
          incoming = JSON.parse(text);
        } catch (e) {
          return json({ error: "bad json" }, 400, origin);
        }
        if (!incoming || incoming.app !== "alebani" || !incoming.progress) {
          return json({ error: "not an alebani document" }, 400, origin);
        }

        const stored = await env.PROGRESS.get(key, "json");
        if (stored) await env.PROGRESS.put(key + ":prev", JSON.stringify(stored), { expirationTtl: 60 * 60 * 24 * 30 });

        const merged = {
          app: "alebani",
          version: 1,
          name,
          profile: incoming.profile || (stored && stored.profile) || { name },
          progress: mergeProgress(stored && stored.progress, incoming.progress),
          updatedAt: new Date().toISOString(),
        };
        await env.PROGRESS.put(key, JSON.stringify(merged));
        console.log(JSON.stringify({ message: "synced", name, xp: merged.progress.xp, bytes: text.length }));
        return json(merged, 200, origin);
      }

      return json({ error: "method not allowed" }, 405, origin);
    } catch (e) {
      console.error(JSON.stringify({ message: "sync failed", name, error: e instanceof Error ? e.message : String(e) }));
      return json({ error: "server error" }, 500, origin);
    }
  },
};
