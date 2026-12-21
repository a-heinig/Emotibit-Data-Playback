# References

## Step 1: Reading the CSV (`reader.py`)

- [csv](https://docs.python.org/3/library/csv.html): the examples at the bottom of the page show the basic `csv.reader` loop.
- [Python tutorial, introduction](https://docs.python.org/3/tutorial/introduction.html): see the section on lists for slicing.
- [dataclasses](https://docs.python.org/3/library/dataclasses.html): the first example is enough for now.
- [pathlib](https://docs.python.org/3/library/pathlib.html): see "Basic use" and `Path.open`.

## Step 2: Playback timing

- [itertools.pairwise](https://docs.python.org/3/library/itertools.html#itertools.pairwise): compare each item with the next one.
- [itertools.groupby](https://docs.python.org/3/library/itertools.html#itertools.groupby): group neighbouring items that share a value, such as a timestamp.

## Later steps: OSC output and data format

- [python-osc](https://github.com/attwad/python-osc): the README has a short client example for sending messages.
- [TouchDesigner OSC In CHOP](https://docs.derivative.ca/OSC_In_CHOP): the receiving end.
- [EmotiBit docs](https://github.com/EmotiBit/EmotiBit_Docs): what the type tags and data format mean.
