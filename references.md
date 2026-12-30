# References

## Step 1: Reading the CSV (`reader.py`)

- [csv](https://docs.python.org/3/library/csv.html): the examples at the bottom of the page show the basic `csv.reader` loop.
- [Python tutorial, introduction](https://docs.python.org/3/tutorial/introduction.html): see the section on lists for slicing.
- [dataclasses](https://docs.python.org/3/library/dataclasses.html): the first example is enough for now.
- [pathlib](https://docs.python.org/3/library/pathlib.html): see "Basic use" and `Path.open`.

## Step 2: Playback timing

- [itertools.pairwise](https://docs.python.org/3/library/itertools.html#itertools.pairwise): compare each item with the next one.
- [itertools.groupby](https://docs.python.org/3/library/itertools.html#itertools.groupby): group neighbouring items that share a value, such as a timestamp.

## Step 3: User interface

- [tkinter (Python docs)](https://docs.python.org/3/library/tkinter.html): the GUI toolkit that ships with Python, so there is nothing to install.
- [tkinter.ttk](https://docs.python.org/3/library/tkinter.ttk.html): the themed widgets (buttons, entries, progress bars) that look native.
- [TkDocs tutorial](https://tkdocs.com/tutorial/): the best step-by-step Tkinter walkthrough; start with "A First (Real) Example".
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter): modern-looking widgets on top of Tkinter, with the same structure.
- [Qt for Python (PySide6)](https://doc.qt.io/qtforpython-6/): a fuller desktop toolkit, heavier to learn.
- [Dear PyGui](https://dearpygui.readthedocs.io/en/latest/): fast, immediate-mode GUI, good for live data displays.
- [NiceGUI](https://nicegui.io/documentation): build the interface as a web page served by your Python program.
- [threading](https://docs.python.org/3/library/threading.html): needed so playback does not freeze the window; see `Thread` and `Event`.
- [argparse](https://docs.python.org/3/library/argparse.html): command-line options, useful for a no-GUI mode.

## Later steps: OSC output and data format

- [python-osc](https://github.com/attwad/python-osc): the README has a short client example for sending messages.
- [TouchDesigner OSC In CHOP](https://docs.derivative.ca/OSC_In_CHOP): the receiving end.
- [EmotiBit docs](https://github.com/EmotiBit/EmotiBit_Docs): what the type tags and data format mean.

## Distribution

- Python installers for macOS (includes a current Tk): https://www.python.org/downloads/macos/
- Python installers for Windows: https://www.python.org/downloads/windows/
