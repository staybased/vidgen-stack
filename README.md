# vidgen-stack

Claude Code skills that take a video from idea to finished file: script, story
bible, sets, sound, storyboard, prompt, checks, and the final edit.

The skills plan, write and review. They never spend a generation credit on
their own: you approve the locked prompts, then generate.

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

## More

[RESOURCES.md](RESOURCES.md) lists open-source prompt libraries, skills and
post-production tools that pair with this stack.

## License

[MIT](LICENSE)
