/* ---------- library ---------- */
$("#search").addEventListener("input", (e) => loadLibrary(e.target.value));

async function loadLibrary(q) {
  const { items } = await api("/api/generations" + (q ? `?q=${encodeURIComponent(q)}` : ""));
  const g = $("#gallery");
  g.innerHTML = "";
  if (!items.length) {
    g.innerHTML = `<p style="color:var(--muted)">No generations yet — build one in Studio.</p>`;
    return;
  }
  items.forEach((rec) => g.appendChild(card(rec)));
  items.filter((r) => r.status === "running" || r.status === "queued")
    .forEach((r) => pollUntilDone(r.id));
}

function card(rec) {
  const el = document.createElement("article");
  el.className = "card";
  const media = rec.output_path
    ? rec.output_path.endsWith(".png")
      ? `<img src="/outputs/${rec.output_path}" alt="" />`
      : `<video src="/outputs/${rec.output_path}" muted loop playsinline
            onmouseover="this.play()" onmouseout="this.pause()"></video>`
    : `<div class="placeholder">${rec.status === "failed" ? "⚠ failed" : "⏳ " + rec.status}</div>`;
  el.innerHTML = `
    <div class="card-media">${media}
      <button type="button" class="card-del" title="Delete" aria-label="Delete">✕</button>
    </div>
    <div class="card-body">
      <p class="card-title">${escapeHtml(rec.title || "untitled")}</p>
      <div class="card-meta">
        ${rec.pack ? `<span class="pill pack">${escapeHtml(rec.pack)}</span>` : ""}
        <span class="pill">${escapeHtml((rec.model || "").replace(/_/g, " "))}</span>
        <span class="pill status-${rec.status}">${rec.status}</span>
      </div>
      <p class="card-time">${fmtTime(rec.created_at)}</p>
    </div>`;
  el.querySelector(".card-del").addEventListener("click", async (e) => {
    e.stopPropagation();
    if (!confirm(`Delete #${rec.id} "${rec.title || "untitled"}"? This removes the clip too.`)) return;
    await api(`/api/generations/${rec.id}`, { method: "DELETE" }).catch(() => {});
    loadLibrary($("#search").value);
  });
  el.addEventListener("click", () => {
    if (builderDirty() && !confirm("Load this into the builder? Unsaved work will be replaced.")) return;
    openRecord(rec);
  });
  return el;
}

function fmtTime(iso) {
  if (!iso) return "";
  const d = new Date(iso);
  if (isNaN(d)) return "";
  return d.toLocaleString(undefined, { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" });
}

// "Dirty" = the builder holds work that a card-click would clobber.
function builderDirty() {
  const f = builderFields();
  return Boolean((f.subject || "").trim() || (f.action || "").trim() ||
    Object.keys(state.chips || {}).length || $("#category").value || state.promptEdited);
}

/* click a card → load it back into the builder (re-run / fork) */
function openRecord(rec) {
  Object.entries(rec.fields || {}).forEach(([k, v]) => {
    const inp = $(`[name="${k}"]`);
    if (inp) inp.value = v || "";
  });
  const packId = rec.pack || "";
  const cat = packId ? state.packs.find((p) => p.id === packId)?.category || "" : "";
  $("#category").value = cat;
  populatePacks(cat, packId);
  $("#realism").checked = !!rec.realism;
  state.chips = { ...(rec.chips || {}) };
  syncChipUI();
  state.shots = (Array.isArray(rec.shots) ? rec.shots : []).map((s) => ({
    move: s.move || "", energy: s.energy || "", beat: s.beat || "",
  }));
  renderShots();
  const ln = rec.lang === "zh" ? "zh" : "en";
  $("#lang").value = ln;
  document.querySelectorAll(".lang-opt").forEach((b) =>
    b.classList.toggle("is-active", b.dataset.lang === ln));
  $("#model").value = rec.model;
  if (rec.params) {
    $("#aspect").value = rec.params.aspect_ratio || "9:16";
    syncAspectPresets();
    $("#duration").value = rec.params.duration || "5";
    $("#resolution").value = rec.params.resolution || "720p";
    $("#mode").value = rec.params.mode || "fast";
  }
  state.seedImage = rec.seed_image || null;
  $("#seed-name").textContent = rec.seed_image ? "✓ (reused seed)" : "";
  document.querySelector('[data-view="studio"]').click();
  state.promptEdited = false; $("#edited-flag").style.display = "none";
  refreshPreview();
  $("#gen-status").textContent = `Loaded #${rec.id} — edit and Generate to fork it.`;
}

const escapeHtml = (s) => (s || "").replace(/[&<>"]/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

/* ---------- boot ---------- */
function fillSelect(sel, items, noneLabel) {
  $(sel).innerHTML = `<option value="">${noneLabel}</option>` +
    items.map((o) => `<option value="${o.id}">${o.label}</option>`).join("");
}

// Keyboard: Cmd/Ctrl+Enter = Generate (or send the Director message when focused
// there); Esc closes the Director drawer. Never fire Generate while editing a
// field/prompt — that would spend credits mid-typing.
document.addEventListener("keydown", (e) => {
  if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
    const el = e.target;
    if (!$("#director-drawer").hidden && el.closest && el.closest("#director-drawer")) {
      e.preventDefault();
      $("#director-form").requestSubmit();
      return;
    }
    if (el && (el.id === "director-msg" || el.isContentEditable)) return;
    e.preventDefault();
    $("#generate-btn").click();
  } else if (e.key === "Escape" && !$("#director-drawer").hidden) {
    closeDirector();
  }
});

async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (e) {
    const ta = document.createElement("textarea");
    ta.value = text; document.body.appendChild(ta); ta.select();
    document.execCommand("copy"); ta.remove();
  }
}
// Per-field copy icons (prompt + negatives independently).
document.querySelectorAll(".field-copy").forEach((btn) => {
  btn.addEventListener("click", async () => {
    const el = document.getElementById(btn.dataset.target);
    const text = (el?.textContent || "").trim();
    if (!text || text === "—") return;
    await copyText(text);
    btn.classList.add("copied");
    announce((btn.dataset.target === "neg-out" ? "Negatives" : "Prompt") + " copied to clipboard");
    setTimeout(() => btn.classList.remove("copied"), 1100);
  });
});

(async function boot() {
  const b = await api("/api/bootstrap");
  state.packs = b.packs.filter((p) => p.id); // drop the synthetic "none" entry
  state.chipGroups = b.chips || [];
  state.structure = b.structure || { frameworks: [], banks: [] };
  state.models = b.models || [];
  $("#model").innerHTML = b.models.map((m) => `<option value="${m.id}">${m.label}</option>`).join("");
  $("#duration").addEventListener("change", updateCostHint);
  updateCostHint();
  updateGenerateLabel();
  syncAspectPresets();
  renderChips();
  renderShots();
  populateStructure();
  populateCategory();
  populatePacks(""); // default: none / realism-only
  refreshPreview();
})();
