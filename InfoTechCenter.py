
import tkinter as tk
from tkinter import ttk

# ==========================================
# VOLT DRIVE - MUSIC BRANCH
# ==========================================

BG = "#080D14"
PANEL = "#101D2A"
BLUE = "#00CFFF"
CYAN = "#00D9B5"
WHITE = "#FFFFFF"
GRAY = "#8295A8"

# ==========================================
# RADIO STATIONS
# ==========================================

stations = [
    {"name": "VOLT FM", "frequency": "88.5", "genre": "Electronic"},
    {"name": "ROCK ZONE", "frequency": "92.1", "genre": "Rock"},
    {"name": "HIT MIX", "frequency": "96.7", "genre": "Pop"},
    {"name": "COUNTRY ROAD", "frequency": "101.3", "genre": "Country"},
    {"name": "HIP HOP CENTRAL", "frequency": "105.5", "genre": "Hip Hop"},
    {"name": "CHILL WAVE", "frequency": "107.9", "genre": "Lo-Fi"},
]

current_station = 0
playing = True
volume = 50

# ==========================================
# WINDOW
# ==========================================

root = tk.Tk()
root.title("VOLT Drive - Music")
root.geometry("950x650")
root.minsize(650, 500)
root.configure(bg=BG)

# ==========================================
# FULLSCREEN
# ==========================================

def toggle_fullscreen(event=None):
    root.attributes(
        "-fullscreen",
        not root.attributes("-fullscreen")
    )

root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=35, pady=20)

tk.Label(
    header,
    text="VOLT DRIVE",
    font=("Arial", 23, "bold"),
    fg=CYAN,
    bg=BG
).pack(side="left")

tk.Label(
    header,
    text="MUSIC SYSTEM",
    font=("Arial", 12, "bold"),
    fg=GRAY,
    bg=BG
).pack(side="right")

# ==========================================
# MAIN RADIO PANEL
# ==========================================

main = tk.Frame(root, bg=PANEL)
main.pack(fill="both", expand=True, padx=35, pady=10)

tk.Label(
    main,
    text="NOW TUNED TO",
    font=("Arial", 12, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(pady=(30, 10))

# ==========================================
# STATION DISPLAY
# ==========================================

frequency_label = tk.Label(
    main,
    text="88.5",
    font=("Arial", 64, "bold"),
    fg=CYAN,
    bg=PANEL
)
frequency_label.pack()

tk.Label(
    main,
    text="FM",
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=PANEL
).pack()

station_label = tk.Label(
    main,
    text="VOLT FM",
    font=("Arial", 22, "bold"),
    fg=WHITE,
    bg=PANEL
)
station_label.pack(pady=(15, 5))

genre_label = tk.Label(
    main,
    text="Electronic",
    font=("Arial", 12),
    fg=GRAY,
    bg=PANEL
)
genre_label.pack()

# ==========================================
# PLAYING STATUS
# ==========================================

status_label = tk.Label(
    main,
    text="▶  RADIO PLAYING",
    font=("Arial", 11, "bold"),
    fg=CYAN,
    bg=PANEL
)
status_label.pack(pady=25)

# ==========================================
# STATION CONTROLS
# ==========================================

controls = tk.Frame(main, bg=PANEL)
controls.pack(pady=10)

def change_station(direction):
    global current_station

    current_station = (
        current_station + direction
    ) % len(stations)

    update_station()

def update_station():
    station = stations[current_station]

    frequency_label.config(
        text=station["frequency"]
    )

    station_label.config(
        text=station["name"]
    )

    genre_label.config(
        text=station["genre"]
    )

    if playing:
        status_label.config(
            text="▶  RADIO PLAYING",
            fg=CYAN
        )
    else:
        status_label.config(
            text="Ⅱ  RADIO PAUSED",
            fg=GRAY
        )

def button_style(parent, text, command, width=8):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 15, "bold"),
        fg=WHITE,
        bg="#183044",
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        width=width,
        cursor="hand2",
        pady=10
    )

button_style(
    controls,
    "⏮",
    lambda: change_station(-1),
    5
).pack(side="left", padx=10)

def toggle_play():
    global playing
    playing = not playing
    update_station()

play_button = button_style(
    controls,
    "Ⅱ",
    toggle_play,
    5
)
play_button.pack(side="left", padx=10)

button_style(
    controls,
    "⏭",
    lambda: change_station(1),
    5
).pack(side="left", padx=10)

# ==========================================
# VOLUME CONTROL
# ==========================================

volume_frame = tk.Frame(main, bg=PANEL)
volume_frame.pack(pady=30)

tk.Label(
    volume_frame,
    text="VOLUME",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=PANEL
).pack()

volume_value = tk.IntVar(value=50)

volume_slider = tk.Scale(
    volume_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_value,
    bg=PANEL,
    fg=CYAN,
    troughcolor="#263C50",
    highlightthickness=0,
    activebackground=CYAN,
    length=300,
    font=("Arial", 10),
    showvalue=True
)
volume_slider.pack(pady=8)

# ==========================================
# STATION LIST
# ==========================================

tk.Label(
    main,
    text="AVAILABLE STATIONS",
    font=("Arial", 11, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(pady=(5, 10))

station_list = tk.Frame(main, bg=PANEL)
station_list.pack(pady=(0, 20))

for i, station in enumerate(stations):

    def select_station(index=i):
        global current_station
        current_station = index
        update_station()

    tk.Button(
        station_list,
        text=station["name"],
        command=select_station,
        font=("Arial", 9, "bold"),
        fg=CYAN,
        bg="#183044",
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        cursor="hand2",
        padx=10,
        pady=7
    ).pack(side="left", padx=4)

# ==========================================
# FOOTER
# ==========================================

tk.Label(
    root,
    text="VOLT DRIVE  •  ENTERTAINMENT SYSTEM",
    font=("Arial", 9),
    fg=GRAY,
    bg=BG
).pack(pady=12)

# ==========================================
# START
# ==========================================

root.mainloop()

