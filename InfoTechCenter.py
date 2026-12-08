
import tkinter as tk
import random
from datetime import datetime

# -----------------------------
# WINDOW SETUP
# -----------------------------
root = tk.Tk()
root.title("Vehicle Weather")
root.configure(bg="#080D14")
root.resizable(True, True)

# Allow window to fit its contents
root.update_idletasks()
root.geometry("900x650")
root.minsize(650, 550)

# Full screen toggle
def toggle_fullscreen(event=None):
    root.attributes(
        "-fullscreen",
        not root.attributes("-fullscreen")
    )

root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", lambda event: root.attributes("-fullscreen", False))
# -----------------------------
# COLORS
# -----------------------------
BG = "#080D14"
PANEL = "#111B28"
TEAL = "#00D6C9"
WHITE = "#F2F6FA"
GRAY = "#8293A5"
DARK_GRAY = "#263546"

# -----------------------------
# SIMULATED WEATHER DATA
# -----------------------------
weather_options = [
    {
        "condition": "Sunny",
        "icon": "☀",
        "temp_range": (65, 85),
        "rain": (0, 10),
        "snow": (0, 0)
    },
    {
        "condition": "Partly Cloudy",
        "icon": "⛅",
        "temp_range": (55, 78),
        "rain": (5, 25),
        "snow": (0, 0)
    },
    {
        "condition": "Cloudy",
        "icon": "☁",
        "temp_range": (45, 65),
        "rain": (10, 35),
        "snow": (0, 5)
    },
    {
        "condition": "Rainy",
        "icon": "🌧",
        "temp_range": (40, 65),
        "rain": (65, 95),
        "snow": (0, 0)
    },
    {
        "condition": "Snowy",
        "icon": "❄",
        "temp_range": (15, 34),
        "rain": (0, 5),
        "snow": (60, 95)
    }
]

# -----------------------------
# HEADER
# -----------------------------
header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=35, pady=(22, 10))

tk.Label(
    header,
    text="VEHICLE WEATHER",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=BG
).pack(side="left")

tk.Label(
    header,
    text="LIVE SIMULATION",
    font=("Arial", 9, "bold"),
    fg=TEAL,
    bg=BG
).pack(side="right")

# Divider
tk.Frame(root, bg=DARK_GRAY, height=2).pack(
    fill="x", padx=35, pady=8
)

# -----------------------------
# MAIN WEATHER PANEL
# -----------------------------
main = tk.Frame(root, bg=PANEL)
main.pack(fill="both", expand=True, padx=35, pady=5)
# Location and date
tk.Label(
    main,
    text="CURRENT CONDITIONS",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(pady=(20, 4))

date_label = tk.Label(
    main,
    text=datetime.now().strftime("%A, %B %d"),
    font=("Arial", 11),
    fg=GRAY,
    bg=PANEL
)
date_label.pack()

# Weather icon
icon_label = tk.Label(
    main,
    text="☀",
    font=("Arial", 55),
    fg=TEAL,
    bg=PANEL
)
icon_label.pack(pady=(10, 0))

# Condition
condition_label = tk.Label(
    main,
    text="Sunny",
    font=("Arial", 19, "bold"),
    fg=WHITE,
    bg=PANEL
)
condition_label.pack()

# Actual temperature
temp_label = tk.Label(
    main,
    text="72°F",
    font=("Arial", 48, "bold"),
    fg=TEAL,
    bg=PANEL
)
temp_label.pack(pady=(5, 0))

# Feels-like temperature
feels_label = tk.Label(
    main,
    text="Feels like 70°F",
    font=("Arial", 12),
    fg=GRAY,
    bg=PANEL
)
feels_label.pack(pady=(0, 20))

# -----------------------------
# WEATHER DETAILS
# -----------------------------
details = tk.Frame(main, bg=PANEL)
details.pack(fill="x", padx=35, pady=5)

def create_detail(parent, title, value):
    card = tk.Frame(parent, bg=BG, padx=10, pady=12)
    card.pack(side="left", expand=True, fill="both", padx=6)

    tk.Label(
        card,
        text=title,
        font=("Arial", 9, "bold"),
        fg=GRAY,
        bg=BG
    ).pack()

    label = tk.Label(
        card,
        text=value,
        font=("Arial", 19, "bold"),
        fg=TEAL,
        bg=BG
    )
    label.pack(pady=(5, 0))

    return label

rain_value = create_detail(details, "RAIN PROBABILITY", "10%")
snow_value = create_detail(details, "SNOW PROBABILITY", "0%")

# -----------------------------
# REFRESH BUTTON
# -----------------------------
def update_weather():
    weather = random.choice(weather_options)

    temperature = random.randint(
        weather["temp_range"][0],
        weather["temp_range"][1]
    )

    feels_like = temperature + random.randint(-6, 4)

    rain = random.randint(
        weather["rain"][0],
        weather["rain"][1]
    )

    snow = random.randint(
        weather["snow"][0],
        weather["snow"][1]
    )

    icon_label.config(text=weather["icon"])
    condition_label.config(text=weather["condition"])

    temp_label.config(text=f"{temperature}°F")
    feels_label.config(text=f"Feels like {feels_like}°F")

    rain_value.config(text=f"{rain}%")
    snow_value.config(text=f"{snow}%")

    date_label.config(
        text=datetime.now().strftime("%A, %B %d")
    )

    refresh_button.config(text="REFRESH WEATHER")

# Button
refresh_button = tk.Button(
    root,
    text="REFRESH WEATHER",
    font=("Arial", 11, "bold"),
    fg=BG,
    bg=TEAL,
    activebackground="#00B8AD",
    activeforeground=BG,
    relief="flat",
    cursor="hand2",
    padx=25,
    pady=10,
    command=update_weather
)
refresh_button.pack(pady=(0, 20))

# -----------------------------
# START
# -----------------------------
update_weather()

root.mainloop()
