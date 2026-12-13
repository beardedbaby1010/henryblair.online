/* alebani — soft, Apple-like UI sounds (Web Audio, no files). */
const Sound = (() => {
  let ctx = null, muted = localStorage.getItem("ab_muted") === "1";
  const c = () => ctx || (ctx = new (window.AudioContext || window.webkitAudioContext)());
  function tone(freq, start, dur, type = "sine", vol = 0.07) {
    if (muted) return;
    try {
      const a = c(), o = a.createOscillator(), g = a.createGain(), t = a.currentTime + start;
      o.type = type; o.frequency.value = freq;
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.015);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g).connect(a.destination); o.start(t); o.stop(t + dur + 0.02);
    } catch (e) {}
  }
  return {
    isMuted: () => muted,
    toggle() { muted = !muted; localStorage.setItem("ab_muted", muted ? "1" : "0"); return muted; },
    tap() { tone(520, 0, 0.05, "sine", 0.04); },
    correct() { tone(660, 0, 0.12); tone(880, 0.09, 0.18); },
    wrong() { tone(220, 0, 0.18, "triangle", 0.06); },
    combo(n) { tone(660 + Math.min(n, 12) * 30, 0, 0.1); tone(990 + Math.min(n, 12) * 30, 0.08, 0.16); },
    win() { [523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.1, 0.25)); }
  };
})();
