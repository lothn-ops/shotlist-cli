# ShotList CLI

A tiny open-source tool that turns a plain-text shot list into a formatted
production sheet - built for AI short-film shoots, where a plan scribbled as
one line per shot needs to become a sheet the whole "crew" (you + your AI
tools) can follow.

## Why

Planning a 30-second AI film means juggling shots, durations and moods.
ShotList keeps the plan in the simplest format possible - a text file -
and renders the tidy table only when you need to review or share it.

## Usage

Write your shots, one per line, fields separated by `|`:

```text
S01 | 5s | Wide | Girl waits at the bus stop in the rain | lonely
S02 | 5s | Close-up | Her hand grips the umbrella handle | tense
```

Fields: `ID | Duration | Shot size | Description | Mood (optional)`

Then:

```bash
python shotlist.py example_shots.txt            # Markdown production sheet
python shotlist.py example_shots.txt --csv      # CSV for spreadsheets
python shotlist.py example_shots.txt -o sheet.md
```

## Example output

| Shot | Duration | Size | Description | Mood |
|---|---|---|---|---|
| S01 | 5s | Wide | Night street, heavy rain, a bus pulls away from the stop | lonely |
| S02 | 5s | Medium | The girl sees the bus leaving and starts to run | panic |

**6 shots - total runtime 30s** (for the full bundled example)

## Tech

- Python 3, standard library only - no dependencies, runs anywhere.

## License

MIT
