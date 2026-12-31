# Roblox cinematic skills

Agent skills for making Roblox cutscenes, rare-roll reveals and big auras that look filmed instead of generated, plus a small tool that lets an AI agent work in a shared Studio place **without overwriting your teammates**.

They come out of building a Roblox RNG game with Claude Code: seven custom openings and auras, many of them rejected and rebuilt. The rules that survived are written down here with the numbers that worked and the mistakes that cost a round.

## What is inside

| Skill | Use it for |
|---|---|
| [`roblox-cinematic-craft`](skills/roblox-cinematic-craft/SKILL.md) | Planning, building and checking a cutscene or worn aura: story, camera, colour, water, glass, skies, bodies with weight, sound sync, engine traps. With a contact-sheet script and a sound-peak finder |
| [`rng-reveal-vfx`](skills/rng-reveal-vfx/SKILL.md) | How a rare roll is staged so the odds are felt before the number is read, and the anatomy of a rare aura |
| [`rng-reveal-sfx`](skills/rng-reveal-sfx/SKILL.md) | Measured loudness and frequency targets for the bed, climb, break, silence, boom and tail |
| [`studio-team-sync`](skills/studio-team-sync/SKILL.md) | Look, take, sync: scripts between disk and Studio, where a collaborator's edits are reported and never written over |

## Install

As a Claude Code plugin:

```
/plugin marketplace add cibildak25/roblox-cinematic-skills
/plugin install roblox-cinematic-skills@roblox-cinematic-skills
```

Or copy any folder from `skills/` into `.claude/skills/` of your project. The skills are plain Markdown, so other agents that read `SKILL.md` files can use them too.

Then just ask: *"make an opening for my rarest aura"*, *"why does my cutscene look cheap?"*, *"what did my friend change in Studio?"*

## Needs

- The three craft skills: nothing. Only the contact-sheet script ([`sheet.py`](skills/roblox-cinematic-craft/scripts/sheet.py)) wants Python 3 with `opencv-python` and `numpy`.
- `studio-team-sync`: Windows, Python 3 (no packages) and Roblox Studio with its built-in MCP server switched on.

## State of things

- The craft rules are experience from one game, not laws. Numbers are starting points.
- Engine notes are from December 2026. Roblox changes quickly.
- `studio-team-sync` is a general version of the tool used on that game. Its merge rules have tests (`python tests/test_studio_sync.py`), run against a simulated Studio. This general version is new: try it on a copy of your place first.
- No game code, art, sound or level content is included.

## Contributing

Issues and pull requests are welcome, above all:
- an engine trap that is out of date, or a new one, with how you saw it
- a rule that failed for you, and what worked instead
- `studio-team-sync` on macOS

Keep rules short, say what went wrong without them, and give the number if there is one. Run the tests before a pull request.

## Credits

- Fraktality's [`spr`](https://github.com/Fraktality/spr) (MIT) for the idea of solving springs exactly. No code from it is included.
- The pacing and sound study uses a public compilation video of Sol's RNG. This project is not affiliated with that game or with Roblox.
- Written together with Claude Code.

## License

[MIT](LICENSE)
