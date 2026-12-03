/* ---------- shot list (multi-cam montage) ---------- */
function chipGroup(key) { return state.chipGroups.find((g) => g.key === key); }
function shotOptions(key, sel) {
  const opts = (chipGroup(key) || {}).options || [];
  return `<option value="">—</option>` +
    opts.map((o) => `<option value="${o.id}"${o.id === sel ? " selected" : ""}>${escapeHtml(o.label)}</option>`).join("");
}
function renderShots() {
  const wrap = $("#shot-list");
  if (!wrap) return;
  wrap.innerHTML = "";
  state.shots.forEach((s, i) => {
    const row = document.createElement("div");
    row.className = "shot-row";
    row.innerHTML =
      `<span class="shot-n">Cam ${i + 1}</span>` +
      `<select class="shot-f shot-move" data-i="${i}" data-k="move" title="Camera move">${shotOptions("camera_move", s.move)}</select>` +
      `<select class="shot-f shot-energy" data-i="${i}" data-k="energy" title="Movement energy">${shotOptions("movement_energy", s.energy)}</select>` +
      `<input class="shot-f shot-beat" data-i="${i}" data-k="beat" placeholder="beat — what happens this shot" value="${escapeAttr(s.beat || "")}" />` +
      `<button type="button" class="shot-del" data-i="${i}" title="Remove shot">✕</button>`;
    wrap.appendChild(row);
  });
}
function onShotEdit(e) {
  const t = e.target;
  if (!t.classList.contains("shot-f")) return;
  const i = +t.dataset.i;
  if (Number.isNaN(i) || !state.shots[i]) return;
  state.shots[i][t.dataset.k] = t.value;
  schedulePreview();
}
$("#shot-list").addEventListener("input", onShotEdit);
$("#shot-list").addEventListener("change", onShotEdit);
$("#shot-list").addEventListener("click", (e) => {
  if (!e.target.classList.contains("shot-del")) return;
  state.shots.splice(+e.target.dataset.i, 1);
  renderShots();
  schedulePreview();
});
$("#add-shot").addEventListener("click", () => {
  state.shots.push({ move: "", energy: "", beat: "" });
  $("#shots-panel").open = true;
  renderShots();
  schedulePreview();
});

/* ---------- Structure mode (framework beat banks → shots) ---------- */
function bankById(id) { return (state.structure.banks || []).find((b) => b.id === id); }
function updateStructureHint() {
  const el = $("#structure-hint");
  const b = bankById($("#structure-bank").value);
  if (!b) { el.textContent = ""; return; }
  const fw = (state.structure.frameworks || []).find((f) => f.id === b.framework);
  const n = $("#structure-compressed").checked ? (b.shots || []).length : (b.shots_full || []).length;
  el.textContent = `${fw ? fw.label : b.framework} · ${(b.pacing || "").replace(/_/g, " ")} pacing · ${b.spectrum} · loads ${n} shots`;
}
function populateStructure() {
  const sel = $("#structure-bank");
  if (!sel) return;
  const banks = state.structure.banks || [];
  sel.innerHTML = banks.length
    ? banks.map((b) => `<option value="${b.id}">${escapeHtml(b.label)}</option>`).join("")
    : `<option value="">— none —</option>`;
  updateStructureHint();
}
$("#structure-bank").addEventListener("change", updateStructureHint);
$("#structure-compressed").addEventListener("change", updateStructureHint);
$("#structure-load").addEventListener("click", () => {
  const b = bankById($("#structure-bank").value);
  if (!b) return;
  const src = $("#structure-compressed").checked ? (b.shots || []) : (b.shots_full || []);
  state.shots = src.map((s) => ({ move: s.move || "", energy: s.energy || "", beat: s.beat || "" }));
  $("#shots-panel").open = true;
  renderShots();
  schedulePreview();
  $("#structure-hint").textContent = `Loaded ${state.shots.length} shots from “${b.label}” — edit below, then Queue.`;
});

// Import a storyboard-<slug>.md (the storyboard skill's deliverable) → native shots.
$("#storyboard-import-btn").addEventListener("click", () => $("#storyboard-file").click());
$("#storyboard-file").addEventListener("change", async (e) => {
  const f = e.target.files[0];
  if (!f) return;
  let res;
  try {
    res = await api("/api/import-storyboard", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ markdown: await f.text() }),
    });
  } catch (err) {
    $("#structure-hint").textContent = "Import failed: " + err.message;
    e.target.value = "";
    return;
  }
  state.shots = (res.shots || []).map((s) => ({ move: s.move || "", energy: s.energy || "", beat: s.beat || "" }));
  if (res.aspect) $("#aspect").value = res.aspect;
  if (res.duration) {
    const opts = [...document.querySelectorAll("#duration option")].map((o) => +o.value);
    $("#duration").value = String(opts.reduce((a, b) =>
      Math.abs(b - +res.duration) < Math.abs(a - +res.duration) ? b : a));
  }
  $("#shots-panel").open = true;
  renderShots();
  if (typeof syncAspectPresets === "function") syncAspectPresets();
  schedulePreview();
  const w = res.warnings || [];
  const note = w.length ? ` · ${w.length} note${w.length > 1 ? "s" : ""}: ${w.join("; ")}` : "";
  $("#structure-hint").textContent = `Imported ${state.shots.length} shots from ${f.name}${note} — edit below, then Queue.`;
  e.target.value = "";  // allow re-importing the same file
});

/* ---------- cascading category → pack ---------- */
function populateCategory() {
  const cats = CATEGORY_ORDER.filter((c) => state.packs.some((p) => p.category === c));
  $("#category").innerHTML =
    `<option value="">— None (realism only) —</option>` +
    cats.map((c) => `<option value="${c}">${CATEGORY_LABELS[c]}</option>`).join("");
}

function populatePacks(category, selectId) {
  const sel = $("#pack");
  if (!category) {
    sel.innerHTML = `<option value="">—</option>`;
    sel.disabled = true;
  } else {
    const inCat = state.packs.filter((p) => p.category === category);
    sel.innerHTML = inCat.map((p) => `<option value="${p.id}">${p.label}</option>`).join("");
    sel.disabled = false;
    if (selectId && inCat.some((p) => p.id === selectId)) sel.value = selectId;
  }
  updatePackHint();
}

function updatePackHint() {
  const cat = $("#category").value;
  const hint = $("#pack-hint");
  if (!cat) {
    hint.textContent = "Realism spine only — no genre look.";
    return;
  }
  const p = state.packs.find((x) => x.id === $("#pack").value);
  hint.textContent = p
    ? `${CATEGORY_LABELS[cat]} · Seedance genre: ${p.seedance_genre || "auto"}`
    : "";
}

$("#category").addEventListener("change", () => {
  populatePacks($("#category").value);
  schedulePreview();
});
$("#pack").addEventListener("change", () => {
  updatePackHint();
  schedulePreview();
});

// ---------- Chip system (data-driven from /api/bootstrap) ----------
const SECTION_LABELS = { capture: "Capture / camera", look: "Look", scene: "Scene detail", effects: "Effects", audio: "Audio" };
function renderChips() {
  const region = $("#chip-region");
  if (!region) return;
  const bySection = {};
  state.chipGroups.forEach((g) => { (bySection[g.section] = bySection[g.section] || []).push(g); });
  let html = "";
  for (const sec of ["capture", "look", "scene", "effects", "audio"]) {
    const groups = bySection[sec];
    if (!groups) continue;
    const open = sec === "capture" ? " open" : "";
    html += `<details class="panel"${open}><summary>${SECTION_LABELS[sec]}</summary><div class="panel-body">` +
      groups.map((g) =>
        `<div class="chip-group"><span class="chip-label" id="cg-${g.key}">${escapeHtml(g.label)}${g.multi ? ' <em>multi</em>' : ''}</span><div class="chips" role="group" aria-labelledby="cg-${g.key}">` +
        g.options.map((o) =>
          `<button type="button" class="chip" data-group="${g.key}" data-id="${o.id}" data-multi="${g.multi}" aria-pressed="false" title="${escapeAttr(o.tokens)}">${escapeHtml(o.label)}</button>`).join("") +
        `</div></div>`).join("") +
      `</div></details>`;
  }
  region.innerHTML = html;
  region.querySelectorAll(".chip").forEach((c) => c.addEventListener("click", () => toggleChip(c)));
  syncChipUI();
}
function toggleChip(c) {
  const g = c.dataset.group, id = c.dataset.id, multi = c.dataset.multi === "true";
  if (multi) {
    const arr = new Set(state.chips[g] || []);
    arr.has(id) ? arr.delete(id) : arr.add(id);
    if (arr.size) state.chips[g] = [...arr]; else delete state.chips[g];
  } else {
    if (state.chips[g] === id) delete state.chips[g]; else state.chips[g] = id;
  }
  syncChipUI();
  schedulePreview();
}
function syncChipUI() {
  document.querySelectorAll("#chip-region .chip").forEach((c) => {
    const sel = state.chips[c.dataset.group];
    const on = Array.isArray(sel) ? sel.includes(c.dataset.id) : sel === c.dataset.id;
    c.classList.toggle("is-on", on);
    c.setAttribute("aria-pressed", on ? "true" : "false");
  });
}

// ---------- Blueprint ----------
function renderBlueprint() {
  const bp = $("#blueprint");
  if (!bp) return;
  const f = builderFields();
  const rows = [];
  const add = (k, v) => { if (v) rows.push(`<div><b>${k}</b> ${escapeHtml(v)}</div>`); };
  add("Subject", f.subject);
  add("Action", f.action);
  add("Setting", f.setting);
  if ($("#category").value) {
    const p = state.packs.find((x) => x.id === $("#pack").value);
    if (p) add("Pack", p.label);
  }
  state.chipGroups.forEach((g) => {
    const sel = state.chips[g.key];
    if (!sel) return;
    const ids = Array.isArray(sel) ? sel : [sel];
    const labels = ids.map((id) => g.options.find((o) => o.id === id)?.label).filter(Boolean).join(", ");
    if (labels) add(g.label, labels);
  });
  bp.innerHTML = rows.length ? `<p class="bp-head">Blueprint</p>${rows.join("")}` : "";
}

// ---------- Export ----------
