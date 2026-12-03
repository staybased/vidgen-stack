# vidgen-studio — QA findings

## ✅ TEST SUITE SHIPPED (2026-06-21) — audit gap #1 (CRITICAL) closed
**92 pytest tests, ~0.13s, all green** (`tests/`, run `.venv/bin/python -m pytest`).
Covers: pure helpers (`_norm_duration` snap, `_dedupe`, `_strip_anatomy/slop`, `_clean_beat`,
`_move_phrase`); `assemble()` invariants (empty-in/out, subject-aware spine, montage
shot-count==rendered, Kling truncate, single-shot footer, dialogue gating, ignored[]);
packs (`_dedupe_negatives` prefix-words, `resolve` aliases, `detect_subject_class`, realism
spine/negatives); chips (group-aware aliases, `unresolved`, no-alias-collision meta-test);
db (chat CRUD + **24-thread concurrent `append_turns` no-lost-update**). 10 are
`@pytest.mark.regression` — every QA-FINDINGS regression is now permanently guarded. Replaces
the expensive 100-persona human QA loop for the fragile assembly surface.


## ROUND 2 (2026-06-21, `wjutit3nn`, 100/100) — verdict: "~70% to trustworthy"
Batch 1–3 **landed and were praised** (subject-aware realism = top delight repeatedly:
human→skin, wolf→fur, product→material+"no human skin texture", landscape→architecture
negatives; Cmd+Enter credit-safe guard; single-shot Total footer). But it exposed that
fixes hit the prompt BODY + UI-dropdown path, not the negatives string / raw-id surfaces,
AND that Batch 2 introduced 3 regressions.

### Regressions from my Batch 2 (fix first):
- **R1 [HIGH/12]** product/commercial pack NOT gated on subject_class → a puppy+product_hero
  yields "Clean studio product commercial" + "Detailed fur and feather" + "no human skin
  texture" (self-contradiction). Fix: when a commercial pack is chosen, force cls=product
  (or suppress packshot scaffolding for non-product cls).
- **R2 [HIGH/6]** film_stock chips still hardcode "skin" (portra400/v3_250d/eterna) → fires
  on product/landscape while negatives say "no human skin texture". Fix: strip/gate "skin"
  in film_stock tokens for non-human cls.
- **R3** graphic class half-shipped: REALISM_DETAIL['graphic']='' falls through to REALISM_BASE
  (parallax/halation) + 35mm opener — body fights the "no warped text" negatives. Fix: graphic
  → no realism base + no 35mm opener.

### ✅ BATCH 4 SHIPPED (2026-06-21) — honesty/correctness (15/15 verified; review `wiwo57413`)
R1 commercial pack now gates cls→product (puppy+product_hero no longer contradicts);
R2 film_stock "skin" stripped for non-human (`_strip_anatomy` + "skin"); R3 graphic →
no 35mm + no realism base (`realism_spine` returns ''). #1 NEGATIVES dedupe
(`packs._dedupe_negatives`, exact + subset). CHIP alias map (`chips.CHIP_ALIASES`,
group-aware `_norm`: 85mm→tele85, slow-push-in→push_in, close-up→cu, +energy/motion);
`chips.unresolved()` → `assemble` returns `ignored[]` → UI `#ignored-hint`. pack
`resolve()` separator-insensitive + sakuga/neon_noir aliases. seedance_genre fallback
from subject (animal→nature, landscape→scenic…). single-shot body carries `Format:
9:16, 15s`. dialogue gated (product/graphic→On-screen text, landscape→Voiceover).
duration snap to {5,8,10,15,20,30}. dropped bogus 'freaytag'. animal "feather"→"coat".
Asset bumps app.js/styles v=13. DEFER: documentary→wildlife rename + verite human-doc pack.
Review `wiwo57413` → 9 confirmed (mostly verified-safe/cosmetic); **4 fixed**: (HIGH)
commercial gate now respects an EXPLICIT subject_type + surfaces `pack-subject-conflict`
in ignored[] instead of silently overriding (AUTO still gates→product); `_dedupe_negatives`
switched to prefix-of-WORDS subset (so "no clutter" vs "no cluttered background" both
survive) + in-place replace (stable order); `ignored[]` deduped; refreshPreview clears the
ignored hint on a failed assemble. ACCEPTED-LOW (skipped): ZH mixed-comma cosmetic
(pre-existing, ZH negs are fully Chinese); edited-prompt footer staleness if aspect changes
post-edit (descriptive-only, params drive output).

### BATCH 4 — honesty/correctness (quick wins, mostly S):  [original notes]
- **[HIGH/38, #1 cluster] dedupe the NEGATIVES string** — apply the shared clause-dedupe in
  packs.pack_negatives (body is deduped, negatives aren't → doubled clauses on every pack+realism).
- **[CRITICAL] lens/film-stock alias map** — '85mm'/'35mm'/'wide-angle' don't resolve (ids are
  tele85/normal35/wide24) → 35mm forced. Add aliases; a resolved lens REPLACES the 35mm default.
- **[HIGH/29] chip-id alias map + warnings[]** — slow-push-in/dolly-in/tracking-shot/low-angle/
  close_up/85mm silently → '' (hyphen-norm shipped without aliases). Add alias map in chips._norm;
  assemble returns ignored[] for surfacing.
- **[HIGH/12] pack-id aliases + validation** — neon_noir→neonnoir (genre '' today), sakuga→anime;
  warn on unknown pack id.
- **[HIGH/5] seedance_genre fallback** from subject_class when no pack (animal→nature, landscape→scenic).
- **[HIGH/6] single-shot aspect+duration in body** — append the Total/aspect clause to single-shot
  (9:16 vs 16:9 are byte-identical today; lost on copy-out).
- quick: animal "feather" default → fur; duration snap to {5,8,10,15,20,30}; drop the bogus
  'freaytag' framework id; documentary→wildlife rename + a verite human-doc pack.

### ✅ BATCH 5 SHIPPED (2026-06-21) — accessibility + responsive
CSS: global `:focus-visible` ring on all interactive controls (was form-fields only);
`@media` 768/480 breakpoints (stack `.row` + 5-col `.shot-row`, full-width drawer, topbar
wrap); `input/textarea/select` →16px on mobile (no iOS zoom); `prefers-reduced-motion`
guard; `.sr-status` live region. HTML/JS: `#a11y-status` aria-live=polite + `announce()`;
`#prompt-out` role=textbox+aria-label; chips role=group/aria-labelledby + `aria-pressed`
synced; `aria-pressed` on lang + aspect presets; `aria-current` on view tabs; Director
drawer role=complementary; copy + ignored announced to SR. Assets v=14. Verified served.

### ✅ OBSERVABILITY SHIPPED (2026-06-21) — final audit gap closed → ALL GAPS CLOSED
Central `vidgen.*` stderr logger (`config.get_logger`, `VIDGEN_LOG_LEVEL`); `log.*` in every
broad-except + subprocess `returncode!=0` (gen_runner job-fail w/ gen_id; translate
claude/ollama/grok backends; director chat+summarize; app bridge probe=debug, queue-unreachable=
warning w/ stderr). **`/api/health`** reports bridge/claude_cli/grok_cli/ollama/pipeline_dir/
models. **Externalized config** (env): `VIDGEN_BRIDGE_URL`, `VIDGEN_CLAUDE_CLI`, `VIDGEN_GROK_CLI`
(+ existing OLLAMA/PIPELINE_DIR/PORT/LOG_LEVEL) — no more hardcoded localhost/CLI paths. config
**fail-fast** RuntimeError if the pipeline (packs/chips/structure) is missing. +3 tests → **112
green**. Live /api/health verified all deps present. **AUDIT COMPLETE: ✅#1 tests ✅#2 upload
✅#3 decompose ✅#4 a11y ✅obs. B+ → A-/A.**

### ✅ UPLOAD HARDENED (2026-06-21) — audit gap #2 (HIGH) closed
`/api/upload` no longer reads the whole file into memory or trusts the content-type:
streams to disk in 1 MB chunks under a hard `MAX_UPLOAD_BYTES` (12 MB) cap → **413** when
exceeded; magic-byte validates JPEG/PNG/GIF/WebP/BMP/AVIF/HEIC (pure `_is_allowed_image()`)
→ **415** on a spoofed/wrong type; empty → **400**; partial/rejected writes are unlinked.
+17 tests (`tests/test_upload.py`, TestClient + magic-byte unit cases; httpx in
requirements-dev.txt). Suite now **109 green**. Live: png 200 / fake-png 415 / pdf 415.

### ✅ DECOMPOSITION SHIPPED (2026-06-21) — audit gap #3 (HIGH) closed
**assemble() 214→35-line dispatcher:** extracted `_Ctx` (frozen dataclass) +
`_resolve_context()` + `_render_montage()` + `_render_single()` + ONE shared
`_maybe_truncate()` (the Kling/Hailuo recurse was duplicated). Proven safe: **byte-identical
output across 21 golden cases + 92 pytest green + live API healthy.** **app.js 981→5 files**
(core/composer/preview/director/boot, each <300, all under the 800 cap) as ordered plain
scripts (shared scope, same exec order) — **concat is byte-identical to the original**, all
serve 200, node load-smoke clean (no SyntaxError/TDZ/dup-decl). NOTE: app.js split kept
file-scope globals (a pure byte-slice = zero-risk without a JS test net); true ES-modules +
shared-state module is a follow-up that wants a JS test harness first.

### BUILD AUDIT (2026-06-21, `wbwrpou3y`) — verdict: NOT bloated, B+, 68% AAA
~2,734 LOC project-owned, 3 deps, single-source pipeline reuse. Bloat 6-7/10 (lean);
only ~55-60 dead lines. Gap to AAA = missing RIGOR not bloat: (CRITICAL) zero tests on the
pure assembly fns that keep regressing → pytest the QA-FINDINGS regressions as golden cases;
(HIGH) unbounded/unvalidated upload; (HIGH) assemble()=214-line god-fn + app.js 963>800 →
decompose AGAINST the new tests; a11y/responsive (✅ now done Batch 5); (MED) logging +
/api/health; externalize bridge/CLI config (won't run on a fresh machine today). Do tests→
upload→decompose and it's A-/lean-8.

### BATCH 5 — accessibility + responsive (HIGH, M; the project's own web rules):  [original notes]
- zero @media (desktop-only; sub-16px inputs → iOS zoom); :focus only on form fields (no ring on
  chips/buttons/presets/toggles). Add @media 320/375/768/1024/1440, :focus-visible global ring, ≥16px.
- zero aria: add aria-live on #prompt-out, aria-pressed on chips/toggles, role=group on chip groups,
  aria-current on tabs, announce copy success.

---

# vidgen-studio — 100-user QA findings (2026-06-20)  [ROUND 1]

## ✅ BATCH 1 SHIPPED + HARDENED (2026-06-21) — honesty + montage parity
Done + verified: #2 action-in-montage, #3 structural chips (shot_size/motion_look) in
montage, #5 hyphen id-normalize (`chips._norm`), #6 duration coerce (`_norm_duration`,
AssembleReq.duration `str|int`), #10 camera dedupe (override wins), #16 truly-empty→
empty (pack/chip-only still renders), #18/#19 verbatim-clause dedupe (`_dedupe`,
**shot-aware**). Then adversarial review `woqmxpfut` → **6 confirmed follow-ups, all
fixed + re-verified**: (a) `_dedupe` dangling-delimiter `. .` tail on a terminal-dup
→ trailing-delim pop; (b) camera-dedupe `orbit` false-positive (short noun in prose
dropped the move) → require ≥8-char word-boundary match; (c) `_norm_duration` stripped
any trailing 's' (`5fps`→`5fp`) → numeric-match regex (junk→''); (d) montage duplicated
`action` when a beat restated it → skip if already in a rendered beat; (e) empty-guard
bypassed by an all-empty-valued chips dict → test for a real selection; (f) dup chip id
→ `chip_tokens` now dedupes ids at source. Remaining → Batch 2 (subject-aware) + Batch
3 (onboarding). #20 (push_in-speed-vs-energy) deferred — needs token redesign.

---


Source: `vidgen-100-user-qa` workflow (`w71l24vg9`) — 100 persona testers + synthesis.
Caveat: 4/5 cluster-synth agents were rate-limited, so `total_count` frequencies
under-represent; treat counts as a floor, not a census. Issues are code-grounded.

## Verdict
Bones are good (single-source pipeline, slop-strip, beat-forgery guards, Kling budget
fallback). Two systemic gaps: (1) **be honest** — validate/warn instead of silently
swallowing input; (2) **be subject-aware** — stop assuming every subject is a human face.

## Delights (real strengths to preserve)
Film-literate chips (anamorphic→"oval bokeh, horizontal blue flares"); clean
film-language opener auto-assembly; cutscene-ready montage with accurate `Total:`
footer + empty-row dropping; director-grade pack output (neon-noir); face-protecting
auto-negatives; 9:16 genuine default; instant free unlimited tier.

## Triage legend
[REAL] = reproducible defect in our code · [HARDEN] = robustness gap surfaced by QA
agents curling the API with guessed ids (UI itself sends valid values) · [DESIGN] =
product/onboarding gap · [FALSE] = downgraded on verify.

## Prioritized

### HIGH
1. [DESIGN] **Realism spine is human-anatomy, applied to all subjects.** skin pores/
   peach-fuzz/sweat + "no warped hands/waxy skin" injected onto dogs, products,
   interiors; negatives fight chrome/glossy/architecture. Fix: subject-aware spine
   (human/animal/product/landscape/graphic) + rename "Photoreal detail" →
   "Human skin realism". `packs.REALISM_SPINE/NEGATIVES`, `prompt_build.assemble`. (L)
2. [REAL] **Story `action` dropped in montage mode.** montage branch builds from
   subject/setting + per-shot beats, never appends `fields.action` (single-shot does).
   Fix: emit action as a scene line before the shot list, or grey the field when shots
   exist. `prompt_build.assemble` montage branch. (S)
3. [REAL] **Global structural Capture/Look chips dropped in montage.** shot_size,
   global movement_energy, motion_look ignored by the montage opener (only stock+lens
   + per-shot move/energy used). Fix: emit a sequence-wide capture preamble + a
   regression test that every chip surfaces in both paths. (M)
4. [REAL] **Pack look silently contradicts user lighting/grade/lens.** no conflict/
   dedupe pass; noir B&W + a color grade chip coexist; pack negatives fight a
   golden-hour brief. Fix: coherence pass — user override wins or inline warning. (M)
5. [HARDEN] **Hyphen camera-move ids resolve to '' silently.** chip ids are
   `push_in`/`whip_pan`; an id like `push-in` → "". (UI sends underscores, so this hit
   QA agents guessing ids — but the API should normalize `-`→`_` and 4xx/warn on
   unknown ids.) `chips.token`. (S)

### MEDIUM
6. [HARDEN] **Duration brittle:** single-shot emits no duration; `AssembleReq.duration:str`
   422s on int; `'5s'` → `Total: 5ss`. Fix: coerce to seconds (int/'5'/'5s'), strip
   trailing 's', emit in single-shot too. (S)
7. [DESIGN] **Film-jargon UI + human-only examples** signal non-film/non-human users
   they're in the wrong tool. Add plain-language helpers + neutral non-human examples. (M)
8. [DESIGN] **"Queue to Prompt Runner" CTA hides a bridge/extension dependency**;
   nothing plays in-app; noise for copy-out users. Clarify up front; elevate copy/export
   for copy-out users; clear "bridge off" state. (M)
9. [REAL] **Default shot-size opener fights chosen scale + anatomy framing** ("medium
   close-up, chest and head" on non-humans; selected shot_size sometimes ignored).
   Honor shot_size chip in opener; make tokens subject-aware. (M)
10. [REAL] **Camera intent duplicated:** camera_move chip phrase AND `Camera:` free-text
    override both render. Dedupe with a precedence rule. (S)
11. [DESIGN] **No product/commercial/food/tabletop/hype-reveal pack.** Add a
    "commercial/product" category (studio light, macro, no skin spine, material
    negatives). Pairs with #1. (L)
12. [HARDEN] **Invalid pack/chip id → default styling, HTTP 200, no signal.** Validate
    server-side; return 4xx or a `warnings` field; add `GET /api/packs` discovery. (M)
13. [DESIGN] **Duration UI caps at 10s; no per-shot duration** though backend accepts
    longer. Raise cap / free numeric + optional per-shot weighting. (M)
14. [DESIGN] **Two motion vocabularies** (global movement_energy vs PACING vs
    CAMERA_STABILITY; global vs per-shot energy) confuse + duplicate handheld phrasing.
    Unify the set; document what each governs; add slow/languid. (M)
15. [DESIGN] **35mm film baseline force-prepended, overrides lens chip.** Make opt-out;
    let an explicit lens chip win; offer a "clean/no film stock" baseline. (M)
16. [HARDEN] **/api/assemble returns a full prompt for empty input** (200 + realism
    boilerplate, no subject). Add server-side require-subject-or-action → 422. (S)
17. [DESIGN] **9:16 default buried in collapsed Output panel.** Surface aspect as a
    top-level preset row; echo aspect in single-shot prompt text too. (S)
18. [REAL] **Token redundancy** (grain ×3, halation ×2, "no music" ×3): no dedupe across
    pack + chips + realism + audio. Add a global token-dedupe pass. (M)
19. [REAL] **drone/fpv pack + fpv move = literally repeated phrasing** ("aggressive
    diving fly-through" ×2). Same dedupe pass. (S)
20. [REAL] **`push_in` token hardcoded slow** ("creeps gradually") contradicts urgent
    energy. Make move phrasing respond to energy, or suppress the speed adjective. (S)

### LOW
21. [FALSE→LOW] "Director-signature packs unreachable from category dropdown" — they ARE
    reachable via the dedicated Director-look selector (14 directors). Real gap is only a
    discoverability hint near the category dropdown. (S)
22. [DESIGN] First-load preview shows bare "—", reads as broken. Replace with a
    "Start typing…" cue + neutral example. (S)

## Recommended fix batches
- **Batch 1 — honesty + montage parity (mostly S/M, high value):** #2 action-in-montage,
  #3 structural-chips-in-montage, #5 move-id normalize+warn, #6 duration coerce, #16
  empty-input guard, #10 camera dedupe, #18/#19/#20 dedupe+energy. → makes the tool stop
  silently dropping/contradicting input.
- **Batch 2 — subject-aware (L):** #1 subject-aware realism spine + #9 shot-size tokens +
  #11 product pack + #15 baseline opt-out. → makes it work for non-human subjects.
- **Batch 3 — onboarding/UX (M):** #7 plain examples, #8 CTA clarity, #17 aspect presets,
  #13 duration cap, #22 empty-state, #21 director hint.
