/* alebani — lesson runner: renders each exercise type, scores, autosaves, shows results. */
const Lesson = (() => {
  const { $, esc, root } = App;
  let S = null;            // active lesson state
  let keyHandler = null;

  const saveKey = () => `ab_lesson_${App.state.profile.id}_${App.state.prog.lang}`;
  const course = () => App.COURSE();

  /* ---------- start / resume / save ---------- */
  function findUnit(id) { for (const l of course().levels) for (const u of l.units) if (u.id === id) return { unit: u, level: l }; return null; }

  function begin(meta, exercises) {
    S = { ...meta, exercises, index: 0, right: 0, total: 0, xp: 0, combo: 0, bestCombo: 0, reps: 0, scored: {} };
    App.state.view = "lesson"; persist(); mount(); show();
  }
  function noAudioFilter(ex) { return Speech.hasVoice() ? ex : ex.filter(e => e.type !== "listen"); }

  function start(unitId) {
    const f = findUnit(unitId); if (!f) return;
    let ex = noAudioFilter(Engine.buildLesson(course(), f.level.id, f.unit));
    if (f.unit.grammar) ex.unshift({ type: "tip", grammar: f.unit.grammar, title: f.unit.title });
    begin({ mode: "unit", unitId, levelId: f.level.id, title: f.unit.title }, ex);
  }
  function review() {
    const c = course(), s = App.L(), all = c.levels.flatMap(l => l.units.flatMap(u => u.vocab));
    const byKey = new Map(all.map(v => [Engine.clean(v.t), v]));
    const weak = App.weakWords().map(k => byKey.get(k)).filter(Boolean);
    const seen = Engine.shuffle(Object.keys(s.words).map(k => byKey.get(k)).filter(Boolean));
    const focus = [...weak, ...seen.filter(v => !weak.includes(v))].slice(0, 12);
    const ex = noAudioFilter(Engine.buildReview(c, 9, focus));
    if (!ex.length) return App.toast("Learn a few words first, then come back to review");
    begin({ mode: "review", unitId: null, levelId: 9, title: "Speaking review" }, ex);
  }


  /* ---------- placement ----------
     Walks the course from Level 0 up, three questions a level, and stops the
     moment a level is missed. Where it stops is where you start. Like testing
     out it pays nothing: it only marks what you proved. */
  const BLOCK_PASS = 2 / 3;
  function placement() {
    const c = course();
    const ex = noAudioFilter(Engine.buildPlacement(c, 4, 2));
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
      <div class="h1" style="margin-top:8px">${start === 0 ? "Start at the beginning"
        : start > top ? "You placed out of the whole course"
        : `Start at ${esc(level.title.replace(/^Level \d+ · /, ""))}`}</div>
      <p class="sub" style="margin-top:6px">${start === 0
        ? "That is no bad thing — Level 0 is short, and it is the fastest way to the sounds."
        : start > top
          ? `All ${marked} units held, so there is nothing left to unlock. The daily speaking review is where you keep it.`
          : `You held ${start} level${start === 1 ? "" : "s"}, so the ${marked} unit${marked === 1 ? "" : "s"} below ${marked === 1 ? "it" : "them"} can be marked cleared. No XP for those — you skipped the work.`}</p>
      <div class="r-grid" style="margin-top:22px"><div class="stat"><small>Answered</small><span class="big">${answered}</span></div>
        <div class="stat"><small>Correct</small><span class="big">${acc}%</span></div></div>
      ${start > 0 ? `<button class="btn primary lg" id="accept" style="width:100%;margin-bottom:10px">${start > top ? "Mark the course cleared" : `Start at ${esc(level.cefr)} and clear the rest`}</button>` : ""}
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

  function persist() { try { localStorage.setItem(saveKey(), JSON.stringify(S)); } catch (e) {} }
  function savedFor() {
    try { const r = JSON.parse(localStorage.getItem(saveKey())); return r && r.exercises && r.index < r.exercises.length ? r : null; } catch (e) { return null; }
  }
  // Saved lessons keep their already-built exercises, so refresh anything derived from course data
  // (e.g. match-pair labels) with the current logic. Progress is untouched.
  function repair(r) {
    const byT = new Map(course().levels.flatMap(l => l.units.flatMap(u => u.vocab)).map(v => [Engine.clean(v.t), v.en]));
    r.exercises.forEach(e => { if (e.type === "match") e.pairs.forEach(p => { const en = byT.get(p.t); if (en) p.en = Engine.matchLabel(en); }); });
    return r;
  }
  function resume() { const r = savedFor(); if (!r) return; S = repair(r); App.state.view = "lesson"; mount(); show(); }
  const clearSave = () => localStorage.removeItem(saveKey());

  /* ---------- shell ---------- */
  function mount() {
    document.body.dataset.lang = App.state.prog.lang;
    root().innerHTML = `<div class="lesson"><div class="l-top"><button class="btn icon" id="x" title="Save & exit">✕</button><button class="btn icon" id="pv" title="Back (←)">‹</button>
      <div class="track"><i id="tr"></i></div><button class="btn icon" id="nx" title="Next (→)">›</button><span class="combo" id="cb"></span></div>
      <div class="l-body"><div class="stage" id="stage"></div></div><div class="bar-b" id="bar"><div class="bar-in"><div class="fb" id="fb"></div><div class="row" id="acts"></div></div></div></div>`;
    $("#x").onclick = exit; $("#pv").onclick = () => go(-1); $("#nx").onclick = () => go(1);
    if (keyHandler) document.removeEventListener("keydown", keyHandler);
    keyHandler = e => {
      if (!S || document.querySelector(".scrim") || /INPUT/.test(document.activeElement.tagName)) return;
      if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
      else if (e.key === "Enter") { const b = $("#primary"); if (b && !b.disabled) { e.preventDefault(); b.click(); } }
    };
    document.addEventListener("keydown", keyHandler);
  }
  function exit() {
    Speech.stop(); Speech.abort(); persist(); document.removeEventListener("keydown", keyHandler); keyHandler = null;
    S = null; App.state.view = "home"; App.state.tab = "learn"; App.home();
  }
  function go(d) {
    const n = S.index + d; if (n < 0) return;
    if (n >= S.exercises.length) return finish();
    // a placement test ends at the first level the learner cannot hold
    if (S.mode === "place" && d > 0) {
      const from = S.exercises[S.index].pl, to = S.exercises[n].pl;
      if (from !== to && !blockOk(S.byLevel[from])) return finishPlacement();
    }
    S.index = n; persist(); show();
  }
  function setBar({ fb, primary, ghost }) {
    const bar = $("#bar"); bar.className = "bar-b " + (fb ? fb.kind : "");
    $("#fb").innerHTML = fb ? `<b>${fb.title}</b>${fb.sub ? `<span>${fb.sub}</span>` : ""}` : "";
    $("#acts").innerHTML = (ghost ? `<button class="btn ghost" id="ghost">${ghost.label}</button>` : "") + (primary ? `<button class="btn primary lg" id="primary" ${primary.disabled ? "disabled" : ""}>${primary.label}</button>` : "");
    if (ghost) $("#ghost").onclick = ghost.fn; if (primary) $("#primary").onclick = primary.fn;
  }
  function updateTop() {
    $("#tr").style.width = Math.round(S.index / S.exercises.length * 100) + "%";
    $("#cb").textContent = S.combo >= 3 ? `🔥 ${S.combo}` : "";
    $("#pv").disabled = S.index === 0;
  }

  /* ---------- helpers ---------- */
  const strip = w => w.toLowerCase().replace(/[.,!?;:„"“”'’()]/g, "");
  function hl(text, words) {
    if (!words || !words.length) return esc(text);
    const set = new Set(words.map(strip));
    return text.split(/(\s+)/).map(p => /^\s+$/.test(p) ? p : set.has(strip(p)) ? `<span class="hl">${esc(p)}</span>` : esc(p)).join("");
  }
  const speak = (t, slow) => (slow ? Speech.speakSlow(t) : Speech.speak(t));
  const audioBtns = t => Speech.hasVoice() ? `<div class="audio-row"><button class="btn" data-say>🔊 Hear it</button><button class="btn" data-slow>🐢 Slow</button></div>` : "";
  function wireAudio(root_, t) {
    const a = root_.querySelector("[data-say]"), b = root_.querySelector("[data-slow]");
    if (a) a.onclick = () => speak(t); if (b) b.onclick = () => speak(t, true);
  }
  const voiceNote = () => Speech.hasVoice() ? "" : `<div class="notice">No ${esc(course().name)} voice was found in this browser, so audio is off. Use the pronunciation guide shown under each word. Chrome with a network connection usually has one.</div>`;
  const pic = e => e ? `<div class="pic">${e}</div>` : "";
  const pron = sc => sc >= .95 ? "p5" : sc >= .85 ? "p4" : sc >= .65 ? "p3" : sc >= .5 ? "p2" : "p1";

  function xpPop(n) { const d = document.createElement("div"); d.className = "xpf"; d.textContent = "+" + n + " XP"; document.body.appendChild(d); setTimeout(() => d.remove(), 1000); }

  /* ---------- scoring ---------- */
  function wordStat(key, ok) {
    if (!key) return; const w = App.L().words, r = w[key] || (w[key] = { c: 0, w: 0 });
    ok ? r.c++ : r.w++;
  }
  function register(ok, key, kind) {
    if (S.scored[S.index]) return false;        // revisiting an exercise never double-counts
    S.scored[S.index] = true; S.total++; App.L().total++;
    if (S.mode === "place") {
      const lvl = S.exercises[S.index].pl || 0;
      const b = S.byLevel[lvl] || (S.byLevel[lvl] = { r: 0, t: 0 });
      b.t++; if (ok) b.r++;
    }
    wordStat(key, ok);
    if (ok) {
      S.right++; App.L().right++; S.combo++; S.bestCombo = Math.max(S.bestCombo, S.combo);
      const g = (kind === "speak" ? 15 : 10) + (S.combo >= 3 ? 2 : 0); S.xp += g; xpPop(g);
      if (kind === "speak") { S.reps++; App.L().reps++; }
      S.combo >= 3 && S.combo % 3 === 0 ? Sound.combo(S.combo) : Sound.correct();
    } else { S.combo = 0; Sound.wrong(); }
    App.Store.save(); persist(); updateTop(); return true;
  }
  const next = fb => setBar({ fb, primary: { label: "Continue", fn: () => go(1) } });

  /* ---------- renderers ---------- */
  const R = {
    tip(ex, st) {
      const g = ex.grammar;
      st.innerHTML = `<div class="kick">Before you start</div><div class="q">${esc(g.title)}</div><div class="grammar">${g.explanation}</div>
        <div class="opts">${(g.examples || []).map((e, i) => `<div class="bub"><div style="flex:1"><div class="tt">${esc(e.t)}</div><div class="en">${esc(e.en)}</div></div>${Speech.hasVoice() ? `<button class="btn icon" data-i="${i}">🔊</button>` : ""}</div>`).join("")}</div>`;
      st.querySelectorAll("[data-i]").forEach(b => b.onclick = () => speak(g.examples[b.dataset.i].t));
      setBar({ primary: { label: "Got it", fn: () => go(1) } });
    },
    flashcard(ex, st) {
      st.innerHTML = `<div class="kick">New word · ${esc(ex.unitTitle)}</div>${voiceNote()}<div class="big-card">${pic(ex.emoji)}<div class="target">${hl(ex.t, ex.hlT)}</div>
        ${ex.ipa ? `<div class="ipa">say: <b>${esc(ex.ipa)}</b></div>` : ""}<div class="trans"><small>Meaning</small><div>${hl(ex.en, ex.hlEn)}</div></div>${audioBtns(ex.t)}</div>`;
      wireAudio(st, ex.t); setTimeout(() => S && S.exercises[S.index] === ex && speak(ex.t), 250);
      setBar({ primary: { label: "Got it", fn: () => go(1) } });
    },
    speaking(ex, st) {
      st.innerHTML = `<div class="kick">🎤 Speaking</div><div class="q">${esc(ex.prompt)}</div>${voiceNote()}<div class="big-card">${pic(ex.emoji)}
        ${ex.mode === "repeat" ? `<div class="target">${hl(ex.t, ex.hlT)}</div>` : `<div class="target" style="font-size:clamp(26px,5vw,38px)">${esc(ex.en)}</div>`}
        ${ex.mode === "repeat" ? `<div class="trans"><small>Meaning</small><div>${hl(ex.en, ex.hlEn)}</div></div>` : (ex.ipa ? "" : "")}
        ${ex.ipa ? `<div class="ipa">say: <b>${esc(ex.ipa)}</b></div>` : ""}${audioBtns(ex.t)}</div>
        <div id="micwrap"></div><div class="hint" id="hint"></div><div class="pron hide" id="pron"></div>`;
      wireAudio(st, ex.t);
      const mw = $("#micwrap"), hint = $("#hint");
      const selfRate = reason => {
        mw.innerHTML = ""; hint.textContent = reason;
        const box = document.createElement("div"); box.className = "rate";
        [["Nailed it", true, "good"], ["Almost", true, ""], ["Need practice", false, ""]].forEach(([l, ok, cls]) => {
          const b = document.createElement("button"); b.className = "btn " + cls; b.textContent = l;
          b.onclick = () => { box.remove(); register(ok, ex.t, ok ? "speak" : "x"); next(ok ? { kind: "good", title: "Nice work" } : { kind: "bad", title: "Keep at it", sub: `Say it again: ${esc(ex.t)}` }); };
          box.appendChild(b);
        });
        hint.after(box);
      };
      if (!Speech.sttAvailable()) { selfRate("Speech recognition isn't available here. Say it out loud, then rate yourself."); }
      else {
        mw.innerHTML = `<button class="mic" id="mic" title="Tap and speak">🎙️</button>`; hint.textContent = "Tap the mic and say it";
        $("#mic").onclick = async () => {
          const m = $("#mic"); m.classList.add("rec"); hint.textContent = "Listening…";
          const r = await Speech.listen(ex.t); m.classList.remove("rec");
          if (r.error === "permission-denied") return hint.textContent = "Microphone blocked. Allow it in your browser's site settings, then try again.";
          if (r.error === "language-not-supported" || r.error === "service-not-allowed") return selfRate(`This browser can't recognise ${course().name}. Say it out loud, then rate yourself.`);
          if (r.error) return hint.textContent = r.error === "timeout" || r.error === "none" || r.error === "no-speech" ? "I didn't catch that. Tap the mic and try again." : "Couldn't listen. Try again.";
          const pct = Math.round(r.score * 100), ws = Speech.wordScores(r.transcript, ex.t), p = $("#pron");
          p.classList.remove("hide");
          p.innerHTML = `<small>Your pronunciation</small>${ws.map(w => `<span class="pw ${pron(w.score)}">${esc(w.word)}</span>`).join("")}
            <div class="legend"><span><i style="background:#1fa463"></i>Perfect</span><span><i style="background:#8fd9a8"></i>Good</span><span><i style="background:#ffd95a"></i>Fair</span><span><i style="background:#ffa94d"></i>Poor</span><span><i style="background:#ff6b6b"></i>Missed</span></div>`;
          hint.innerHTML = `I heard: “${esc(r.transcript || "…")}”`;
          if (r.success) { m.disabled = true; register(true, ex.t, "speak"); next({ kind: "good", title: `Great pronunciation · ${pct}%` }); }
          else { hint.innerHTML += ` · ${pct}% match, try again`; setBar({ fb: { kind: "bad", title: `Close · ${pct}%`, sub: "Listen once more, then try again" }, ghost: { label: "Skip", fn: () => go(1) } }); }
        };
      }
      setBar({ ghost: { label: "Skip", fn: () => go(1) } });
      if (ex.mode === "repeat") setTimeout(() => S && S.exercises[S.index] === ex && speak(ex.t), 200);
    },
    listen(ex, st) {
      st.innerHTML = `<div class="kick">Listening</div><div class="q">What did you hear?</div><button class="listen-btn" id="lb" title="Play">🔊</button><div class="opts" id="opts"></div>`;
      $("#lb").onclick = () => speak(ex.audio); setTimeout(() => S && S.exercises[S.index] === ex && speak(ex.audio), 250);
      choices(ex, ex.audio);
    },
    choice(ex, st) {
      st.innerHTML = `<div class="kick">${ex.grammar ? "Grammar check" : "Choose"}</div><div class="q">${esc(ex.question)}${ex.audioQ && Speech.hasVoice() ? ` <button class="btn icon" id="aq">🔊</button>` : ""}</div><div class="opts" id="opts"></div>`;
      const a = $("#aq"); if (a) a.onclick = () => speak(ex.audioQ);
      choices(ex, ex.grammar ? null : ex.answer);
    },
    match(ex, st) {
      const L_ = Engine.shuffle(ex.pairs.map((p, i) => ({ k: i, v: p.t }))), R_ = Engine.shuffle(ex.pairs.map((p, i) => ({ k: i, v: p.en })));
      st.innerHTML = `<div class="kick">Match the pairs</div><div class="q">Tap a ${esc(course().name)} word, then its meaning</div><div class="pairs"><div class="opts" id="ml"></div><div class="opts" id="mr"></div></div>`;
      let sel = null, left = ex.pairs.length, miss = 0;
      const mk = (list, el, side) => list.forEach(it => {
        const b = document.createElement("button"); b.className = "opt"; b.textContent = it.v; b.dataset.k = it.k;
        b.onclick = () => {
          Sound.tap(); if (side === "l") { speak(it.v); }
          if (!sel || sel.side === side) { sel && sel.b.classList.remove("sel"); sel = { side, b, k: it.k }; b.classList.add("sel"); return; }
          if (sel.k === it.k) { [sel.b, b].forEach(x => { x.classList.remove("sel"); x.classList.add("done"); }); Sound.correct(); wordStat(ex.pairs[it.k].t, miss === 0); sel = null;
            if (!--left) { register(miss === 0, null, "m"); next({ kind: "good", title: miss ? "Matched" : "Perfect match" }); } }
          else { miss++; wordStat(ex.pairs[sel.k].t, false); Sound.wrong(); [sel.b, b].forEach(x => { x.classList.add("bad"); setTimeout(() => x.classList.remove("bad", "sel"), 400); }); sel = null; }
        }; el.appendChild(b);
      });
      mk(L_, $("#ml"), "l"); mk(R_, $("#mr"), "r"); setBar({ ghost: { label: "Skip", fn: () => go(1) } });
    },
    order(ex, st) {
      st.innerHTML = `<div class="kick">Build the sentence</div><div class="q">${ex.emoji ? ex.emoji + " " : ""}${esc(ex.en)}</div><div class="slot" id="slot"></div><div class="bank" id="bank"></div>`;
      const slot = $("#slot"), bank = $("#bank"), chosen = [];
      const draw = () => {
        slot.innerHTML = ""; chosen.forEach((c, i) => { const b = document.createElement("button"); b.className = "chip in"; b.textContent = ex.words[c]; b.onclick = () => { chosen.splice(i, 1); draw(); }; slot.appendChild(b); });
        bank.querySelectorAll(".chip").forEach(b => b.classList.toggle("used", chosen.includes(+b.dataset.i)));
        setBar({ primary: { label: "Check", disabled: !chosen.length, fn: check }, ghost: { label: "Skip", fn: () => go(1) } });
      };
      ex.words.forEach((w, i) => { const b = document.createElement("button"); b.className = "chip"; b.textContent = w; b.dataset.i = i; b.onclick = () => { Sound.tap(); chosen.push(i); draw(); }; bank.appendChild(b); });
      const check = () => {
        const got = chosen.map(i => ex.words[i]).join(" "), want = ex.answer.join(" "), ok = got === want;
        register(ok, null, "o"); Speech.hasVoice() && speak(ex.answer.join(" "));
        next(ok ? { kind: "good", title: "Perfect", sub: esc(want) } : { kind: "bad", title: "Not quite", sub: `Answer: ${esc(want)}` });
      };
      draw();
    },
    fill(ex, st) {
      st.innerHTML = `<div class="kick">Fill in the blank</div><div class="sentence">${esc(ex.sentence).replace("___", '<span class="blank" id="bl">&nbsp;&nbsp;&nbsp;</span>')}</div><div class="trans" style="margin-bottom:20px"><small>Meaning</small><div>${esc(ex.en)}</div></div><div class="opts" id="opts"></div>`;
      const box = $("#opts");
      ex.bank.forEach(w => {
        const b = document.createElement("button"); b.className = "opt"; b.textContent = w;
        b.onclick = () => {
          const ok = w === ex.answer; $("#bl").textContent = ex.answer;
          box.querySelectorAll(".opt").forEach(x => { x.style.pointerEvents = "none"; if (x.textContent === ex.answer) x.classList.add("good"); else if (x === b) x.classList.add("bad"); else x.classList.add("dim"); });
          register(ok, ex.answer, "f"); Speech.hasVoice() && speak(ex.full);
          next(ok ? { kind: "good", title: "Correct", sub: esc(ex.full) } : { kind: "bad", title: "Not quite", sub: esc(ex.full) });
        }; box.appendChild(b);
      });
      setBar({ ghost: { label: "Skip", fn: () => go(1) } });
    },
    dialogue(ex, st) {
      st.innerHTML = `<div class="kick">Conversation</div><div class="q">Read it aloud, then listen</div><div class="dlg">${ex.lines.map((l, i) => `<div class="bub"><div style="flex:1"><b>${esc(l.speaker)}</b><div class="tt">${esc(l.t.replace("___", App.state.profile.name))}</div><div class="en">${esc(l.en.replace("___", App.state.profile.name))}</div></div>${Speech.hasVoice() ? `<button class="btn icon" data-i="${i}">🔊</button>` : ""}</div>`).join("")}</div>`;
      st.querySelectorAll("[data-i]").forEach(b => b.onclick = () => { const t = ex.lines[b.dataset.i].t; t.includes("___") ? Speech.speakTemplate(t, App.state.profile.name) : speak(t); });
      setBar({ primary: { label: "Continue", fn: () => go(1) } });
    }
  };

  function choices(ex, speakKey) {
    const box = $("#opts"); const key = ex.type === "listen" ? ex.audio : (ex.grammar ? null : ex.answer);
    ex.choices.forEach(c => {
      const b = document.createElement("button"); b.className = "opt"; b.innerHTML = `<span>${esc(c)}</span>`;
      b.onclick = () => {
        Sound.tap(); const ok = c === ex.answer;
        box.querySelectorAll(".opt").forEach(x => { x.style.pointerEvents = "none"; const v = x.firstChild.textContent;
          if (v === ex.answer) { x.classList.add("good"); if (ex.emoji) x.insertAdjacentHTML("beforeend", `<span class="pe">${ex.emoji}</span>`); } else if (x === b) x.classList.add("bad"); else x.classList.add("dim"); });
        register(ok, key, "c");
        if (ex.type === "choice" && !ex.grammar) speak(ex.answer);
        next(ok ? { kind: "good", title: "Correct" } : { kind: "bad", title: "Not quite", sub: `Answer: ${esc(ex.answer)}` });
      }; box.appendChild(b);
    });
    setBar({ ghost: { label: "Skip", fn: () => go(1) } });
  }

  function show() {
    Speech.stop(); Speech.abort();
    const ex = S.exercises[S.index], st = $("#stage");
    st.style.animation = "none"; void st.offsetWidth; st.style.animation = "";
    updateTop(); R[ex.type](ex, st);
  }

  /* ---------- finish ---------- */
  function finish() {
    if (S.mode === "test") return finishTest();
    if (S.mode === "place") return finishPlacement();
    document.removeEventListener("keydown", keyHandler); keyHandler = null;
    const acc = S.total ? S.right / S.total : 1, stars = acc >= .9 ? 3 : acc >= .6 ? 2 : 1, s = App.L();
    if (S.mode === "unit") {
      const prev = s.units[S.unitId] || { attempts: 0, acc: 0, stars: 0 };
      s.units[S.unitId] = { stars: Math.max(prev.stars, stars), acc: Math.max(prev.acc, acc), attempts: prev.attempts + 1 };
    }
    s.lessons++; if (stars === 3) s.perfect++;
    App.state.prog.bestCombo = Math.max(App.state.prog.bestCombo, S.bestCombo);
    const bonus = 20; App.logActivity({ xp: S.xp + bonus, reps: S.reps, lesson: 1 });
    const badges = App.checkBadges(); App.Store.save(); clearSave();
    const sum = S; S = null; Sound.win(); App.confetti(stars === 3 ? 110 : 60);
    root().innerHTML = `<div class="results view"><div class="r-in"><div class="r-emoji">${stars === 3 ? "🏆" : stars === 2 ? "🎉" : "👏"}</div>
      <div class="h1" style="margin-top:8px">${stars === 3 ? "Flawless" : stars === 2 ? "Well done" : "Lesson complete"}</div>
      <div class="r-stars">${[1, 2, 3].map(n => n <= stars ? "★" : "<s>★</s>").join("")}</div>
      <div class="r-grid"><div class="stat"><small>Accuracy</small><span class="big">${Math.round(acc * 100)}%</span></div><div class="stat"><small>XP earned</small><span class="big">+${sum.xp + bonus}</span></div>
      <div class="stat"><small>Best combo</small><span class="big">${sum.bestCombo}</span></div><div class="stat"><small>Speaking reps</small><span class="big">${sum.reps}</span></div></div>
      ${badges.length ? `<div class="card" style="margin-bottom:18px"><h3>New badge${badges.length > 1 ? "s" : ""}</h3>${badges.map(b => `<div class="row" style="padding:6px 0"><span style="font-size:32px">${b.icon}</span><div><b>${esc(b.name)}</b><div class="empty">${esc(b.desc)}</div></div></div>`).join("")}</div>` : ""}
      <button class="btn primary lg" id="done" style="width:100%">Continue</button></div></div>`;
    $("#done").onclick = () => { App.state.view = "home"; App.state.tab = "learn"; App.home(); };
    document.addEventListener("keydown", function h(e) { if (e.key === "Enter" && $("#done")) { document.removeEventListener("keydown", h); $("#done").click(); } });
  }

  return { start, review, resume, savedFor, testOut, placement };
})();
