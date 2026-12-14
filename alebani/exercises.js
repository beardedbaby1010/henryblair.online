/* alebani — Exercise engine. Turns a unit into a varied, speaking-first sequence. Pure data. */
const Engine = (() => {
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const sample = (a, n) => shuffle(a).slice(0, n);
  const clean = t => t.replace(/\s*\([^)]*\)\s*$/, "").split(",")[0].split("/")[0].trim();
  // Only the alphabet-style "X, as in word (meaning)" entries are shortened to their meaning;
  // everything else keeps its full text so notes like "please (formal)" are never reduced to "formal".
  const matchLabel = en => { const m = en.match(/^.+,\s*as in .+\(([^)]+)\)\s*$/); return m ? m[1] : en; };

  function poolUpTo(course, levelId) {
    const p = [];
    for (const l of course.levels) if (l.id <= levelId) for (const u of l.units) p.push(...u.vocab);
    return p;
  }
  const distract = (item, pool, n) => sample(pool.filter(p => p.en !== item.en && p.t !== item.t), n);

  function emojiFor(phrase, pool) {
    const words = phrase.toLowerCase().replace(/[.,!?„""]/g, "").split(/\s+/);
    for (const v of pool) {
      if (!v.emoji) continue;
      const vw = clean(v.t).toLowerCase().split(/\s+/).filter(w => w.length > 2);
      if (vw.some(w => words.includes(w))) return v.emoji;
    }
    return null;
  }

  function buildLesson(course, levelId, unit) {
    const pool = poolUpTo(course, levelId);
    const vocab = unit.vocab.filter(v => clean(v.t).length);
    const ex = [], intro = [];
    vocab.forEach(v => {
      const t = clean(v.t);
      intro.push({ type: "flashcard", t, en: v.en, ipa: v.ipa || null, hlT: v.hlT || null, hlEn: v.hlEn || null, emoji: v.emoji || null, unitTitle: unit.title });
      intro.push({ type: "speaking", mode: "repeat", t, en: v.en, ipa: v.ipa || null, hlT: v.hlT || null, hlEn: v.hlEn || null, emoji: v.emoji || null, prompt: "Now you say it" });
    });
    sample(vocab, Math.min(6, vocab.length)).forEach(v => ex.push({
      type: "listen", audio: clean(v.t), answer: v.en, emoji: v.emoji || null,
      choices: shuffle([v.en, ...distract(v, pool, 3).map(d => d.en)])
    }));
    sample(vocab, Math.min(6, vocab.length)).forEach(v => ex.push({
      type: "choice", question: v.en, answer: clean(v.t), emoji: v.emoji || null,
      choices: shuffle([clean(v.t), ...distract(v, pool, 3).map(d => clean(d.t))])
    }));
    for (let i = 0; i < vocab.length; i += 4) {
      const g = vocab.slice(i, i + 4);
      if (g.length >= 3) ex.push({ type: "match", pairs: g.map(v => ({ t: clean(v.t), en: matchLabel(v.en) })) });
    }
    (unit.phrases || []).forEach(p => {
      const words = p.t.split(" ");
      if (words.length >= 2) ex.push({ type: "order", words: shuffle(words), answer: words, en: p.en, emoji: emojiFor(p.t, pool) });
    });
    (unit.phrases || []).forEach(p => {
      const words = p.t.replace(/[.,!?]/g, "").split(" ");
      if (words.length < 2) return;
      const bi = Math.floor(words.length / 2), answer = words[bi];
      const others = sample(pool.map(v => clean(v.t)).filter(w => w && w !== answer && !w.includes(" ")), 3);
      ex.push({ type: "fill", sentence: words.map((w, i) => i === bi ? "___" : w).join(" "), answer, en: p.en, full: p.t, bank: shuffle([answer, ...others]) });
    });
    if (unit.grammar && unit.grammar.examples) unit.grammar.examples.forEach(g => {
      const others = unit.grammar.examples.filter(o => o.en !== g.en).map(o => o.en);
      const ds = sample(others, Math.min(2, others.length));
      if (ds.length < 2) ds.push(...sample(pool.map(v => v.en), 2 - ds.length));
      ex.push({ type: "choice", question: g.t, answer: g.en, choices: shuffle([g.en, ...ds]), grammar: true, audioQ: g.t });
    });
    (unit.phrases || []).forEach(p => ex.push({ type: "speaking", mode: "produce", t: p.t, en: p.en, prompt: "Say it in your own voice", emoji: emojiFor(p.t, pool) }));
    if (unit.dialogue && unit.dialogue.length) ex.push({ type: "dialogue", lines: unit.dialogue.map(l => ({ ...l, emoji: emojiFor(l.t, pool) })) });
    return [...intro, ...shuffle(ex)];
  }

  function buildReview(course, levelId, focus) {
    const pool = poolUpTo(course, levelId);
    if (pool.length < 4) return [];
    const ex = [];
    (focus && focus.length >= 2 ? focus : sample(pool, Math.min(12, pool.length))).forEach(v => {
      ex.push({ type: "speaking", mode: "produce", t: clean(v.t), en: v.en, ipa: v.ipa || null, prompt: "Review — say it", emoji: v.emoji || null });
      ex.push({ type: "listen", audio: clean(v.t), answer: v.en, emoji: v.emoji || null, choices: shuffle([v.en, ...distract(v, pool, 3).map(d => d.en)]) });
    });
    return shuffle(ex);
  }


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


  /* A placement paper: a few graded questions from every level, in order, each
     tagged with the level it came from. The runner walks it from the bottom
     and stops at the first level the learner cannot hold, so almost nobody
     answers all thirty. */
  function buildPlacement(course, perLevel, speakPerLevel) {
    perLevel = perLevel || 4;
    speakPerLevel = speakPerLevel === undefined ? 2 : speakPerLevel;
    const out = [];
    course.levels.forEach(l => {
      const pool = [], say = [];
      l.units.forEach(u => {
        pool.push(...buildLesson(course, l.id, u).filter(e => GRADED.indexOf(e.type) >= 0));
        // a placement test that never asks you to speak is not placing you in
        // this course - produce the phrase where there is one, a word otherwise
        (u.phrases || []).forEach(p => say.push({ type: "speaking", mode: "produce", t: p.t, en: p.en, prompt: "Say it" }));
        (u.vocab || []).forEach(v => { const t = clean(v.t); if (t) say.push({ type: "speaking", mode: "produce", t, en: v.en, ipa: v.ipa || null, prompt: "Say it" }); });
      });
      const block = sample(pool, Math.min(perLevel, pool.length))
        .concat(sample(say, Math.min(speakPerLevel, say.length)));
      shuffle(block).forEach(e => out.push(Object.assign({}, e, { pl: l.id })));
    });
    return out;
  }

  return { buildLesson, buildReview, buildTest, buildPlacement, clean, shuffle, matchLabel };
})();
