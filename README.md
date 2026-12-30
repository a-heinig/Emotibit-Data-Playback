# EmotiBit Playback via OSC

Replays a previously recorded [EmotiBit](https://github.com/EmotiBit/EmotiBit_Docs) session as if the device were live. The recorded sensor data is read from a CSV file and sent over **OSC (Open Sound Control)** to a receiver such as **TouchDesigner**, using the original timing between samples.

It was built for a live theatre project, where it lets the rest of a show be developed and rehearsed without a performer wearing a sensor.

**Just want to run it?** Start at [Mac setup](#mac-setup) or [Windows setup](#windows-setup). If something goes wrong, see [Troubleshooting](#troubleshooting).

## Before you start

You need:

- **Python 3.13**, installed once from [python.org for Mac](https://www.python.org/downloads/macos/) or [python.org for Windows](https://www.python.org/downloads/windows/).
- **This project:** on its GitHub page, click **Code**, then **Download ZIP**. Unzip it and move the `Emotibit-Data-Playback-main` folder to your **Desktop**.
- **An EmotiBit recording** (a `.csv` file). Recordings are not included in the download.
- **An internet connection** the first time you run it.

## Mac setup

1. Open the **Terminal** app.
2. Paste this and press Return to go to the project folder:

```bash
cd ~/Desktop/Emotibit-Data-Playback-main
```

3. Paste this and press Return to start the app:

```bash
zsh run.sh
```

The first run takes a little longer while it sets itself up. **To open the app again later, repeat these same steps.**

If you put the folder somewhere else, type `cd ` (with a space), drag the folder onto the Terminal window, and press Return in place of step 2.

## Windows setup

These steps have not yet been tested on Windows.

1. Open **PowerShell**.
2. Go to the project folder:

```powershell
cd "$HOME\Desktop\Emotibit-Data-Playback-main"
```

3. Set it up (first time only):

```powershell
py -3.13 -m venv .venv
```

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

4. Start the app:

```powershell
.venv\Scripts\python main.py
```

To open the app again later, do steps 1, 2 and 4.

## Using the app

1. Press **Browse...** and choose your `.csv` recording.
2. Leave **IP address** as `127.0.0.1` and **Port** as `9000` if TouchDesigner is on the same computer. Otherwise, enter the IP address of the computer running TouchDesigner.
3. Press **Play**. The bottom of the window shows the current status.
4. Press **Stop** to end playback.

## Receiving in TouchDesigner

1. Add an **OSC In CHOP**.
2. Set **Network Port** to `9000` (it must match the app).
3. Make sure **Active** is on.

Each type of sensor data arrives as its own channel.

## Troubleshooting

| What you see | What to do |
|---|---|
| `Python 3.13 was not found` | Install Python 3.13 from the link above, then run `zsh run.sh` again. |
| `can't open input file: run.sh` | Terminal is not in the project folder. Repeat step 2 of the Mac setup. |
| `no such file or directory` after `cd` | The folder has a different name or location. Use the drag-the-folder method above. |
| A blank window, or a message that Tk is deprecated | Start the app with `zsh run.sh`, not `python main.py`. |
| Nothing arrives in TouchDesigner | Check that the port matches, **Active** is on, and the app says it is playing. |

## Features

- Reads EmotiBit CSV recordings (PPG, EDA, temperature, accelerometer, gyroscope, magnetometer, heart rate and more).
- Plays packets back in timestamp order, waiting the same gaps as the original recording.
- Sends one OSC message per packet to `/<type tag>` (for example `/AX` or `/PI`), with the packet's samples as the arguments.
- Simple window to choose the file, set the destination IP and port, and start or stop playback.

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
- **Launcher:** `run.sh` and `requirements.txt` were written by Claude Code.
- **Documentation:** This README, `.gitignore` and `references.md` were drafted by Claude Code and reviewed by the developer.
