"use strict";

const $ = (sel) => document.querySelector(sel);
const api = async (path, opts) => {
  const r = await fetch(path, opts);
  if (!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || r.statusText);
  return r.json();
};

const state = { seedImage: null, polling: new Set(), packs: [], chipGroups: [], chips: {}, shots: [], structure: { frameworks: [], banks: [] }, enPrompt: "", enNeg: "" };
const escapeAttr = (s) => (s || "").replace(/"/g, "&quot;").replace(/</g, "&lt;");

const CATEGORY_LABELS = {
  photoreal: "Photoreal genres", commercial: "Commercial / product",
  material: "Material / toy", animation: "Animation / illustrated",
  signature: "Director signature",
};
// "signature" is intentionally excluded — it's now its own Director-look selector.
const CATEGORY_ORDER = ["photoreal", "commercial", "material", "animation"];

/* ---------- view switching ---------- */
// Screen-reader announcer — writes to the aria-live region in index.html.
function announce(msg) {
  const el = $("#a11y-status");
  if (el) el.textContent = msg;
}

document.querySelectorAll(".view-tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    document.querySelectorAll(".view-tab").forEach((t) => {
      t.classList.remove("is-active");
      t.setAttribute("aria-current", "false");
    });
    document.querySelectorAll(".view").forEach((v) => v.classList.remove("is-active"));
    tab.classList.add("is-active");
    tab.setAttribute("aria-current", "page");
    $("#" + tab.dataset.view).classList.add("is-active");
    if (tab.dataset.view === "library") loadLibrary();
  });
});

/* ---------- builder fields ---------- */
function builderFields() {
  const f = {};
  ["format", "subject", "subject_type", "action", "camera", "setting", "lighting", "dialogue", "audio"].forEach((k) => {
    const el = $(`[name="${k}"]`);
    if (el) f[k] = el.value;
  });
  return f;
}
const builderState = () => {
  const cat = $("#category").value;
  return {
    fields: builderFields(),
    pack: cat ? $("#pack").value || null : null,
    realism: $("#realism").checked,
    chips: state.chips,
    shots: state.shots,
    capture_baseline: $("#capture-baseline").checked,
    aspect: $("#aspect").value,
    duration: $("#duration").value,
    lang: $("#lang").value || "en",
    model: $("#model").value,
  };
};

