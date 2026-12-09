

import tkinter as tk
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
root.geometry("900x650")
root.minsize(650, 500)
root.configure(bg=BG)

# Allow window resizing
root.resizable(True, True)

# Full-screen mode
fullscreen = False

def toggle_fullscreen(event=None):
    global fullscreen
    fullscreen = not fullscreen
    root.attributes("-fullscreen", fullscreen)

def exit_fullscreen(event=None):
    global fullscreen
    fullscreen = False
    root.attributes("-fullscreen", False)

# Keyboard shortcuts
root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", exit_fullscreen)

main = tk.Frame(root, bg=BG)
main.pack(expand=True, fill="both")

# ==========================================
# LOADING SCREEN
# ==========================================

loading_frame = tk.Frame(main, bg=BG)
loading_frame.pack(expand=True, fill="both")

tk.Label(
    loading_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(130, 25))

tk.Label(
    loading_frame,
    text="INITIALIZING SYSTEMS",
    font=("Arial", 24, "bold"),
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
    bg="#1B2938",
    width=350,
    height=5
)
bar_bg.pack(pady=25)
bar_bg.pack_propagate(False)

progress = tk.Frame(
    bar_bg,
    bg=BLUE,
    width=0,
    height=5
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
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(100, 35))

welcome = tk.Label(
    welcome_frame,
    text="WELCOME BACK",
    font=("Arial", 36, "bold"),
    fg=WHITE,
    bg=BG
)
welcome.pack(pady=10)

driver = tk.Label(
    welcome_frame,
    text="Ready for the road, Driver.",
    font=("Arial", 16),
    fg=GRAY,
    bg=BG
)
driver.pack(pady=5)

# Date and time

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
# DASHBOARD SCREEN
# ==========================================

dashboard_frame = tk.Frame(main, bg=BG)

tk.Label(
    dashboard_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 13, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(15, 5))

tk.Label(
    dashboard_frame,
    text="VEHICLE STATUS",
    font=("Arial", 10, "bold"),
    fg=CYAN,
    bg=BG
).pack()

tk.Label(
    dashboard_frame,
    text="FUEL LEVEL",
    font=("Arial", 21, "bold"),
    fg=WHITE,
    bg=BG
).pack(pady=3)


# ==========================================
# GAS GAUGE
# ==========================================

canvas = tk.Canvas(
    dashboard_frame,
    width=430,
    height=195,
    bg=BG,
    highlightthickness=0
)
canvas.pack(pady=0, expand=True)

def draw_gauge(value):

    canvas.delete("all")

    x1, y1 = 55, 5
    x2, y2 = 375, 325

    value = max(0, min(100, value))

    # Background semicircle
    canvas.create_arc(
        x1, y1, x2, y2,
        start=0,
        extent=180,
        style=tk.ARC,
        outline=DARK,
        width=22
    )

    # Teal fuel fill
    if value > 0:
        canvas.create_arc(
            x1, y1, x2, y2,
            start=180,
            extent=-180 * (value / 100),
            style=tk.ARC,
            outline=CYAN,
            width=22
        )

    # Percentage
    canvas.create_text(
        215, 115,
        text=f"{int(value)}%",
        font=("Arial", 38, "bold"),
        fill=WHITE
    )

    canvas.create_text(
        215, 150,
        text="FUEL REMAINING",
        font=("Arial", 9, "bold"),
        fill=GRAY
    )

    canvas.create_text(
        48, 177,
        text="E",
        font=("Arial", 13, "bold"),
        fill=GRAY
    )

    canvas.create_text(
        382, 177,
        text="F",
        font=("Arial", 13, "bold"),
        fill=GRAY
    )


# ==========================================
# FUEL INFORMATION
# ==========================================

info = tk.Frame(
    dashboard_frame,
    bg=PANEL
)
info.pack(pady=5)

miles_label = tk.Label(
    info,
    text="315",
    font=("Arial", 27, "bold"),
    fg=CYAN,
    bg=PANEL
)
miles_label.grid(
    row=0, column=0,
    padx=55, pady=(10, 0)
)

tk.Label(
    info,
    text="MILES TO EMPTY",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=PANEL
).grid(row=1, column=0, pady=(0, 10))

gallons_label = tk.Label(
    info,
    text="11.25 GAL",
    font=("Arial", 19, "bold"),
    fg=WHITE,
    bg=PANEL
)
gallons_label.grid(
    row=0, column=1,
    padx=40, pady=(10, 0)
)

tk.Label(
    info,
    text="FUEL IN TANK",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=PANEL
).grid(row=1, column=1, pady=(0, 10))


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
# FUEL ADJUSTMENT SLIDER
# ==========================================

tk.Label(
    dashboard_frame,
    text="FUEL LEVEL ADJUSTMENT | BETA TEST",
    font=("Arial", 8, "bold"),
    fg=GRAY,
    bg=BG
).pack(pady=(5, 0))

slider = tk.Scale(
    dashboard_frame,
    from_=0,
    to=100,
    orient="horizontal",
    command=update_fuel,
    bg=BG,
    fg=WHITE,
    troughcolor=DARK,
    activebackground=CYAN,
    highlightthickness=0,
    showvalue=False,
    length=350,
    sliderrelief="flat"
)
slider.set(fuel)
slider.pack(pady=0)


# ==========================================
# DASHBOARD FOOTER
# ==========================================

tk.Label(
    dashboard_frame,
    text="DRIVE SMART  •  DRIVE SAFE  |  FUEL SYSTEM ONLINE",
    font=("Arial", 8, "bold"),
    fg="#435366",
    bg=BG
).pack(side="bottom", pady=8)


# ==========================================
# START DRIVE BUTTON
# ==========================================

def start_drive():

    welcome_frame.pack_forget()

    dashboard_frame.pack(
        expand=True,
        fill="both"
    )

    update_fuel(fuel)

    slider.set(fuel)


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
            expand=True,
            fill="both"
        )


# ==========================================
# START APPLICATION
# ==========================================

root.after(500, load)

root.mainloop()
