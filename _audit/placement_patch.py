# -*- coding: utf-8 -*-
"""Adds the placement test to alebani. One-off."""
import io

def edit(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for tag, old, new in pairs:
        assert s.count(old) == 1, "%s in %s: %d" % (tag, path, s.count(old))
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("patched", path)

BUILD = r'''
  /* A placement paper: a few graded questions from every level, in order, each
     tagged with the level it came from. The runner walks it from the bottom
     and stops at the first level the learner cannot hold, so almost nobody
     answers all thirty. */
  function buildPlacement(course, perLevel) {
    perLevel = perLevel || 3;
    const out = [];
    course.levels.forEach(l => {
      const pool = [];
      l.units.forEach(u => pool.push(...buildLesson(course, l.id, u).filter(e => GRADED.indexOf(e.type) >= 0)));
      sample(pool, Math.min(perLevel, pool.length)).forEach(e => out.push(Object.assign({}, e, { pl: l.id })));
    });
    return out;
  }
'''

edit("exercises.js", [
    ("buildPlacement", "  return { buildLesson, buildReview, buildTest, clean, shuffle, matchLabel };",
     BUILD + "\n  return { buildLesson, buildReview, buildTest, buildPlacement, clean, shuffle, matchLabel };"),
])

PLACE = r'''
  /* ---------- placement ----------
     Walks the course from Level 0 up, three questions a level, and stops the
     moment a level is missed. Where it stops is where you start. Like testing
     out it pays nothing: it only marks what you proved. */
  const BLOCK_PASS = 2 / 3;
  function placement() {
    const c = course();
    const ex = noAudioFilter(Engine.buildPlacement(c, 3));
    if (ex.length < 6) return App.toast("There isn’t enough here to place you yet");
    begin({ mode: "place", unitId: null, levelId: 0, title: c.name + " — placement", byLevel: {} }, ex);
  }
  const blockOk = b => !!b && b.t > 0 && b.r >= b.t * BLOCK_PASS;

  function finishPlacement() {
    document.removeEventListener("keydown", keyHandler); keyHandler = null;
    const c = course(), s = App.L();
    let start = 0;
    for (let i = 0; i < c.levels.length; i++) {
      if (blockOk(S.byLevel[c.levels[i].id])) start = c.levels[i].id + 1; else break;
    }
    const top = c.levels[c.levels.length - 1].id;
    const landing = Math.min(start, top);
    const below = c.levels.filter(l => l.id < start);
    const level = c.levels.filter(l => l.id === landing)[0];
    const answered = S.total, right = S.right;
    const acc = answered ? Math.round((right / answered) * 100) : 0;
    S = null; clearSave();
    if (start > 0) { Sound.win(); App.confetti(70); }

    const marked = below.reduce((n, l) => n + l.units.length, 0);
    root().innerHTML = `<div class="results view"><div class="r-in"><div class="r-emoji">🧭</div>
      <div class="h1" style="margin-top:8px">${start === 0 ? "Start at the beginning" : `Start at ${esc(level.title.replace(/^Level \d+ · /, ""))}`}</div>
      <p class="sub" style="margin-top:6px">${start === 0
        ? "That is no bad thing — Level 0 is short, and it is the fastest way to the sounds."
        : `You held ${start} level${start === 1 ? "" : "s"}, so the ${marked} unit${marked === 1 ? "" : "s"} below ${marked === 1 ? "it" : "them"} can be marked cleared. No XP for those — you skipped the work.`}</p>
      <div class="r-grid" style="margin-top:22px"><div class="stat"><small>Answered</small><span class="big">${answered}</span></div>
        <div class="stat"><small>Correct</small><span class="big">${acc}%</span></div></div>
      ${start > 0 ? `<button class="btn primary lg" id="accept" style="width:100%;margin-bottom:10px">Start at ${esc(level.cefr)} and clear the rest</button>` : ""}
      <button class="btn ${start > 0 ? "ghost" : "primary lg"}" id="scratch" style="width:100%">${start > 0 ? "No thanks, start from the beginning" : "Let’s go"}</button>
      </div></div>`;
    const home = () => { App.state.view = "home"; App.state.tab = "learn"; App.home(); };
    const accept = $("#accept");
    if (accept) accept.onclick = () => {
      below.forEach(l => l.units.forEach(u => {
        if (!s.units[u.id]) s.units[u.id] = { stars: 0, acc: 1, attempts: 0, tested: true };
      }));
      App.checkBadges(); App.Store.save(); home();
    };
    $("#scratch").onclick = home;
  }
'''

edit("lesson.js", [
    ("placement", "  /* ---------- test out ----------", PLACE + "\n  /* ---------- test out ----------"),
    ("finish branch", '  function finish() {\n    if (S.mode === "test") return finishTest();',
     '  function finish() {\n    if (S.mode === "test") return finishTest();\n    if (S.mode === "place") return finishPlacement();'),
    ("early stop", """  function go(d) {
    const n = S.index + d; if (n < 0) return;
    if (n >= S.exercises.length) return finish();
    S.index = n; persist(); show();
  }""",
     """  function go(d) {
    const n = S.index + d; if (n < 0) return;
    if (n >= S.exercises.length) return finish();
    // a placement test ends at the first level the learner cannot hold
    if (S.mode === "place" && d > 0) {
      const from = S.exercises[S.index].pl, to = S.exercises[n].pl;
      if (from !== to && !blockOk(S.byLevel[from])) return finishPlacement();
    }
    S.index = n; persist(); show();
  }"""),
    ("track", """    S.scored[S.index] = true; S.total++; App.L().total++;""",
     """    S.scored[S.index] = true; S.total++; App.L().total++;
    if (S.mode === "place") {
      const lvl = S.exercises[S.index].pl || 0;
      const b = S.byLevel[lvl] || (S.byLevel[lvl] = { r: 0, t: 0 });
      b.t++; if (ok) b.r++;
    }"""),
    ("export", "  return { start, review, resume, savedFor, testOut };",
     "  return { start, review, resume, savedFor, testOut, placement };"),
])

edit("app.js", [
    ("card", "return `<div class=\"grid2\"><div>${Sync.strip()}${hero}${levels}</div><aside class=\"side\">",
     "return `<div class=\"grid2\"><div>${Sync.strip()}${hero}${placeCard(c, s)}${levels}</div><aside class=\"side\">"),
    ("helper", "  function learnView(c, s, nu, done, total, saved, goalPct) {",
     '''  /* Offered until a few units are done, so someone who arrives already
     speaking the language is not quietly funnelled through the alphabet. */
  function placeCard(c, s) {
    if (Object.keys(s.units).length >= 3) return "";
    return `<div class="card" style="margin:18px 0"><h3>Already know some ${esc(c.name)}?</h3>
      <p class="empty" style="margin-bottom:14px">Take a short placement test. It works up through the levels and stops where you do,
      then marks everything below as cleared \\u2014 no XP, just the right starting point.</p>
      <button class="btn primary" id="placetest">Take the placement test</button></div>`;
  }

  function learnView(c, s, nu, done, total, saved, goalPct) {'''),
    ("wire", '    root().querySelectorAll("[data-lvl]").forEach(b => b.onclick = () => testOutMenu(+b.dataset.lvl));',
     '    root().querySelectorAll("[data-lvl]").forEach(b => b.onclick = () => testOutMenu(+b.dataset.lvl));\n'
     '    const pt = $("#placetest"); if (pt) pt.onclick = () => Lesson.placement();'),
])
