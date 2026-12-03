function download(filename, text, type) {
  const blob = new Blob([text], { type: type || "text/plain" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
$("#export-txt").addEventListener("click", () => {
  const t = ($("#prompt-out").textContent || "").trim();
  if (!t) return;
  const neg = ($("#neg-out").textContent || "").trim();
  const lines = ["PROMPT:", t, ""];
  if (neg && neg !== "—") lines.push("NEGATIVES:", neg, "");
  lines.push(`MODEL: ${$("#model").value}`);
  download("prompt.txt", lines.join("\n"));
});

// Cost-tier reminder — credits are real money.
function updateCostHint() {
  const el = $("#cost-hint");
  if (!el) return;
  const m = (state.models || []).find((x) => x.id === $("#model").value);
  const tier = m && m.tier ? m.tier : "$";
  const dur = $("#duration").value;
  if (tier === "free") {
    el.textContent = `Unlimited · enhanced (std + high bitrate) · no credits · ~${dur}s clip`;
    el.className = "hint ok-hint";
    return;
  }
  const word = { "$": "cheap", "$$": "mid", "$$$": "premium" }[tier] || "";
  el.className = "hint";
  el.textContent = `Cost ${tier} (${word}) · ~${dur}s clip · spends real credits`;
}
$("#export-json").addEventListener("click", () => {
  const data = { prompt: $("#prompt-out").textContent, negatives: $("#neg-out").textContent, model: $("#model").value, ...builderState() };
  download("prompt.json", JSON.stringify(data, null, 2), "application/json");
});

// EN / 中文 segmented toggle (drives preview, copy, and generation language).
function setLang(val) {
  $("#lang").value = val;
  document.querySelectorAll(".lang-opt").forEach((b) => {
    const on = b.dataset.lang === val;
    b.classList.toggle("is-active", on);
    b.setAttribute("aria-pressed", on ? "true" : "false");
  });
  applyLangToPreview();
}
document.querySelectorAll(".lang-opt").forEach((b) =>
  b.addEventListener("click", () => setLang(b.dataset.lang)));

/* ---------- live prompt preview (debounced) ---------- */
let t, tt, translating = false;
function schedulePreview() { clearTimeout(t); t = setTimeout(refreshPreview, 250); }

function isChineseNative(m) {
  m = (m || "").toLowerCase();
  return ["seedance", "kling", "wan"].some((x) => m.includes(x));
}
function setLangBadge(txt, cls) {
  const b = $("#lang-badge");
  b.textContent = txt || "";
  b.className = "lang-badge" + (cls ? " " + cls : "");
}
function renderPreview(p, n) {
  // Empty → leave the element truly empty; the CSS :empty placeholder shows a cue
  // (so the source stays clean and it doesn't read as broken on first load).
  $("#prompt-out").textContent = p || "";
  $("#neg-out").textContent = n || "—";
}

// Editable prompt: typing in the preview locks it to the user's wording until reset.
function onPromptEdit() {
  if (state.viewingTranslation) return; // don't capture rendered 中文 as the EN source
  state.promptEdited = true;
  state.enPrompt = ($("#prompt-out").textContent || "").trim();
  state.enNeg = ($("#neg-out").textContent || "").trim();
  $("#edited-flag").style.display = "";
  updateWordMeter();
}
function resetPrompt() {
  state.promptEdited = false;
  $("#edited-flag").style.display = "none";
  refreshPreview();
}
$("#prompt-out").addEventListener("input", onPromptEdit);
$("#neg-out").addEventListener("input", onPromptEdit);
$("#reset-prompt").addEventListener("click", resetPrompt);

// Always assemble English; translation to 中文 is a separate, cached step.
async function refreshPreview() {
  if (state.promptEdited) return; // keep the user's hand-tuned wording
  try {
    const out = await api("/api/assemble", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(builderState()),
    });
    state.enPrompt = out.prompt || "";
    state.enNeg = out.negatives || "";
    updateIgnored(out.ignored);
  } catch (e) {
    setLangBadge("");
    updateIgnored([]);
    renderPreview("(" + e.message + ")", "");
    return;
  }
  applyLangToPreview();
}

// Surface chip ids that resolved to nothing instead of silently dropping them.
function updateIgnored(ignored) {
  const el = $("#ignored-hint");
  if (!el) return;
  if (ignored && ignored.length) {
    el.textContent = `⚠ ignored (unknown id): ${ignored.join(", ")}`;
    el.style.display = "";
    announce(`${ignored.length} chip ${ignored.length === 1 ? "id" : "ids"} ignored as unknown`);
  } else {
    el.textContent = "";
    el.style.display = "none";
  }
}

// Live word-count meter — warns when the prompt exceeds a model's sweet spot.
function updateWordMeter() {
  const words = (state.enPrompt || "").trim().split(/\s+/).filter(Boolean).length;
  const model = ($("#model").value || "").toLowerCase();
  const el = $("#word-count");
  if (!el) return;
  const overKling = model.includes("kling") && words > 50;
  const warn = overKling || words > 80;
  el.textContent = words ? `· ${words} words` : "";
  el.className = "word-count" + (warn ? " warn" : "");
  el.title = overKling
    ? "Over Kling's ~50-word sweet spot — it'll truncate. Drop an axis or trim."
    : warn ? "Long prompt — may truncate on some models. Consider trimming." : "";
  const cc = $("#char-count");
  if (cc) cc.textContent = state.enPrompt ? `${state.enPrompt.length} chars` : "";
  renderBlueprint();
}

function applyLangToPreview() {
  updateWordMeter();
  state.viewingTranslation = false; // becomes true only after 中文 renders
  const lang = $("#lang").value, model = $("#model").value;
  if (lang !== "zh") { setLangBadge(""); renderPreview(state.enPrompt, state.enNeg); return; }
  if (!isChineseNative(model)) {
    renderPreview(state.enPrompt, state.enNeg);
    setLangBadge("中文 ignored — " + model.replace(/_/g, " ") + " isn't Chinese-native; English will be sent", "warn");
    return;
  }
  renderPreview(state.enPrompt, state.enNeg); // show English while translating
  setLangBadge("翻译中… (local, ~10s)", "pending");
  scheduleTranslate();
}

function scheduleTranslate() { clearTimeout(tt); tt = setTimeout(doTranslate, 1100); }
async function doTranslate() {
  if (translating) { scheduleTranslate(); return; }
  if ($("#lang").value !== "zh" || !isChineseNative($("#model").value)) return;
  const enP = state.enPrompt, enN = state.enNeg;
  if (!enP) { setLangBadge(""); return; }
  translating = true;
  try {
    const r = await api("/api/translate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt: enP, negatives: enN, model: $("#model").value }),
    });
    if ($("#lang").value !== "zh" || state.enPrompt !== enP) return; // user moved on
    if (r.ok) { renderPreview(r.prompt, r.negatives); setLangBadge("中文 (local)", "ok"); state.viewingTranslation = true; }
    else { renderPreview(enP, enN); setLangBadge("translator unavailable — English will be sent", "warn"); }
  } catch (e) {
    renderPreview(enP, enN);
    setLangBadge("translate failed — English will be sent", "warn");
  } finally {
    translating = false;
  }
}

$("#builder").addEventListener("input", schedulePreview);
$("#model").addEventListener("change", () => {
  updateCostHint();
  updateGenerateLabel();
  // When the prompt is hand-edited, refreshPreview early-returns — so recompute
  // the badge/word-meter directly; otherwise re-assemble (Kling trim etc.).
  if (state.promptEdited) applyLangToPreview();
  else schedulePreview();
});

/* ---------- seed upload ---------- */
$("#seed-file").addEventListener("change", async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  const fd = new FormData();
  fd.append("file", file);
  const res = await api("/api/upload", { method: "POST", body: fd });
  state.seedImage = res.path;
  $("#seed-name").textContent = "✓ " + file.name;
});

/* ---------- copy the composed prompt (you generate in higgsfield by hand) ---------- */
$("#generate-btn").addEventListener("click", async () => {
  const btn = $("#generate-btn");
  const status = $("#gen-status");
  const text = ($("#prompt-out").textContent || "").trim();
  if (!text) {
    status.textContent = "Nothing to copy yet — add a subject or action below.";
    return;
  }
  try {
    await navigator.clipboard.writeText(text);
  } catch (e) {
    const ta = document.createElement("textarea");
    ta.value = text; document.body.appendChild(ta); ta.select();
    document.execCommand("copy"); ta.remove();
  }
  const was = btn.textContent;
  btn.textContent = "✓ Copied";
  status.textContent = "Prompt copied — paste it into higgsfield, set your reference, and Generate there.";
  if (typeof announce === "function") announce("Prompt copied to clipboard");
  setTimeout(() => { btn.textContent = was; }, 1600);
});

function updateGenerateLabel() {
  $("#generate-btn").textContent = "⧉ Copy prompt";
}

/* ---------- aspect presets (surface format up top) ---------- */
function syncAspectPresets() {
  const a = $("#aspect").value;
  document.querySelectorAll(".aspect-preset").forEach((b) => {
    const on = b.dataset.aspect === a;
    b.classList.toggle("is-active", on);
    b.setAttribute("aria-pressed", on ? "true" : "false");
  });
}
document.querySelectorAll(".aspect-preset").forEach((b) =>
  b.addEventListener("click", () => {
    $("#aspect").value = b.dataset.aspect;
    syncAspectPresets();
    if (state.promptEdited) applyLangToPreview(); else schedulePreview();
  }));
$("#aspect").addEventListener("change", syncAspectPresets);

