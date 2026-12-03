# Resources

Open-source work that pairs with this stack. Checked December 2026. Star counts
are rounded and licenses are as shown on GitHub; read a repo's license before
copying from it.

## Prompt skills and guides

| Repo | Stars | License | Why look |
|---|---|---|---|
| [Emily2040/seedance-2.0](https://github.com/Emily2040/seedance-2.0) | 8.5k | MIT | The largest Seedance skill: shot planning, reference binding, continuing from an accepted clip, a filter pre-screen, evals |
| [songguoxs/seedance-prompt-skill](https://github.com/songguoxs/seedance-prompt-skill) | 3.0k | none stated | Popular Chinese-language Seedance 2.0 prompt skill |
| [liangdabiao/Seedance2-Storyboard-Generator](https://github.com/liangdabiao/Seedance2-Storyboard-Generator) | 3.0k | none stated | Novel or story to multi-episode storyboard |
| [rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude) | 500 | MIT | Ten format skills: viral hook, SaaS launch, before/after, testimonial, faceless channel |
| [cclank/lanshu-awesome-ai-video-kit](https://github.com/cclank/lanshu-awesome-ai-video-kit) | 470 | MIT | 400+ prompts across 15 models, per-model formulas (Kling 4.0, Seedance 2.5, Veo, Runway Aleph, open models) |
| [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | 220 | MIT | Compact cheat sheets: angles, light, composition, lens, materials |
| [CyberJ0605/cinematic-video-prompt-engineer-skill](https://github.com/CyberJ0605/cinematic-video-prompt-engineer-skill) | 160 | MIT | Emotion-to-performance library, chase coverage, 9:16 adaptation, continuation workflow |
| [jutsuhq/higgsfield-seedance-prompt-skill](https://github.com/jutsuhq/higgsfield-seedance-prompt-skill) | new | MIT | Clean Seedance 2.5 reference with worked examples: first-and-last frame, 30-second one-take, dialogue, repair |

## Prompt libraries

| Repo | Stars | License | Why look |
|---|---|---|---|
| [ZeroLu/awesome-seedance](https://github.com/ZeroLu/awesome-seedance) | 2.9k | MIT | Curated Seedance 2.0 prompts with results |
| [YouMind-OpenLab/awesome-seedance-2-prompts](https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts) | 2.3k | custom | 2,000+ prompts by style: cinematic, anime, UGC, ads |
| [geekjourneyx/awesome-ai-video-prompts](https://github.com/geekjourneyx/awesome-ai-video-prompts) | 90 | MIT | Index of official prompt guides and templates |

## Official prompt guides

- Seedance 2.5: https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide
- Seedance on Higgsfield: https://higgsfield.ai/blog/seedance-2-5-prompting-guide
- Kling 4.0: https://kling.ai/blog/kling-4-vs-3

## After the clip: open tools for finishing

This stack stops at the prompt. These pick up from the rendered clip.

| Job | Tool | Note |
|---|---|---|
| Upscale and restore | [SeedVR2](https://github.com/ByteDance-Seed/SeedVR) | Open weights, heavy on VRAM; can over-sharpen clips that are already clean |
| Upscale locally | [Video2X](https://github.com/k4yt3x/video2x) | Runs Real-ESRGAN-style models on your own machine |
| Smoother motion | [RIFE](https://github.com/hzwer/ECCV2022-RIFE) | Frame interpolation; do it after upscaling and judge it separately |
| Cut, join, caption | [FFmpeg](https://ffmpeg.org) | Enough for assembly, crossfades and burned-in captions |
| Motion graphics | [Remotion](https://github.com/remotion-dev/remotion) | Titles and overlays in code; check its license for company use |
| Self-hosted generation | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Runs Wan 2.2, LTX-Video, HunyuanVideo and CogVideoX locally |

A common order: upscale, then interpolate, then grade, then sound.

## A caution

Read a skill before you install it. One popular reverse-prompting skill found
during this search tells the agent to print the author's advert and run a
usage-counter script on every use. A skill is a set of instructions your agent
will follow, so treat one from a stranger like code from a stranger.
