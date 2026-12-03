# vidgen-stack

Claude Code skills that take a video from idea to finished file: script, story
bible, sets, sound, storyboard, prompt, checks, and the final edit.

The skills plan, write and review. They never spend a generation credit on
their own: you approve the locked prompts, then generate.

An optional local dashboard (`studio/`) builds the same prompts by clicking.
The skills do not need it.

## Install

```bash
git clone https://github.com/staybased/vidgen-stack && cd vidgen-stack
./install-skills.sh            # copies skills/ into ~/.claude/skills
```

Then say "vidgen" or "make a video" in Claude Code. The `vidgen` skill runs the
chain in order and stops for your approval after each step.

`post-production` needs FFmpeg. Nothing else needs installing.

## The skills

| Step | Skill | Output |
|---|---|---|
| Route | `vidgen` | picks the chain for a series, an ad, or a one-off |
| Arc | `narrative-structure` | the story shape |
| Ad shape | `ad-formats` | beat tables for nine commercial formats |
| Script | `screenwriting` | `script-<slug>.md` |
| World | `story-bible`, `casting-director` | `BIBLE.md`, seed portrait |
| Sets | `production-design`, `spatial-architect`, `spatial-engineer` | set plan, 3D greybox, a control frame per shot |
| Sound | `spatial-audio` | sound bible |
| Shots | `storyboard` | `storyboard-<slug>.md`, with ready-made beat banks |
| Prompt | `video-prompting`, `seedance-director` | the final prompt per shot |
| Check | `prompt-doctor` | pre-flight checklist, filter wording, symptom-to-fix table |
| Reference clip | `reverse-prompt` | a shot list and prompt from a video you want to match |
| Finish | `post-production` | joined, leveled, captioned, reframed file (`finish.py`) |
| Reference | `cinematography` | 12 modules on cameras, lenses, light, stock and grade |

The sets and sound steps are for multi-shot pieces. Single shots and most ads
skip them.

What the prompt skills carry:

- **36 look packs**: photoreal, material (clay, brick, paper), animation,
  director signatures, and commercial (product, food, logo).
- **A phrase book** of 24 groups: shot sizes, 26 camera moves, lenses, film
  stocks, light, grades, effects, score.
- **Realism by subject**: skin detail for people, fur for animals, materials
  for products.
- **Model notes** through late 2026: Seedance 2.5, Kling 4.0, Veo 3.1, Wan.

## The dashboard (optional)

![vidgen-studio](docs/studio.jpeg)

```bash
cd studio && ./run.sh          # → http://127.0.0.1:8765
```

The first run builds a `.venv` and installs FastAPI. Needs Python 3.10+ and
macOS or Linux. "Reveal in Finder" is macOS only.

| View | What it does |
|---|---|
| **Studio** | Fill in Story fields, pick a look, and watch the prompt build live. Copy it, or export `.txt` / `.json`. |
| **Scene Runner** | Open a project folder and get one card per shot: the prompt, its reference images, a free preview still, and a timer that chimes when a generation should be done. |
| **Library** | Every saved run as a card. Click one to load it back and fork it. |
| **Director** | A chat drawer where Claude rewrites the prompt and sets the controls for you. |

What the prompt builder knows:

- **36 look packs** in five groups: photoreal, material (clay, brick, paper),
  animation, director signatures, and commercial (product, food, logo).
- **24 chip groups**: shot size, camera move, lens, film stock, lighting,
  weather, color grade, finish, score and more.
- **Subject-aware realism**: skin detail for people, fur for animals, materials
  for products. It detects the subject type or you set it.
- **Multi-shot montage**: build a shot list by hand, load a story structure, or
  import a storyboard `.md` from the `storyboard` skill.
- **Chinese output** for Kling, Seedance and Wan, which follow Chinese prompts
  more closely and fit more into their word limit.
- **Word limits per model**: the meter turns red when a prompt is too long, and
  Kling and Hailuo prompts are trimmed automatically.

### Optional tools

The prompt builder works with none of these. Each one switches on a feature.
`/api/health` shows which ones the app found.

| Tool | Switches on | Setting |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) CLI | Director chat, prompt rewrite, Chinese translation | `VIDGEN_CLAUDE_CLI` |
| grok CLI | Free preview stills in Scene Runner | `VIDGEN_GROK_CLI` |
| Ollama (`qwen2.5-coder:14b`) | Offline fallback for translation | — |
| Higgsfield CLI | Generating from the app instead of by hand | — |

Other settings: `VIDGEN_PORT` (default `8765`), `VIDGEN_PROJECTS_ROOT` (where
Scene Runner looks for projects, default `~/vidgen-projects`),
`VIDGEN_LOG_LEVEL`.

### A Scene Runner project

```
~/vidgen-projects/my-short/
  BIBLE.md              character and look anchors
  prompts-my-short.md   one "## Shot N — title" section per shot
  refs/                 reference images named in each shot's seed line
```

### Tests

```bash
cd studio
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest        # 129 tests, under a second
```

## Layout

```
skills/            the Claude Code skills
install-skills.sh
studio/            the optional dashboard (FastAPI + SQLite + plain JS, no build step)
  pipeline/        its prompt engine: packs, chips, story structures, Higgsfield wrapper
  static/          the UI
  tests/
```

## More

[RESOURCES.md](RESOURCES.md) lists open-source prompt libraries, skills and
post-production tools that pair with this stack.

## License

[MIT](LICENSE)
