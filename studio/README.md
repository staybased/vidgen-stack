# vidgen-studio

The dashboard half of [vidgen-stack](../README.md). Start it with `./run.sh`,
then open http://127.0.0.1:8765. Setup, features and settings are in the
top-level README.

| File | Role |
|---|---|
| `app.py` | FastAPI routes |
| `config.py` | paths, settings, model menu |
| `prompt_build.py` | turns fields + pack + chips + shots into a prompt |
| `pipeline/packs.py` | look packs and the realism layer |
| `pipeline/chips.py` | chip groups and their aliases |
| `pipeline/structure.py` | story structures as ready-made shot lists |
| `pipeline/higgsfield_gen.py` | Higgsfield CLI wrapper (create, poll, download) |
| `director.py` | the Director chat and prompt rewrite (Claude CLI) |
| `translate.py` | English to Chinese output |
| `scenes.py`, `previz.py` | Scene Runner projects and preview stills |
| `storyboard_import.py` | storyboard `.md` to shot list |
| `db.py` | SQLite store for runs and chats |
| `static/` | single-page UI |

`QA-FINDINGS.md` is the log of two 100-persona test rounds and what was fixed.
