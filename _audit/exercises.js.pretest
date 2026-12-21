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

  return { buildLesson, buildReview, clean, shuffle, matchLabel };
})();
