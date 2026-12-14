# -*- coding: utf-8 -*-
"""Adds test-out (whole level or single unit) to alebani. One-off."""
import io

def edit(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for tag, old, new in pairs:
        assert s.count(old) == 1, "%s in %s: %d" % (tag, path, s.count(old))
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("patched", path)

BUILD_TEST = r'''
  /* A test-out paper. Most of it comes from the material being skipped, but a
     third is drawn from everything before it, weighted towards the units just
     behind - claiming Level 3 should mean Level 2 is still there. Only graded
     types: no flashcards, no tips, and no speaking, because failing someone on
     a misheard word is not a fair way to lock a lesson. */
  const GRADED = ["listen", "choice", "fill", "order", "match"];
  const AHEAD_SHARE = 0.7;

  function buildTest(course, level, units, count) {
    const flat = [];
    course.levels.forEach(l => l.units.forEach(u => flat.push({ l, u })));
    const ids = units.map(u => u.id);
    const firstTarget = flat.findIndex(x => ids.indexOf(x.u.id) >= 0);
    const before = firstTarget > 0 ? flat.slice(0, firstTarget) : [];

    const cache = new Map();
    const graded = (l, u) => {
      if (!cache.has(u.id)) cache.set(u.id, buildLesson(course, l.id, u).filter(e => GRADED.indexOf(e.type) >= 0));
      return cache.get(u.id);
    };
    const key = e => e.type + "|" + (e.answer || (e.pairs || []).map(p => p.t).join(",") || (e.words || []).join(" "));

    const main = [];
    units.forEach(u => main.push(...graded(level, u)));
    const picked = sample(main, Math.min(Math.round(count * AHEAD_SHARE), main.length));
    const seen = new Set(picked.map(key));

    // weighted by position: the unit just before the target is the likeliest
    const total = (before.length * (before.length + 1)) / 2;
    const pickEarlier = () => {
      let r = Math.random() * total;
      for (let i = 0; i < before.length; i++) { r -= i + 1; if (r <= 0) return before[i]; }
      return before[before.length - 1];
    };
    for (let guard = 0; picked.length < count && before.length && guard < count * 12; guard++) {
      const x = pickEarlier(), pool = graded(x.l, x.u);
      if (!pool.length) continue;
      const e = pool[Math.floor(Math.random() * pool.length)];
      if (seen.has(key(e))) continue;
      seen.add(key(e)); picked.push(e);
    }
    for (let i = 0; picked.length < count && i < main.length; i++) {
      if (!seen.has(key(main[i]))) { seen.add(key(main[i])); picked.push(main[i]); }
    }
    return shuffle(picked);
  }
'''

edit("exercises.js", [
    ("buildTest", "  return { buildLesson, buildReview, clean, shuffle, matchLabel };",
     BUILD_TEST + "\n  return { buildLesson, buildReview, buildTest, clean, shuffle, matchLabel };"),
])

TESTOUT = r'''
  /* ---------- test out ----------
     Clears a unit or a whole level without sitting the lessons. It pays no XP
     and earns no stars: it is permission to move on, not a shortcut to the
     leaderboard. Pass at 90%, retake whenever with a fresh paper. */
  const TEST_PASS = 0.9;
  function testOut(levelId, unitId) {
    const c = course(), level = c.levels.filter(l => l.id === levelId)[0];
    if (!level) return;
    const units = unitId ? level.units.filter(u => u.id === unitId) : level.units;
    if (!units.length) return;
    const want = unitId ? 10 : 15;
    const ex = noAudioFilter(Engine.buildTest(c, level, units, want));
    if (ex.length < 5) return App.toast("There isn’t enough here to test out of");
    begin({
      mode: "test", unitId: unitId || null, levelId,
      title: (unitId ? units[0].title : level.title.replace(/^Level \d+ · /, "")) + " — test out",
      testUnits: units.map(u => u.id)
    }, ex);
  }

  function finishTest() {
    document.removeEventListener("keydown", keyHandler); keyHandler = null;
    const acc = S.total ? S.right / S.total : 0, passed = acc >= TEST_PASS, s = App.L();
    const cleared = [];
    if (passed) S.testUnits.forEach(id => {
      if (!s.units[id]) { s.units[id] = { stars: 0, acc: acc, attempts: 0, tested: true }; cleared.push(id); }
    });
    App.checkBadges(); App.Store.save(); clearSave();
    const sum = S; S = null;
    if (passed) { Sound.win(); App.confetti(70); } else { Sound.wrong(); }
    const missed = sum.total - sum.right;
    root().innerHTML = `<div class="results view"><div class="r-in"><div class="r-emoji">${passed ? "🎯" : "📚"}</div>
      <div class="h1" style="margin-top:8px">${passed ? "Tested out" : "Not this time"}</div>
      <p class="sub" style="margin-top:6px">${passed
        ? (cleared.length ? `${cleared.length} unit${cleared.length === 1 ? "" : "s"} marked as cleared. No XP — you skipped the work, fair is fair.`
                          : "You already had these.")
        : `You need ${Math.round(TEST_PASS * 100)}% to skip this. Sit the lessons, or try again with a fresh set of questions.`}</p>
      <div class="r-grid" style="margin-top:22px"><div class="stat"><small>Score</small><span class="big">${Math.round(acc * 100)}%</span></div>
        <div class="stat"><small>Missed</small><span class="big">${missed}</span></div></div>
      <button class="btn primary lg" id="done" style="width:100%">Continue</button></div></div>`;
    $("#done").onclick = () => { App.state.view = "home"; App.state.tab = "learn"; App.home(); };
  }
'''

edit("lesson.js", [
    ("testOut", "  function persist() { try { localStorage.setItem(saveKey(), JSON.stringify(S)); } catch (e) {} }",
     TESTOUT + "\n  function persist() { try { localStorage.setItem(saveKey(), JSON.stringify(S)); } catch (e) {} }"),
    ("finish branch", "  function finish() {\n    document.removeEventListener(\"keydown\", keyHandler); keyHandler = null;",
     "  function finish() {\n    if (S.mode === \"test\") return finishTest();\n    document.removeEventListener(\"keydown\", keyHandler); keyHandler = null;"),
    ("export", "  return { start, review, resume, savedFor };",
     "  return { start, review, resume, savedFor, testOut };"),
])

edit("app.js", [
    # a tested-out unit counts as cleared for the level bar, but shows no stars
    ("levelPct", 'function levelPct(l, s) { return Math.round(l.units.reduce((a, u) => a + (s.units[u.id] ? (s.units[u.id].stars || 1) / 3 : 0), 0) / l.units.length * 100); }',
     'function levelPct(l, s) { return Math.round(l.units.reduce((a, u) => { const r = s.units[u.id]; return a + (r ? (r.tested ? 1 : (r.stars || 1) / 3) : 0); }, 0) / l.units.length * 100); }'),
    ("unit meta", '<div class="meta"><span>${u.vocab.length} words</span><span class="stars">${[1, 2, 3].map(n => n <= (r ? r.stars : 0) ? "★" : "<s>★</s>").join("")}</span></div></button>`; }).join("")}</div></section>`).join("");',
     '<div class="meta"><span>${u.vocab.length} words</span>${r && r.tested ? `<span class="stars tested">tested out</span>` : `<span class="stars">${[1, 2, 3].map(n => n <= (r ? r.stars : 0) ? "★" : "<s>★</s>").join("")}</span>`}</div></button>`; }).join("")}</div></section>`).join("");'),
    ("level header", '<small class="empty">${levelPct(l, s)}%</small>',
     '<small class="empty">${levelPct(l, s)}%</small>${l.units.every(u => s.units[u.id]) ? "" : `<button class="btn sm" data-lvl="${l.id}">Test out</button>`}'),
    ("wire", '    root().querySelectorAll("[data-unit]").forEach(b => b.onclick = () => Lesson.start(b.dataset.unit));',
     '    root().querySelectorAll("[data-unit]").forEach(b => b.onclick = () => Lesson.start(b.dataset.unit));\n'
     '    root().querySelectorAll("[data-lvl]").forEach(b => b.onclick = () => testOutMenu(+b.dataset.lvl));'),
    ("menu", "  function setLang(l) {",
     '''  /* Offer the whole level first, then the units still outstanding. */
  function testOutMenu(levelId) {
    const c = COURSE(), l = c.levels.filter(x => x.id === levelId)[0], s = L();
    const open = l.units.filter(u => !s.units[u.id]);
    if (!open.length) return toast("This level is already cleared");
    const rows = [`<button class="btn primary" data-u="" style="width:100%;margin-bottom:8px">The whole level \\u2014 15 questions</button>`]
      .concat(open.map(u => `<button class="btn" data-u="${u.id}" style="width:100%;margin-bottom:8px">${esc(u.title)} \\u2014 10 questions</button>`));
    modal({
      title: "Test out",
      body: `Answer 90% correctly and it counts as cleared \\u2014 no XP, no stars. Most questions come from this level; some come from what is behind it.<div style="margin-top:16px">${rows.join("")}</div>`,
      actions: [{ label: "Cancel" }]
    });
    document.querySelectorAll(".scrim [data-u]").forEach(b => b.onclick = () => {
      const sc = document.querySelector(".scrim"); if (sc) sc.remove();
      Lesson.testOut(levelId, b.dataset.u || null);
    });
  }

  function setLang(l) {'''),
])

CSS = """
/* tested-out units */
.stars.tested{font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
.lvl-h .btn.sm{margin-left:10px}
"""
with io.open("style.css", "a", encoding="utf-8") as f:
    f.write(CSS)
print("patched style.css")
