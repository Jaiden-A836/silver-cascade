# Silver Cascade

Silver Cascade is a arcade game with Grid Stepper movement, Falling Debris as hazards and Wave Clear rules. It gets harder as you play, keeps your best score and has sound synthesized in code. Python, native desktop window (tkinter); covered by tests, no extra dependencies.

**Works on:** Windows only. **Edition:** Python, native desktop window (tkinter).

## How it plays

| Part | Choice | What it does |
| --- | --- | --- |
| Movement | Grid Stepper | Discrete 4-way tile movement |
| Rules | Wave Clear | Eliminate all targets in every wave |
| Hazards | Falling Debris | Top-down vertical rain of hazards |
| Look | Neon Glow | Glowing vector shapes on a dark board |
| Theme | Ocean Pulse | Accent colour #3397F8 |

Clear every diamond in each wave. The field is 15 by 11 cells. The game gets faster with every
level, your best score is saved, and a game ends when you lose or after at most 84 ticks.
Games are deterministic: the same `--seed` always plays out the same way.
All sounds and the music are synthesized by the program; no audio files are shipped.

## Play

You need [Python](https://www.python.org/downloads/) 3.9 or newer with tkinter, which is included in the
standard installers for Windows and macOS. On Linux install it with `sudo apt install python3-tk`.
Nothing else is needed. In this folder:

```bash
python3 main.py
```

A window opens. Arrow keys or W A S D to move. The game moves when you do, and also ticks on its own. Press `Space` to pause and `M` to mute.
Options: `--seed N` replays a game, `--no-sound` plays silently, `--smoke` runs a quick self check.

## Development

```bash
python3 -m unittest discover -s tests
python3 main.py --smoke
```

## License

MIT, see [LICENSE](LICENSE).
