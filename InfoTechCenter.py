

import tkinter as tk
import random
from datetime import datetime

# ==========================================
# VEHICLE SETTINGS
# ==========================================

TANK_SIZE = 15
MPG = 28
fuel = 75

# ==========================================
# COLORS
# ==========================================

BG = "#080D14"
PANEL = "#101D2A"
BLUE = "#00CFFF"
CYAN = "#00D9B5"
WHITE = "#FFFFFF"
GRAY = "#8493A5"
DARK = "#243747"
RED = "#FF4545"

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("VOLT | DRIVE")
root.geometry("1100x750")
root.minsize(750, 600)
root.configure(bg=BG)
root.resizable(True, True)

fullscreen = False

def toggle_fullscreen(event=None):
    global fullscreen
    fullscreen = not fullscreen
    root.attributes("-fullscreen", fullscreen)

def exit_fullscreen(event=None):
    global fullscreen
    fullscreen = False
    root.attributes("-fullscreen", False)

root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", exit_fullscreen)

# ==========================================
# MAIN CONTAINER
# ==========================================

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True)

# ==========================================
# LOADING SCREEN
# ==========================================

loading_frame = tk.Frame(main, bg=BG)
loading_frame.pack(fill="both", expand=True)

tk.Label(
    loading_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 16, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(150, 30))

tk.Label(
    loading_frame,
    text="INITIALIZING SYSTEMS",
    font=("Arial", 26, "bold"),
    fg=WHITE,
    bg=BG
).pack(pady=10)

status = tk.Label(
    loading_frame,
    text="Preparing your vehicle...",
    font=("Arial", 12),
    fg=GRAY,
    bg=BG
)
status.pack(pady=10)

bar_bg = tk.Frame(
    loading_frame,
    bg=DARK,
    width=350,
    height=6
)
bar_bg.pack(pady=25)
bar_bg.pack_propagate(False)

progress = tk.Frame(
    bar_bg,
    bg=BLUE,
    width=0,
    height=6
)
progress.pack(side="left")

percentage = tk.Label(
    loading_frame,
    text="0%",
    font=("Arial", 11),
    fg=BLUE,
    bg=BG
)
percentage.pack()

# ==========================================
# WELCOME SCREEN
# ==========================================

welcome_frame = tk.Frame(main, bg=BG)

tk.Label(
    welcome_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 16, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(110, 35))

tk.Label(
    welcome_frame,
    text="WELCOME BACK",
    font=("Arial", 38, "bold"),
    fg=WHITE,
    bg=BG
).pack(pady=10)

tk.Label(
    welcome_frame,
    text="Ready for the road, Driver.",
    font=("Arial", 16),
    fg=GRAY,
    bg=BG
).pack(pady=5)

time_label = tk.Label(
    welcome_frame,
    font=("Arial", 13),
    fg=GRAY,
    bg=BG
)
time_label.pack(pady=30)

def update_time():
    now = datetime.now()
    time_label.config(
        text=now.strftime("%A, %B %d  |  %I:%M %p")
    )
    root.after(1000, update_time)

update_time()

# ==========================================
# DASHBOARD
# ==========================================

dashboard_frame = tk.Frame(main, bg=BG)

# Header

header = tk.Frame(dashboard_frame, bg=BG)
header.pack(fill="x", padx=25, pady=(15, 5))

tk.Label(
    header,
    text="V O L T  |  D R I V E",
    font=("Arial", 16, "bold"),
    fg=BLUE,
    bg=BG
).pack(side="left")

tk.Label(
    header,
    text="VEHICLE STATUS",
    font=("Arial", 10, "bold"),
    fg=CYAN,
    bg=BG
).pack(side="right")

tk.Frame(
    dashboard_frame,
    bg=DARK,
    height=2
).pack(fill="x", padx=25, pady=8)

# ==========================================
# DASHBOARD PANELS
# ==========================================

panels = tk.Frame(dashboard_frame, bg=BG)
panels.pack(fill="both", expand=True, padx=20, pady=10)

panels.grid_columnconfigure(0, weight=1)
panels.grid_columnconfigure(1, weight=1)
panels.grid_rowconfigure(0, weight=1)

# ==========================================
# FUEL PANEL
# ==========================================

fuel_panel = tk.Frame(
    panels,
    bg=PANEL
)
fuel_panel.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=7,
    pady=5
)

tk.Label(
    fuel_panel,
    text="FUEL SYSTEM",
    font=("Arial", 11, "bold"),
    fg=CYAN,
    bg=PANEL
).pack(pady=(20, 5))

tk.Label(
    fuel_panel,
    text="FUEL LEVEL",
    font=("Arial", 21, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(pady=5)

# ==========================================
# GAS GAUGE CANVAS
# ==========================================

canvas = tk.Canvas(
    fuel_panel,
    width=400,
    height=220,
    bg=PANEL,
    highlightthickness=0
)

canvas.pack(fill="x", padx=10, pady=5)
# ==========================================
# GAS GAUGE
# ==========================================

def draw_gauge(value):
    canvas.delete("all")

    width = canvas.winfo_width()

    if width < 100:
        width = 400

    center = width / 2
    radius = min(width * 0.39, 170)

    x1 = center - radius
    x2 = center + radius
    y1 = 5
    y2 = y1 + radius * 2

    value = max(0, min(100, value))

    # Background semicircle
    canvas.create_arc(
        x1, y1, x2, y2,
        start=180,
        extent=-180,
        style=tk.ARC,
        outline=DARK,
        width=20
    )

    # Teal fuel fill
    if value > 0:
        canvas.create_arc(
            x1, y1, x2, y2,
            start=180,
            extent=-180 * (value / 100),
            style=tk.ARC,
            outline=CYAN,
            width=20
        )

    # Percentage
    canvas.create_text(
        center,
        radius * 0.75,
        text=f"{int(value)}%",
        font=("Arial", 36, "bold"),
        fill=WHITE
    )

    # Fuel remaining
    canvas.create_text(
        center,
        radius * 1.05,
        text="FUEL REMAINING",
        font=("Arial", 9, "bold"),
        fill=GRAY
    )

    # Empty indicator
    canvas.create_text(
        center - radius - 5,
        radius + 40,
        text="E",
        font=("Arial", 13, "bold"),
        fill=GRAY
    )

    # Full indicator
    canvas.create_text(
        center + radius + 5,
        radius + 40,
        text="F",
        font=("Arial", 13, "bold"),
        fill=GRAY
    )


# ==========================================
# FUEL INFORMATION
# ==========================================

fuel_info = tk.Frame(
    fuel_panel,
    bg=BG
)
fuel_info.pack(fill="x", padx=15, pady=10)

fuel_info.grid_columnconfigure(0, weight=1)
fuel_info.grid_columnconfigure(1, weight=1)

miles_label = tk.Label(
    fuel_info,
    text="315",
    font=("Arial", 27, "bold"),
    fg=CYAN,
    bg=BG
)
miles_label.grid(row=0, column=0, pady=(12, 0))

tk.Label(
    fuel_info,
    text="MILES TO EMPTY",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=BG
).grid(row=1, column=0, pady=(0, 12))

gallons_label = tk.Label(
    fuel_info,
    text="11.25 GAL",
    font=("Arial", 27, "bold"),
    fg=CYAN,
    bg=BG
)
gallons_label.grid(row=0, column=1, pady=(12, 0))

tk.Label(
    fuel_info,
    text="FUEL IN TANK",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=BG
).grid(row=1, column=1, pady=(0, 12))

# ==========================================
# UPDATE FUEL
# ==========================================

def update_fuel(value):
    global fuel

    fuel = float(value)

    gallons = TANK_SIZE * fuel / 100
    miles = gallons * MPG

    draw_gauge(fuel)

    miles_label.config(text=str(int(miles)))
    gallons_label.config(text=f"{gallons:.2f} GAL")

    if fuel <= 15:
        miles_label.config(fg=RED)
    else:
        miles_label.config(fg=CYAN)

# ==========================================
# FUEL ADJUSTMENT
# ==========================================

tk.Label(
    fuel_panel,
    text="FUEL LEVEL ADJUSTMENT | BETA TEST",
    font=("Arial", 8, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(pady=(10, 0))

slider = tk.Scale(
    fuel_panel,
    from_=0,
    to=100,
    orient="horizontal",
    command=update_fuel,
    bg=PANEL,
    fg=WHITE,
    troughcolor=DARK,
    activebackground=CYAN,
    highlightthickness=0,
    showvalue=False,
    length=300
)
slider.set(fuel)
slider.pack(pady=5)

# Redraw gauge when the window changes size
canvas.bind(
    "<Configure>",
    lambda event: draw_gauge(fuel)
)

# ==========================================
# WEATHER DATA
# ==========================================

weather_options = [
    {
        "condition": "Sunny",
        "icon": "SUN",
        "temp_range": (65, 85),
        "rain": (0, 10),
        "snow": (0, 0)
    },
    {
        "condition": "Partly Cloudy",
        "icon": "PARTLY CLOUDY",
        "temp_range": (55, 78),
        "rain": (5, 25),
        "snow": (0, 0)
    },
    {
        "condition": "Cloudy",
        "icon": "CLOUDY",
        "temp_range": (45, 65),
        "rain": (10, 35),
        "snow": (0, 5)
    },
    {
        "condition": "Rainy",
        "icon": "RAIN",
        "temp_range": (40, 65),
        "rain": (65, 95),
        "snow": (0, 0)
    },
    {
        "condition": "Snowy",
        "icon": "SNOW",
        "temp_range": (15, 34),
        "rain": (0, 5),
        "snow": (60, 95)
    }
]

# ==========================================
# WEATHER PANEL
# ==========================================

weather_panel = tk.Frame(
    panels,
    bg=PANEL
)
weather_panel.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=7,
    pady=5
)

tk.Label(
    weather_panel,
    text="VEHICLE WEATHER",
    font=("Arial", 19, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(pady=(25, 5))

tk.Label(
    weather_panel,
    text="SIMULATED CONDITIONS",
    font=("Arial", 9, "bold"),
    fg=CYAN,
    bg=PANEL
).pack()

tk.Frame(
    weather_panel,
    bg=DARK,
    height=2
).pack(fill="x", padx=25, pady=15)

tk.Label(
    weather_panel,
    text="CURRENT CONDITIONS",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=PANEL
).pack()

date_label = tk.Label(
    weather_panel,
    text=datetime.now().strftime("%A, %B %d"),
    font=("Arial", 11),
    fg=GRAY,
    bg=PANEL
)
date_label.pack(pady=5)

condition_icon = tk.Label(
    weather_panel,
    text="SUN",
    font=("Arial", 20, "bold"),
    fg=CYAN,
    bg=PANEL
)
condition_icon.pack(pady=10)

condition_label = tk.Label(
    weather_panel,
    text="Sunny",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=PANEL
)
condition_label.pack()

temp_label = tk.Label(
    weather_panel,
    text="72°F",
    font=("Arial", 45, "bold"),
    fg=CYAN,
    bg=PANEL
)
temp_label.pack(pady=(15, 0))

feels_label = tk.Label(
    weather_panel,
    text="Feels like 70°F",
    font=("Arial", 12),
    fg=GRAY,
    bg=PANEL
)
feels_label.pack(pady=(0, 20))

# ==========================================
# WEATHER DETAILS
# ==========================================

details = tk.Frame(
    weather_panel,
    bg=PANEL
)
details.pack(fill="x", padx=10, pady=10)

details.grid_columnconfigure(0, weight=1)
details.grid_columnconfigure(1, weight=1)

def create_detail(parent, title, value, column):
    card = tk.Frame(
        parent,
        bg=BG,
        padx=5,
        pady=12
    )
    card.grid(
        row=0,
        column=column,
        sticky="nsew",
        padx=5
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 8, "bold"),
        fg=GRAY,
        bg=BG
    ).pack()

    label = tk.Label(
        card,
        text=value,
        font=("Arial", 22, "bold"),
        fg=CYAN,
        bg=BG
    )
    label.pack(pady=5)

    return label

rain_value = create_detail(
    details,
    "RAIN PROBABILITY",
    "10%",
    0
)

snow_value = create_detail(
    details,
    "SNOW PROBABILITY",
    "0%",
    1
)

# ==========================================
# REFRESH WEATHER
# ==========================================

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

    condition_icon.config(text=weather["icon"])
    condition_label.config(text=weather["condition"])

    temp_label.config(text=f"{temperature}°F")
    feels_label.config(text=f"Feels like {feels_like}°F")

    rain_value.config(text=f"{rain}%")
    snow_value.config(text=f"{snow}%")

    date_label.config(
        text=datetime.now().strftime("%A, %B %d")
    )

# ==========================================
# WEATHER REFRESH BUTTON
# ==========================================

refresh_button = tk.Button(
    weather_panel,
    text="REFRESH WEATHER",
    font=("Arial", 10, "bold"),
    fg=BG,
    bg=CYAN,
    activebackground=WHITE,
    activeforeground=BG,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10,
    command=update_weather
)
refresh_button.pack(pady=15)

# ==========================================
# DASHBOARD FOOTER
# ==========================================

tk.Label(
    dashboard_frame,
    text="DRIVE SMART  •  DRIVE SAFE  |  VOLT SYSTEM ONLINE",
    font=("Arial", 8, "bold"),
    fg="#435366",
    bg=BG
).pack(side="bottom", pady=10)

# ==========================================
# START DRIVE
# ==========================================

def start_drive():

    welcome_frame.pack_forget()

    dashboard_frame.pack(
        fill="both",
        expand=True
    )

    update_fuel(fuel)
    slider.set(fuel)
    update_weather()

# ==========================================
# START DRIVE BUTTON
# ==========================================

start_button = tk.Button(
    welcome_frame,
    text="   START DRIVE   ",
    font=("Arial", 13, "bold"),
    fg=BG,
    bg=BLUE,
    activebackground=WHITE,
    activeforeground=BG,
    relief="flat",
    cursor="hand2",
    command=start_drive,
    padx=20,
    pady=12
)
start_button.pack(pady=30)

# ==========================================
# LOADING ANIMATION
# ==========================================

current_progress = 0

def load():

    global current_progress

    if current_progress <= 100:

        width = int(350 * current_progress / 100)

        progress.config(width=width)
        percentage.config(text=f"{current_progress}%")

        if current_progress < 30:
            status.config(text="Checking vehicle systems...")
        elif current_progress < 65:
            status.config(text="Initializing dashboard...")
        elif current_progress < 90:
            status.config(text="Preparing your experience...")
        else:
            status.config(text="Ready to go!")

        current_progress += 2

        root.after(40, load)

    else:
        loading_frame.pack_forget()

        welcome_frame.pack(
            fill="both",
            expand=True
        )

# ==========================================
# INITIALIZE APPLICATION
# ==========================================

root.after(500, load)

root.mainloop()
