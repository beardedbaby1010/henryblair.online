/* alebani — Speech module. Language-aware TTS + STT with graceful fallbacks. */
const Speech = (() => {
  const synth = window.speechSynthesis;
  const Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
  let lang = "de-DE";
  let voice = null;
  let recognizer = null, micOk = false, micPromise = null;

  const QUALITY = ["google", "natural", "enhanced", "premium", "neural", "online", "wavenet", "anna", "markus", "petra"];
  function pickVoice() {
    if (!synth) return null;
    const all = synth.getVoices();
    const base = lang.slice(0, 2);
    const exact = all.filter(v => v.lang && v.lang.replace("_", "-") === lang);
    const loose = exact.length ? exact : all.filter(v => v.lang && v.lang.toLowerCase().startsWith(base));
    if (!loose.length) return null;
    for (const h of QUALITY) { const m = loose.find(v => v.name.toLowerCase().includes(h)); if (m) return m; }
    return loose[0];
  }
  if (synth) { synth.onvoiceschanged = () => { voice = pickVoice(); }; voice = pickVoice(); }

  function setLanguage(l) {
    lang = l; voice = pickVoice(); recognizer = null;
  }
  // Audio sources, best first: pre-generated neural clips (data/audio-xx.js) -> browser voice -> online fallback (Albanian only).
  const clips = () => ((window.AUDIO || {})[lang.slice(0, 2)]) || {};
  const hasClips = () => Object.keys(clips()).length > 0;
  const online = () => lang.startsWith("sq") && navigator.onLine !== false;
  function hasVoice() { voice = voice || pickVoice(); return !!voice || hasClips() || online(); }
  let player = null;
  function playUrl(url, rate, onend) {
    try {
      if (player) { player.pause(); }
      player = new Audio(url); player.playbackRate = rate; player.preservesPitch = true;
      player.onended = () => onend && onend();
      player.onerror = () => onend && onend();
      player.play().catch(() => onend && onend());
      return true;
    } catch (e) { onend && onend(); return false; }
  }
  const onlineUrl = text => `https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=${lang.slice(0, 2)}&q=${encodeURIComponent(text)}`;
  function sttAvailable() { return !!Rec; }

  function speak(text, { rate = 0.88, onend } = {}) {
    if (synth) synth.cancel();
    if (player) player.pause();
    const clip = clips()[text.trim()];
    if (clip) return playUrl(clip, rate < 0.7 ? 0.7 : 1, onend);
    voice = voice || pickVoice();
    if (!synth || !voice) {
      if (online()) return playUrl(onlineUrl(text), rate < 0.7 ? 0.75 : 1, onend);
      onend && onend(); return false;
    }
    const u = new SpeechSynthesisUtterance(text);
    u.lang = lang; u.voice = voice; u.rate = rate;
    if (onend) u.onend = onend;
    synth.speak(u);
    return true;
  }
  // Lines like "Unë quhem ___." : voice the text around the blank, and say the learner's name in between.
  function speakTemplate(template, name) {
    const parts = template.split("___"), seq = [];
    parts.forEach((p, i) => { const t = p.trim(); if (/[\p{L}]/u.test(t)) seq.push({ text: t }); if (i < parts.length - 1) seq.push({ name: true }); });
    let i = 0;
    const next = () => {
      if (i >= seq.length) return;
      const s = seq[i++];
      if (!s.name) return speak(s.text, { onend: next });
      if (!synth) return next();
      const u = new SpeechSynthesisUtterance(name); u.lang = "en-US"; u.rate = 0.9; u.onend = next; u.onerror = next; synth.speak(u);
    };
    next();
  }
  const speakSlow = (t, o = {}) => speak(t, { ...o, rate: 0.55 });
  const stop = () => { if (synth) synth.cancel(); if (player) player.pause(); };

  function ensureMic() {
    if (micOk) return Promise.resolve(true);
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return Promise.resolve(true);
    if (micPromise) return micPromise;
    micPromise = navigator.mediaDevices.getUserMedia({ audio: true })
      .then(s => { s.getTracks().forEach(t => t.stop()); micOk = true; return true; })
      .catch(() => false).then(r => { micPromise = null; return r; });
    return micPromise;
  }

  function norm(s) {
    return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
      .replace(/ß/g, "ss").replace(/[.,!?;:„"“”'’\-–—()]/g, "").trim().replace(/\s+/g, " ");
  }
  function lev(a, b) {
    const m = a.length, n = b.length; if (!m) return n; if (!n) return m;
    let prev = Array.from({ length: n + 1 }, (_, j) => j);
    for (let i = 1; i <= m; i++) {
      const cur = [i];
      for (let j = 1; j <= n; j++) cur[j] = a[i - 1] === b[j - 1] ? prev[j - 1] : 1 + Math.min(prev[j], cur[j - 1], prev[j - 1]);
      prev = cur;
    }
    return prev[n];
  }
  function similarity(h, e) {
    h = norm(h); e = norm(e); if (!h || !e) return 0; if (h === e) return 1;
    return Math.max(0, 1 - lev(h, e) / Math.max(h.length, e.length));
  }
  function wordScores(heard, expected) {
    const hw = norm(heard).split(" ").filter(Boolean);
    const ew = expected.replace(/[.,!?;:]/g, "").split(" ").filter(Boolean);
    const used = new Set();
    return ew.map(w => {
      let best = { s: 0, i: -1 };
      hw.forEach((x, i) => { if (used.has(i)) return; const s = similarity(x, w); if (s > best.s) best = { s, i }; });
      if (best.i >= 0) used.add(best.i);
      return { word: w, score: best.s };
    });
  }

  function listen(expected, timeoutMs = 7000) {
    return new Promise(async resolve => {
      if (!Rec) return resolve({ error: "unsupported" });
      if (!(await ensureMic())) return resolve({ error: "permission-denied" });
      try {
        if (!recognizer) { recognizer = new Rec(); recognizer.lang = lang; recognizer.interimResults = false; recognizer.maxAlternatives = 3; }
        const rec = recognizer; let done = false;
        const fin = r => { if (done) return; done = true; clearTimeout(tm); resolve(r); };
        const tm = setTimeout(() => { try { rec.stop(); } catch (e) {} fin({ error: "timeout" }); }, timeoutMs);
        rec.onresult = ev => {
          const alts = Array.from(ev.results[0]).map(a => a.transcript.trim());
          let best = { transcript: alts[0] || "", score: 0 };
          for (const t of alts) { const s = similarity(t, expected); if (s > best.score) best = { transcript: t, score: s }; }
          fin({ ...best, success: best.score >= 0.6 });
        };
        rec.onerror = ev => fin({ error: ev.error || "error" });
        rec.onend = () => fin({ error: "none" });
        rec.start();
      } catch (e) { resolve({ error: "exception" }); }
    });
  }
  const abort = () => { if (recognizer) try { recognizer.abort(); } catch (e) {} };

  return { setLanguage, speak, speakTemplate, speakSlow, stop, hasVoice, sttAvailable, listen, abort, similarity, wordScores, norm };
})();
