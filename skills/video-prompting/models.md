# Model cheat-sheet (mid-2026)

Pick by job, not habit. The craft layer (SKILL.md) is the same for all;
this file is the per-model quirks. **Keep current as models ship.**

## Video models

| Model | Origin / lang | Best at | Native audio | Notes |
|---|---|---|---|---|
| **Veo 3.1** | Google · EN | top quality, true 4K/60fps | ✅ dialogue+SFX+ambient, one pass | quality leader; pricier (~$0.15/s fast) |
| **Kling 3.0** | Kuaishou (CN) · CN/EN | **multi-shot storyboard**, human performance, high prompt adherence | ✅ EN+CN | best value (~$0.10/s); released Feb 2026 |
| **Seedance 2.0** | ByteDance (CN) · CN/EN/JP/KR | **narrative multi-shot + synced audio from one prompt**, cheap | ✅ | cheapest (~$0.022/s fast); queue JAMS on Higgsfield → poll, don't `--wait` |
| **Sora 2** | OpenAI · EN | physics, consistency, distinctive cinematic style | ✅ | web app shut Apr 2026; **API only, until ~Sep 2026** |
| **Runway Gen-4.5** | US · EN | pro editing tooling, control | partial | strong for controlled production |
| **Wan 2.6** | Alibaba (CN) · CN/EN | open-source / self-host | varies | the local/free option |

### Prompt-style notes
- **Seedance 2.0:** `Subject + Action(one present-tense verb) + Camera(size+move+angle+lens) + Style(anchor+lighting+color)`. Likes "single continuous shot"; put a spoken line in the prompt for dialogue. Genres: auto/action/horror/comedy/noir/drama/epic.
- **Kling 3.0:** excels when you define a *shot sequence* (storyboard) — give each shot its own line with camera + transition. Disciplined about following exactly what you wrote; reward specificity.
- **Veo 3.1:** verbose, descriptive prose works; trust it with audio direction (name the SFX/ambient/dialogue explicitly).
- **Sora 2:** strong on implied physics — describe the *physical event*; it fills cause/effect.
- **Chinese-origin (Kling/Seedance/Wan):** a Chinese translation of the prompt can lift adherence on a stubborn shot (see SKILL.md language note).

## Image models (for stills / i2v seeds / thumbnails)

| Model | Origin | Best at |
|---|---|---|
| **Nano Banana (2)** | Google | fast, cheap, strong text-prompt adherence, edits |
| **Flux** | Black Forest Labs | photoreal, detail, control |
| **GPT Image 2** | OpenAI | instruction-following, composition, in-image text |

Use a still model to make a clean **reference portrait**, then feed it as the
i2v seed to the video model — this is the identity-lock backbone.

## Higgsfield CLI model names (positional arg, not `--model`)

Proven on this box: `seedance_2_0`, `kling3_0_turbo` (priority queue — Seedance
jam fallback), `veo3_1_lite`, `minimax_hailuo`, `nano_banana_2`.
List params: `higgsfield model get <name> --json | jq '.params'`.
List/explore: `higgsfield model list`.

Common video params (Seedance/Kling): `aspect_ratio` (16:9/9:16/1:1/21:9/auto),
`duration` (int, def 5), `resolution` (480p/720p/1080p), `mode` (std/fast),
`genre`, `bitrate_mode` (standard/high), media via `--image / --start-image /
--end-image / --video / --audio`.

## Consistency features by tool
- **Higgsfield Popcorn** — multi-frame awareness; tracks one character across
  shots/locations/time.
- **Kling / Seedance multi-shot** — cross-shot coherence within one batch.
- **Universal fallback** — i2v seed + frame-chaining works on every model.

## Decision shortcuts
- Talking-head / confessional with spoken lines → **Seedance 2.0** (or Veo for premium).
- A coherent multi-shot sequence / mini-scene → **Kling 3.0 storyboard**.
- Absolute top quality + native audio, budget OK → **Veo 3.1**.
- Physics-driven action or a signature cinematic look → **Sora 2**.
- Free / local / no-API → **Wan 2.6** (or local `faceless-shorts` for stock-footage shorts).
