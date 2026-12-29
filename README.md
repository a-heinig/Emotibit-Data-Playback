# EmotiBit Playback via OSC

Replays a previously recorded [EmotiBit](https://github.com/EmotiBit/EmotiBit_Docs) session as if the device were live. The recorded sensor data is read from a CSV file and sent over **OSC (Open Sound Control)** to a receiver such as **TouchDesigner**, using the original timing between samples.

It was built for a live theatre project, where it lets the rest of a show be developed and rehearsed without a performer wearing a sensor.

## Features

- Reads EmotiBit CSV recordings (PPG, EDA, temperature, accelerometer, gyroscope, magnetometer, heart rate and more).
- Plays packets back in timestamp order, waiting the same gaps as the original recording.
- Sends one OSC message per packet to `/<type tag>` (for example `/AX` or `/PI`), with the packet's samples as the arguments.
- Simple window to choose the file, set the destination IP and port, and start or stop playback.

## Requirements

- Python 3.10 or newer (developed on 3.13)
- Tkinter (included with most Python installs; see the note below)
- [`python-osc`](https://github.com/attwad/python-osc)

**macOS with Homebrew:** Tkinter is a separate package, so install it with `brew install python-tk@3.13` (matching your Python version).

## Setup
1. Download the ZIP from this gitrepositiory and unzip the folder --> Put the folder in a location other than downloads
2. Open your terminal or powershell
3. Open the file directory/folder by copying the folder path and doing the following:

**MacOS/Windows**
```bash
cd "pastePath/to/emotibit-data-playback"
```

4. Run the following commands dependent on your operating system

**MacOS**
```bash
python3 -m venv .venv
source .venv/bin/activate        
python -m pip install python-osc
```

**Windows**
```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install python-osc
```

5. To open and run the program run the following command

**MacOS**
```bash
python main.py
```

**Windows**
```bash
py main.py
```

## Usage

1. Press **Browse...** (or paste a path) to choose an EmotiBit `.csv` recording.
2. Set the **IP address** and **Port** of the OSC receiver. The defaults are `127.0.0.1` and `9000`, which send to the same computer.
3. Press **Play**. The status line shows loading, playing, and finished or stopped.
4. Press **Stop** at any time to end playback.

### Receiving in TouchDesigner

Add an **OSC In CHOP**, set its **Network Port** to the same port (default `9000`), and turn it on. Each type tag arrives as its own channel.

## How it works

| File | Role |
|---|---|
| `reader.py` | Parses the CSV into `Packet` records (timestamp, type tag, values) and skips non-sensor rows. |
| `player.py` | Sorts packets by timestamp, groups packets that share a timestamp, waits the original gap, then sends each packet over OSC. |
| `main.py` | The Tkinter window. Playback runs in a background thread so the window stays responsive. |
| `osctest.py` | Sends a single test message to check the connection. |

Each CSV row looks like this:

```
timestamp_ms, packet_number, sample_count, type_tag, protocol_version, reliability, value1, value2, ...
```

Rows whose type tag carries text (such as `EM`, `RB`, `TL`, `AK`, `RD`, `ED`, `UN`, `DC`) are skipped, because they are device messages rather than sensor data.

## Known limitations

- Timing is measured between consecutive packets, so small delays can add up over a long recording. Timing against a fixed start time would avoid this.
- Rows with an unexpected format are not yet skipped safely, so a malformed file can stop playback.
- Only the tags listed above are filtered out. An unknown text tag will cause an error.
- The OSC address scheme (`/<type tag>`) is a simple default and may need to change to match your receiver.
- No looping or speed control yet.

## Data and privacy

EmotiBit recordings are personal biometric data, and the metadata file contains device identifiers. The `practicedata/` folder is excluded from version control by `.gitignore`. Get permission before sharing anyone's recording.

## References

See [references.md](references.md) for the documentation used while building this project.

## AI Disclosure

This project was built as a learning exercise with help from Claude Code (Anthropic), used mainly as a tutor and reviewer.

- **User interface:** The Tkinter window in `main.py` was written by Claude Code. The change to `player.py` that accepts the IP, port and stop signal was written by Claude Code as part of the same work.
- **Core code:** The CSV parsing in `reader.py`, the `Packet` record, and the original sorting, grouping and timing logic in `player.py` were written by the developer, Anderson Heinig. Claude Code explained concepts, pointed to documentation, diagnosed errors and reviewed the code, and made small fixes such as correcting indentation.
- **Documentation:** This README, `.gitignore` and `references.md` were drafted by Claude Code and reviewed by the developer.
