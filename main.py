# The user interface was completely made by AI (Claude Code). All other elements were made by Anderson Heinig
# Last Updated: 2026/12/29

import queue
import threading
from tkinter import *
from tkinter import filedialog, ttk

from reader import loadPackets
from player import playPacket

stop_event = threading.Event()
messages = queue.Queue()   # the playback thread reports status through this
worker = None


def playback_job(path, ip, port):
    """Runs in a background thread so the window stays responsive."""
    try:
        messages.put("Loading file...")
        packets = loadPackets(path)
        messages.put("Playing...")
        finished = playPacket(packets, ip, port, stop_event)
        messages.put("Finished." if finished else "Stopped.")
    except Exception as error:
        messages.put(f"Error: {error}")


def start():
    global worker
    if worker is not None and worker.is_alive():
        return
    path = userfile.get().strip().strip("'").strip('"')
    try:
        port = int(portnumber.get())
    except ValueError:
        status.set("Error: port must be a number")
        return
    stop_event.clear()
    play_button.state(["disabled"])
    worker = threading.Thread(target=playback_job, args=(path, ipaddress.get().strip(), port), daemon=True)
    worker.start()


def stop():
    stop_event.set()


def browse():
    path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if path:
        userfile.set(path)


def check_messages():
    """Runs on the GUI thread every 100 ms and shows any new status text."""
    while not messages.empty():
        text = messages.get()
        status.set(text)
        if text in ("Finished.", "Stopped.") or text.startswith("Error"):
            play_button.state(["!disabled"])
    root.after(100, check_messages)


root = Tk()
root.title("Emotibit Playback via OSC")

mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

userfile = StringVar()
ipaddress = StringVar(value="127.0.0.1")
portnumber = StringVar(value="9000")
status = StringVar(value="Choose a CSV file, then press Play.")

ttk.Label(mainframe, text="CSV file").grid(column=0, row=0, sticky=E)
ttk.Entry(mainframe, width=50, textvariable=userfile).grid(column=1, row=0, sticky=(W, E))
ttk.Button(mainframe, text="Browse...", command=browse).grid(column=2, row=0, sticky=W)

ttk.Label(mainframe, text="IP address").grid(column=0, row=1, sticky=E)
ttk.Entry(mainframe, width=20, textvariable=ipaddress).grid(column=1, row=1, sticky=W)

ttk.Label(mainframe, text="Port").grid(column=0, row=2, sticky=E)
ttk.Entry(mainframe, width=8, textvariable=portnumber).grid(column=1, row=2, sticky=W)

play_button = ttk.Button(mainframe, text="Play", command=start)
play_button.grid(column=1, row=3, sticky=W)
ttk.Button(mainframe, text="Stop", command=stop).grid(column=1, row=3, sticky=E)

ttk.Label(mainframe, textvariable=status).grid(column=0, row=4, columnspan=3, sticky=W)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
mainframe.columnconfigure(1, weight=1)
for child in mainframe.winfo_children():
    child.grid_configure(padx=5, pady=5)

check_messages()
root.mainloop()
