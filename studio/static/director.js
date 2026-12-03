/* ---------- Director (in-app Claude co-pilot) ---------- */
const DIR_INTRO = 'Director ready. Tell me the shot — "make it more Snyder, ramp on the punch," "fix the floating body," "give me a neon-noir version," "build the ad’s frame prompts." I’ll rewrite the prompt and set the chips; you hit Queue.';
state.dirChatId = null;
function updateDirControls() {
  const c = $("#dir-compress");
  if (c) c.disabled = !state.dirChatId;   // compress needs a persisted chat
}
function openDirector() {
  $("#director-drawer").hidden = false;
  updateDirControls();
  $("#director-msg").focus();
  loadConvoList();
}
function closeDirector() { $("#director-drawer").hidden = true; $("#dir-convos").hidden = true; }
$("#director-open").addEventListener("click", openDirector);
$("#director-close").addEventListener("click", closeDirector);

function dirMsg(role, text) {
  const el = document.createElement("div");
  el.className = "dir-msg " + (role === "user" ? "dir-user" : "dir-bot");
  el.textContent = text;
  $("#director-log").appendChild(el);
  $("#director-log").scrollTop = $("#director-log").scrollHeight;
  return el;
}

function resetLog() { $("#director-log").innerHTML = ""; dirMsg("bot", DIR_INTRO); }

function clearActive() {           // reset to a blank conversation (leave dropdown as-is)
  state.dirChatId = null;
  $("#dir-title").textContent = "";
  resetLog();
  updateDirControls();
}
function newConvo() {
  clearActive();
  $("#dir-convos").hidden = true;  // the explicit "+ New" closes the History list
  $("#director-msg").focus();
}

async function loadConvoList() {
  let chats = [];
  try { chats = await api("/api/chats"); } catch (e) { return; }
  const ul = $("#dir-convos");
  ul.innerHTML = chats.length ? "" : '<li class="convo-empty">No saved chats yet.</li>';
  chats.forEach((c) => {
    const li = document.createElement("li");
    li.className = "convo-item" + (c.id === state.dirChatId ? " is-active" : "");
    const t = document.createElement("button");
    t.type = "button"; t.className = "convo-open"; t.textContent = c.title || "Untitled";
    t.addEventListener("click", () => loadConvo(c.id));
    const r = document.createElement("button");
    r.type = "button"; r.className = "convo-ren"; r.textContent = "✎"; r.title = "Rename";
    r.addEventListener("click", (e) => { e.stopPropagation(); startRename(li, c); });
    const x = document.createElement("button");
    x.type = "button"; x.className = "convo-del"; x.textContent = "✕"; x.title = "Delete";
    x.addEventListener("click", async (e) => {
      e.stopPropagation();
      await api(`/api/chats/${c.id}`, { method: "DELETE" });
      if (c.id === state.dirChatId) clearActive();  // keep the History list open
      loadConvoList();
    });
    li.append(t, r, x);
    ul.appendChild(li);
  });
}

function startRename(li, c) {
  const open = li.querySelector(".convo-open");
  if (!open) return;
  const input = document.createElement("input");
  input.className = "convo-rename-input";
  input.value = c.title || "";
  open.replaceWith(input);
  input.focus();
  input.select();
  let done = false;
  // Restore the row UI LOCALLY (never depend on a network round-trip to undo the
  // input) so a failed fetch can't strand an orphaned editable field.
  const restore = (title) => {
    if (!input.isConnected) return;
    const btn = document.createElement("button");
    btn.type = "button"; btn.className = "convo-open"; btn.textContent = title || "Untitled";
    btn.addEventListener("click", () => loadConvo(c.id));
    input.replaceWith(btn);
  };
  const commit = async () => {
    if (done) return;
    done = true;
    const title = input.value.trim() || c.title || "Untitled";
    restore(title);                       // restore immediately, regardless of network
    try {
      const res = await api(`/api/chats/${c.id}/rename`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
      c.title = res.title;
      if (c.id === state.dirChatId) $("#dir-title").textContent = res.title;
      loadConvoList();                    // best-effort re-sort; UI already valid
    } catch (e) { /* row already restored with the attempted title */ }
  };
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter") { e.preventDefault(); input.blur(); }
    if (e.key === "Escape") { e.stopPropagation(); done = true; restore(c.title); }
  });
  input.addEventListener("blur", commit, { once: true });
}

async function loadConvo(id) {
  let chat;
  try { chat = await api(`/api/chats/${id}`); }
  catch (e) { dirMsg("bot", "Couldn’t open that conversation — try again."); return; }
  state.dirChatId = id;
  updateDirControls();
  $("#dir-title").textContent = chat.title || "";
  $("#dir-convos").hidden = true;
  $("#director-log").innerHTML = "";
  (chat.messages || []).forEach((m) => dirMsg(m.role === "user" ? "user" : "bot", m.content));
  if (!(chat.messages || []).length) dirMsg("bot", DIR_INTRO);
}

$("#dir-new").addEventListener("click", newConvo);
$("#dir-list-toggle").addEventListener("click", () => {
  const ul = $("#dir-convos");
  ul.hidden = !ul.hidden;
  if (!ul.hidden) loadConvoList();
});
$("#dir-compress").addEventListener("click", async () => {
  if (!state.dirChatId) { dirMsg("bot", "Open or start a conversation first — nothing to compress yet."); return; }
  const btn = $("#dir-compress");
  btn.disabled = true;
  const note = dirMsg("bot", "✦ Compressing… summarizing the thread (Opus, ~15s).");
  try {
    const r = await api(`/api/chats/${state.dirChatId}/compress`, { method: "POST" });
    if (r.ok) note.textContent = `✦ Compressed ${r.messages} messages into a summary — the context sent to Opus is now compact (your full thread above is kept).`;
    else if (r.reason === "nothing-to-compress") note.textContent = "Nothing to compress yet — chat a bit first.";
    else note.textContent = "Compress didn't complete — try again.";
  } catch (e) {
    note.textContent = "Compress failed: " + e.message;
  } finally {
    btn.disabled = false;
  }
});
resetLog();

function applyDirectorAction(a) {
  if (!a || typeof a !== "object") return;
  const f = a.set_fields || {};
  Object.entries(f).forEach(([k, v]) => {
    const el = $(`[name="${k}"]`);
    if (el && v != null) el.value = v;
  });
  if (a.pack !== undefined) {
    const packId = a.pack || "";
    const cat = packId ? state.packs.find((p) => p.id === packId)?.category || "" : "";
    $("#category").value = cat;
    populatePacks(cat, packId);
  }
  if (typeof a.realism === "boolean") $("#realism").checked = a.realism;
  if (a.set_chips && typeof a.set_chips === "object") {
    Object.entries(a.set_chips).forEach(([g, v]) => {
      if (v === null || v === "" || (Array.isArray(v) && !v.length)) delete state.chips[g];
      else state.chips[g] = v;
    });
    syncChipUI();
  }
  if (Array.isArray(a.set_shots)) {
    state.shots = a.set_shots.map((s) => ({
      move: s.move || "", energy: s.energy || "", beat: s.beat || "",
    }));
    renderShots();
    if (state.shots.length) $("#shots-panel").open = true;
  }
  if (a.updated_prompt) {
    // Director hand-wrote the prompt → treat as an edited override that sticks.
    state.promptEdited = true;
    state.enPrompt = a.updated_prompt.trim();
    state.enNeg = $("#neg-out").textContent.trim();
    $("#edited-flag").style.display = "";
    renderPreview(state.enPrompt, state.enNeg);
    updateWordMeter();
  } else {
    // Structured steer → re-assemble from the new fields/chips/pack.
    state.promptEdited = false;
    $("#edited-flag").style.display = "none";
    refreshPreview();
  }
  updateCostHint();
}

let dirAttachedImages = [];  // images dropped/attached for the Director to SEE this turn
function dirClearAttach() {
  dirAttachedImages = [];
  const t = $("#dir-attach-tag");
  if (t) { t.style.display = "none"; t.textContent = ""; }
}
function dirSetAttach(path, name) {
  dirAttachedImages.push(path);
  const t = $("#dir-attach-tag");
  if (t) { t.textContent = "🖼 " + name + (dirAttachedImages.length > 1 ? " +" + (dirAttachedImages.length - 1) : ""); t.style.display = ""; }
}

async function sendDirector(msg) {
  msg = (msg || "").trim();
  if (!msg && !dirAttachedImages.length) return;
  dirMsg("user", msg + (dirAttachedImages.length ? " 🖼" : ""));
  $("#director-send").disabled = true;
  const thinking = dirMsg("bot", "🎬 thinking… (Opus, ~30s)");
  const imgs = dirAttachedImages.slice();
  try {
    const r = await api("/api/chat", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: msg || "(see the attached image)",
        chat_id: state.dirChatId,
        state: { ...builderState(), prompt: state.enPrompt },
        images: imgs,
      }),
    });
    dirClearAttach();
    thinking.textContent = r.reply || "(no reply)";
    const isNew = !state.dirChatId;
    state.dirChatId = r.chat_id;
    updateDirControls();          // Compress becomes available once persisted
    $("#dir-title").textContent = r.title || "";
    if (isNew) loadConvoList();   // surface the new chat in History
    applyDirectorAction(r.action);
  } catch (err) {
    thinking.textContent = "Error: " + err.message;
  } finally {
    $("#director-send").disabled = false;
    $("#director-msg").focus();
  }
}

$("#director-form").addEventListener("submit", (e) => {
  e.preventDefault();
  const msg = $("#director-msg").value.trim();
  if (!msg && !dirAttachedImages.length) return;
  $("#director-msg").value = "";
  sendDirector(msg);
});

// Attach an image (click 📎 or drop anywhere on the drawer) for the Director to see.
$("#dir-attach").addEventListener("click", () => $("#dir-file").click());
$("#dir-file").addEventListener("change", async () => {
  const f = $("#dir-file").files && $("#dir-file").files[0];
  if (f) { try { dirSetAttach(await uploadImage(f), f.name); } catch (e) { /* ignore */ } }
  $("#dir-file").value = "";
});
$("#director-drawer").addEventListener("dragover", (e) => e.preventDefault());
$("#director-drawer").addEventListener("drop", async (e) => {
  e.preventDefault();
  const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
  if (f && /^image\//.test(f.type)) { try { dirSetAttach(await uploadImage(f), f.name); } catch (err) { /* ignore */ } }
});

// Enter sends; Shift+Enter inserts a newline.
$("#director-msg").addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    $("#director-form").requestSubmit();
  }
});

// Quick-actions (the retired ✨ Assist modes, folded into the Director).
const DIR_QUICKS = {
  start: "Help me start: from the current settings, suggest a strong concept and draft the opening prompt — set the Story fields, a fitting Look pack, and the camera chips.",
  enhance: "Enhance the current prompt: tighten it to film language, sharpen weak verbs, and apply the seedance-director craft. Keep my intent and update the composer.",
  variations: "Give me 3 distinct variations of the current shot (different camera move / energy / mood). Briefly describe each, then apply the one you recommend.",
  coach: "Coach me: what is the single highest-impact improvement to the current prompt, and why? Apply it if it's clearly better.",
};
document.querySelectorAll(".dir-quick").forEach((b) =>
  b.addEventListener("click", () => { openDirector(); sendDirector(DIR_QUICKS[b.dataset.q]); }));

async function pollUntilDone(id, statusEl) {
  if (state.polling.has(id)) return;
  state.polling.add(id);
  const tick = async () => {
    const rec = await api(`/api/generations/${id}`).catch(() => null);
    if (!rec) return stop();
    if (statusEl) statusEl.textContent = `#${id}: ${rec.status}` + (rec.error ? ` — ${rec.error}` : "");
    if (rec.status === "done" || rec.status === "failed") {
      stop();
      if ($("#library").classList.contains("is-active")) loadLibrary();
      return;
    }
    setTimeout(tick, 5000);
  };
  const stop = () => state.polling.delete(id);
  tick();
}

