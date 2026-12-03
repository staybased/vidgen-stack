/* ---------- Gen Pacer — alert when a generation is (probably) done ----------
   You generate in higgsfield by hand, so the app can't see the exact finish — but
   Seedance render time is consistent, so: hit ▶ when you click Generate and the pacer
   CHIMES + fires an OS notification + flashes the tab title when the time's up, so you
   fire the next shot without staring at the spinner. "loop" keeps a steady cadence for
   back-to-back shots. Duration is remembered. Pure front-end (no higgsfield coupling). */
(function () {
  const el = (id) => document.getElementById(id);
  const KEY = "vidgen.pace.secs";
  let running = false;
  let endAt = 0;
  let ticker = null;
  let audioCtx = null;

  function ensureAudio() {
    try {
      if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      if (audioCtx.state === "suspended") audioCtx.resume();
    } catch (e) { audioCtx = null; }
    return audioCtx;
  }

  function beep(freq, at, dur) {
    if (!audioCtx) return;
    const o = audioCtx.createOscillator(), g = audioCtx.createGain();
    o.connect(g); g.connect(audioCtx.destination);
    o.type = "sine"; o.frequency.value = freq;
    const t = audioCtx.currentTime + at;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(0.35, t + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.start(t); o.stop(t + dur + 0.03);
  }
  function chime() { ensureAudio(); beep(880, 0, 0.18); beep(1175, 0.16, 0.18); beep(1568, 0.32, 0.34); }

  function notify() {
    if (window.Notification && Notification.permission === "granted") {
      try { new Notification("vidgen ✅ shot done", { body: "Generation likely finished — fire the next one." }); }
      catch (e) { /* ignore */ }
    }
  }
  function flashTitle() {
    const orig = document.title;
    let on = true, n = 0;
    const iv = setInterval(() => {
      document.title = on ? "✅ DONE — next shot!" : orig;
      on = !on;
      if (++n > 12) { clearInterval(iv); document.title = orig; }
    }, 600);
  }

  function fire() {
    running = false;
    if (ticker) { clearInterval(ticker); ticker = null; }
    chime(); notify(); flashTitle();
    const c = el("pace-count"); if (c) c.textContent = "✅ done";
    const b = el("pace-start"); if (b) b.textContent = "▶ Start";
    if (el("pace-loop") && el("pace-loop").checked) setTimeout(start, 60);
  }

  function tick() {
    const left = Math.max(0, Math.ceil((endAt - Date.now()) / 1000));
    const c = el("pace-count"); if (c) c.textContent = left + "s";
    if (left <= 0) fire();
  }

  function start() {
    const secs = Math.max(5, Math.min(600, parseInt((el("pace-secs") || {}).value, 10) || 90));
    localStorage.setItem(KEY, String(secs));
    ensureAudio();
    if (window.Notification && Notification.permission === "default") Notification.requestPermission();
    running = true;
    endAt = Date.now() + secs * 1000;
    const b = el("pace-start"); if (b) b.textContent = "⏹ Stop";
    if (ticker) clearInterval(ticker);
    ticker = setInterval(tick, 500);
    tick();
  }
  function stop() {
    running = false;
    if (ticker) { clearInterval(ticker); ticker = null; }
    const b = el("pace-start"); if (b) b.textContent = "▶ Start";
    const c = el("pace-count"); if (c) c.textContent = "";
  }

  // expose so the Scene Runner Copy can kick it off (copy → paste → fire is ~immediate)
  window.pacerStart = () => { if (!running) start(); };

  const btn = el("pace-start");
  if (btn) {
    const saved = localStorage.getItem(KEY);
    if (saved && el("pace-secs")) el("pace-secs").value = saved;
    btn.addEventListener("click", () => (running ? stop() : start()));
  }
})();
