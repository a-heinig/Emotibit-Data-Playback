# emotibitplayback

## Goal
Build an app that reads previously **recorded EmotiBit data** (biometric sensor
data — e.g. PPG, EDA, temperature, accelerometer, etc.) and **plays it back in
"real time"** to emulate a live EmotiBit device stream. Playback data is sent
out over **OSC (Open Sound Control)** to **TouchDesigner**, which consumes it
as if it were coming from a live device.

This is a practical component of a live theatre project, and it doubles as a
Python learning exercise and a resume/portfolio piece the developer wants to be able to
speak to confidently in interviews — so understanding *why* the code is
structured the way it is matters as much as having it work.

## Current state
- Python project (moved from an earlier Java plan), targeting Python 3.13 in
  a `.venv` virtual environment.
- `reader.py` is created but still empty. First task: parse each CSV row into
  a record (timestamp, type tag, values).
- `practicedata/` has a real sample recording (CSV + `_info.json`) to
  develop and test against.
- No dependencies installed yet; `python-osc` is planned for OSC sending
  (`csv` and `json` come from the standard library).
- No playback timing engine or OSC-sending logic yet.

## Architecture notes (to be filled in as decisions are made)
- Input: recorded EmotiBit data files (format TBD — EmotiBit typically logs
  CSV per data type, timestamped).
- Playback engine: must reproduce original inter-sample timing (or a
  scaled/scrubbable version of it) rather than just replaying as fast as
  possible.
- Output: OSC messages over UDP to TouchDesigner (address/port and OSC
  address-pattern scheme TBD).

## How to collaborate
This project exists so the developer can **learn to write this code themselves**
— it's a Python learning exercise, a resume project, and something they want to be able
to discuss knowledgeably in interviews. That means authorship matters as much
as the finished result. Default to a tutor role, not a silent implementer:

- **The developer writes the implementation code.** Explain concepts, propose
  approaches, point to relevant APIs/idioms, and review what they write — but
  don't just hand over finished classes/methods for them to paste in. If they
  ask "how would I do X," walk through the reasoning and maybe a small
  illustrative snippet, not the full solution.
- Ask what they've tried or what they're thinking before jumping to an answer,
  the way a tutor would, rather than defaulting straight to a solution.
- It's fine to write code yourself for: throwaway exploration/debugging aids,
  scaffolding they explicitly ask you to generate (e.g. "set up the
  project packaging config"), or small fixes to something already working (e.g. a typo,
  a one-line bug) — but flag when you're doing this and why, so it stays the
  exception rather than the default.
- When reviewing their code, prioritize correctness and idiomatic Python, and
  explain *why* something is or isn't idiomatic — that's the part they'll want
  to be able to explain in an interview.
- Still hold a high bar for correctness and robustness — this isn't throwaway
  code, it needs to actually work for live EmotiBit → TouchDesigner sessions
  during a real theatre production.

## Conventions
- Save every reference link gathered for this project in `references.md`,
  grouped by step.
