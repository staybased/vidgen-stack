/* ---------- Scene Runner ----------
   One card per shot: the locked prompt (+ Copy) and its auto-mapped reference
   images (+ Reveal in Finder + done tick). Goal: copy prompt → drag the ref that's
   already sitting next to it from Finder → Generate. No hunting. */

let _sceneProject = null;

// multipart upload (the JSON `api()` helper can't do files) → returns the saved path
async function uploadImage(file) {
  const fd = new FormData();
  fd.append("file", file);
  const r = await fetch("/api/upload", { method: "POST", body: fd });
  if (!r.ok) throw new Error("upload failed (" + r.status + ")");
  return (await r.json()).path;
}

async function loadSceneProjects() {
  let projects = [];
  try { projects = await api("/api/projects"); } catch (e) { /* ignore */ }
  const sel = $("#scene-project");
  sel.textContent = "";
  if (!projects.length) {
    const o = document.createElement("option");
    o.textContent = "(no projects found)";
    sel.appendChild(o);
    $("#scene-deck").textContent = "";
    $("#scene-status").textContent = "No projects under ~/vidgen-projects with a prompts-*.md yet.";
    return;
  }
  projects.forEach((p) => {
    const o = document.createElement("option");
    o.value = p.dir;
    o.textContent = p.slug;
    sel.appendChild(o);
  });
  await loadScenes(projects[0].dir);
}

async function loadScenes(dir) {
  _sceneProject = dir;
  const deck = $("#scene-deck");
  deck.textContent = "Loading…";
  let data;
  try {
    data = await api("/api/scenes?dir=" + encodeURIComponent(dir));
  } catch (e) {
    deck.textContent = "Failed to load: " + e.message;
    return;
  }
  $("#scene-status").textContent = data.error
    ? data.error
    : `${data.scenes.length} shots · ${data.slug}`;
  deck.textContent = "";
  (data.scenes || []).forEach((s) => deck.appendChild(sceneCard(s, data.slug)));
}

function sceneCard(s, slug) {
  const card = document.createElement("article");
  card.className = "scene-card";

  // an image dropped/picked guides a vision-rewrite (Director SEES it); with "save as
  // ref" ticked it ALSO persists as this shot's reference/seed. onImageFile is the full
  // handler — declared here (a vision-only default) and reassigned once refs + toggle exist.
  let attachedImg = null;
  let setAttached = () => {};
  let onImageFile = async (f) => { try { setAttached(await uploadImage(f), f.name); } catch (e) { /* ignore */ } };
  card.addEventListener("dragover", (e) => { e.preventDefault(); card.classList.add("drag"); });
  card.addEventListener("dragleave", () => card.classList.remove("drag"));
  card.addEventListener("drop", (e) => {
    e.preventDefault();
    card.classList.remove("drag");
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    if (f && /^image\//.test(f.type)) onImageFile(f);
  });

  const head = document.createElement("header");
  const h = document.createElement("span");
  h.className = "scene-n";
  h.textContent = `Shot ${s.n} · ${s.title}`;
  const doneKey = `vidgen.done.${slug}.${s.n}`;
  const doneLbl = document.createElement("label");
  doneLbl.className = "scene-done";
  const cb = document.createElement("input");
  cb.type = "checkbox";
  cb.checked = localStorage.getItem(doneKey) === "1";
  if (cb.checked) card.classList.add("is-done");
  cb.addEventListener("change", () => {
    localStorage.setItem(doneKey, cb.checked ? "1" : "0");
    card.classList.toggle("is-done", cb.checked);
  });
  doneLbl.appendChild(cb);
  doneLbl.appendChild(document.createTextNode(" done"));
  head.appendChild(h);
  head.appendChild(doneLbl);
  card.appendChild(head);

  const body = document.createElement("div");
  body.className = "scene-body";

  // editable prompt + rewrite + save + copy
  const pwrap = document.createElement("div");
  pwrap.className = "scene-prompt";

  const ta = document.createElement("textarea");
  ta.className = "scene-prompt-edit";
  ta.spellcheck = false;
  ta.rows = 7;
  ta.value = s.prompt || "";

  const edited = document.createElement("span");
  edited.className = "scene-edited";
  edited.textContent = s.edited ? "● edited" : "";

  // Rewrite row: instruction + 📎 image + Director rewrite (keeps anchor + look via scene context)
  const rwRow = document.createElement("div");
  rwRow.className = "scene-rw-row";
  const instr = document.createElement("input");
  instr.className = "scene-instr";
  instr.placeholder = "rewrite instruction — e.g. “more handheld, add tension” (or drop an image to match)";
  const fileInput = document.createElement("input");
  fileInput.type = "file";
  fileInput.accept = "image/*";
  fileInput.hidden = true;
  const attachBtn = document.createElement("button");
  attachBtn.className = "mini-btn";
  attachBtn.textContent = "📎";
  attachBtn.title = "Attach an image — the Director will match its look (lighting, palette, mood)";
  attachBtn.addEventListener("click", () => fileInput.click());
  const saveRefLbl = document.createElement("label");
  saveRefLbl.className = "scene-saveref";
  saveRefLbl.title = "Also save the dropped image as a reference / i2v seed for this shot";
  const saveRef = document.createElement("input");
  saveRef.type = "checkbox";
  saveRefLbl.appendChild(saveRef);
  saveRefLbl.appendChild(document.createTextNode(" save as ref"));
  const imgTag = document.createElement("span");
  imgTag.className = "scene-imgtag";
  imgTag.style.display = "none";
  const rewrite = document.createElement("button");
  rewrite.className = "mini-btn";
  rewrite.textContent = "✨ Rewrite";
  rewrite.title = "Director rewrites this prompt with the scene's bible + look locked";

  setAttached = (path, name) => {
    attachedImg = path;
    imgTag.textContent = "🖼 " + name + " ✕";
    imgTag.style.display = "";
    rewrite.textContent = "✨ Rewrite to match image";
  };
  imgTag.addEventListener("click", () => {
    attachedImg = null; imgTag.style.display = "none"; rewrite.textContent = "✨ Rewrite";
  });
  fileInput.addEventListener("change", () => {
    const f = fileInput.files && fileInput.files[0];
    if (f) onImageFile(f);
    fileInput.value = "";
  });

  rewrite.addEventListener("click", async () => {
    let ins = (instr.value || "").trim();
    if (!ins && !attachedImg) { instr.focus(); return; }
    if (!ins && attachedImg) {
      ins = "Rewrite this shot to match the attached reference image's lighting, palette, mood, and composition.";
    }
    rewrite.disabled = true;
    rewrite.textContent = attachedImg ? "rewriting (seeing image)…" : "rewriting…";
    try {
      const r = await api("/api/scenes/rewrite", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ dir: _sceneProject, n: s.n, instruction: ins, image: attachedImg }),
      });
      if (r.ok && r.prompt) {
        ta.value = r.prompt;
        rewrite.textContent = "✓ rewritten — review + Save";
        if (typeof announce === "function") announce(`Shot ${s.n} prompt rewritten`);
      } else {
        rewrite.textContent = r.error ? "✗ " + String(r.error).slice(0, 26) : "✗ no change";
      }
    } catch (e) {
      rewrite.textContent = "✗ " + e.message.slice(0, 26);
    }
    setTimeout(() => {
      rewrite.textContent = attachedImg ? "✨ Rewrite to match image" : "✨ Rewrite";
      rewrite.disabled = false;
    }, 2400);
  });
  rwRow.appendChild(instr);
  rwRow.appendChild(attachBtn);
  rwRow.appendChild(saveRefLbl);
  rwRow.appendChild(fileInput);
  rwRow.appendChild(imgTag);
  rwRow.appendChild(rewrite);

  // Action row: Save (persist override) + Copy (current textarea text)
  const btnRow = document.createElement("div");
  btnRow.className = "scene-btn-row";
  const save = document.createElement("button");
  save.className = "mini-btn";
  save.textContent = "💾 Save";
  save.addEventListener("click", async () => {
    save.disabled = true;
    save.textContent = "saving…";
    try {
      await api("/api/scenes/save-prompt", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ dir: _sceneProject, n: s.n, prompt: ta.value }),
      });
      save.textContent = "✓ Saved";
      edited.textContent = "● edited";
      if (typeof announce === "function") announce(`Shot ${s.n} prompt saved`);
    } catch (e) {
      save.textContent = "✗ failed";
    }
    setTimeout(() => { save.textContent = "💾 Save"; save.disabled = false; }, 1400);
  });
  const copy = document.createElement("button");
  copy.className = "mini-btn primary";
  copy.textContent = "⧉ Copy";
  copy.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(ta.value || ""); } catch (e) { /* ignore */ }
    copy.textContent = "✓ Copied";
    if (typeof announce === "function") announce(`Shot ${s.n} prompt copied`);
    if (window.pacerStart) window.pacerStart();   // copy → paste → fire → start the render timer
    setTimeout(() => { copy.textContent = "⧉ Copy"; }, 1200);
  });
  btnRow.appendChild(save);
  btnRow.appendChild(copy);
  btnRow.appendChild(edited);

  pwrap.appendChild(ta);
  pwrap.appendChild(rwRow);
  pwrap.appendChild(btnRow);
  body.appendChild(pwrap);

  // reference thumbnails + reveal
  const refs = document.createElement("div");
  refs.className = "scene-refs";

  // previz: a FREE first-frame still (board review + an i2v init frame to drag)
  const pv = document.createElement("figure");
  pv.className = "scene-ref scene-previz";
  const pvImg = document.createElement("img");
  pvImg.loading = "lazy";
  pvImg.alt = "previz first frame";
  const hasPv = s.previz && s.previz.exists;
  if (hasPv) pvImg.src = "/api/scenes/thumb?path=" + encodeURIComponent(s.previz.path) + "&t=" + Date.now();
  else pvImg.style.display = "none";
  const pvCap = document.createElement("figcaption");
  pvCap.textContent = "previz · first frame";
  const pvBtn = document.createElement("button");
  pvBtn.className = "mini-btn";
  pvBtn.textContent = hasPv ? "🎬 Re-previz" : "🎬 Previz (free)";
  pvBtn.title = "Generate a free grok still of this shot — board review + i2v init frame";
  const pvReveal = document.createElement("button");
  pvReveal.className = "mini-btn";
  pvReveal.textContent = "📂 Reveal";
  pvReveal.disabled = !hasPv;
  pvReveal.addEventListener("click", async () => {
    if (!(s.previz && s.previz.path)) return;
    try {
      await api("/api/reveal", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ path: s.previz.path }) });
      pvReveal.textContent = "📂 Revealed"; setTimeout(() => { pvReveal.textContent = "📂 Reveal"; }, 1500);
    } catch (e) { pvReveal.textContent = "failed"; }
  });
  pvBtn.addEventListener("click", async () => {
    pvBtn.disabled = true;
    pvBtn.textContent = "generating still… (~1 min)";
    try {
      const r = await api("/api/scenes/previz", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ dir: _sceneProject, n: s.n }) });
      if (r.ok && r.path) {
        s.previz = { path: r.path, exists: true };
        pvImg.src = "/api/scenes/thumb?path=" + encodeURIComponent(r.path) + "&t=" + Date.now();
        pvImg.style.display = "";
        pvReveal.disabled = false;
        pvBtn.textContent = "🎬 Re-previz";
        if (typeof announce === "function") announce(`Shot ${s.n} previz generated`);
      } else {
        pvBtn.textContent = r.error ? "✗ " + String(r.error).slice(0, 22) : "✗ failed";
        setTimeout(() => { pvBtn.textContent = "🎬 Previz (free)"; }, 2600);
      }
    } catch (e) {
      pvBtn.textContent = "✗ " + e.message.slice(0, 22);
      setTimeout(() => { pvBtn.textContent = "🎬 Previz (free)"; }, 2600);
    }
    pvBtn.disabled = false;
  });
  const pvRow = document.createElement("div");
  pvRow.className = "scene-pv-row";
  pvRow.appendChild(pvBtn);
  pvRow.appendChild(pvReveal);
  pv.appendChild(pvImg);
  pv.appendChild(pvCap);
  pv.appendChild(pvRow);
  refs.appendChild(pv);
  if (!(s.refs || []).length) {
    const none = document.createElement("p");
    none.className = "hint";
    none.textContent = "no reference (text-to-video)";
    refs.appendChild(none);
  }
  (s.refs || []).forEach((r) => refs.appendChild(makeRefFigure(r)));
  body.appendChild(refs);

  // full image handler: vision-rewrite always; persist as a reference when "save as ref"
  onImageFile = async (file) => {
    let path;
    try { path = await uploadImage(file); } catch (e) { return; }
    setAttached(path, file.name);
    if (saveRef.checked) {
      try {
        const r = await api("/api/scenes/add-ref", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ dir: _sceneProject, n: s.n, src: path }),
        });
        if (r.ok && r.ref) {
          refs.appendChild(makeRefFigure(r.ref));
          if (typeof announce === "function") announce(`Image saved as reference for shot ${s.n}`);
        }
      } catch (e) { /* ignore */ }
    }
  };

  card.appendChild(body);
  return card;
}

// One reference thumbnail: image + name + Reveal-in-Finder (used for auto + added refs).
function makeRefFigure(r) {
  const fig = document.createElement("figure");
  fig.className = "scene-ref" + (r.exists ? "" : " missing") + (r.added ? " added" : "");
  const img = document.createElement("img");
  img.loading = "lazy";
  img.alt = r.name;
  if (r.exists) img.src = "/api/scenes/thumb?path=" + encodeURIComponent(r.path) + (r.added ? "&t=" + Date.now() : "");
  const cap = document.createElement("figcaption");
  cap.textContent = r.name + (r.exists ? (r.added ? " · added" : "") : " — missing");
  const rev = document.createElement("button");
  rev.className = "mini-btn";
  rev.textContent = "📂 Reveal in Finder";
  rev.disabled = !r.exists;
  rev.addEventListener("click", async () => {
    try {
      await api("/api/reveal", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ path: r.path }),
      });
      rev.textContent = "📂 Revealed — drag it in";
      setTimeout(() => { rev.textContent = "📂 Reveal in Finder"; }, 1800);
    } catch (e) {
      rev.textContent = "reveal failed";
    }
  });
  fig.appendChild(img);
  fig.appendChild(cap);
  fig.appendChild(rev);
  return fig;
}

// lazy-load on first open of the Scene Runner tab + wire the picker/build button
(function initScenes() {
  const tab = document.querySelector('.view-tab[data-view="scenes"]');
  let loaded = false;
  if (tab) {
    tab.addEventListener("click", () => {
      if (!loaded) { loaded = true; loadSceneProjects(); }
    });
  }
  const sel = $("#scene-project");
  if (sel) sel.addEventListener("change", () => loadScenes(sel.value));
  const build = $("#scene-build");
  if (build) {
    build.addEventListener("click", async () => {
      if (!_sceneProject) return;
      build.disabled = true;
      build.textContent = "Building…";
      try {
        const r = await api("/api/scenes/build", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ dir: _sceneProject }),
        });
        $("#scene-status").textContent = `Built ${r.built} scene folders → ${r.base}`;
      } catch (e) {
        $("#scene-status").textContent = "Build failed: " + e.message;
      }
      build.disabled = false;
      build.textContent = "📁 Build scene folders";
    });
  }
})();
