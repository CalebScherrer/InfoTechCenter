

import tkinter as tk

# ==========================================
# VEHICLE FUEL SYSTEM
# ==========================================

TANK_SIZE = 15
MPG = 28

BG = "#080F18"
PANEL = "#101D2A"
CYAN = "#00D9B5"
WHITE = "#F0F7FF"
GREY = "#718397"
DARK = "#243747"
RED = "#FF4545"

fuel = 75

# ==========================================
# WINDOW
# ==========================================

root = tk.Tk()
root.title("Vehicle Fuel System")
root.geometry("600x540")
root.configure(bg=BG)
root.resizable(False, False)

# ==========================================
# HEADER
# ==========================================

tk.Label(
    root,
    text="VEHICLE STATUS",
    font=("Segoe UI", 11, "bold"),
    fg=CYAN,
    bg=BG
).pack(pady=(20, 5))

tk.Label(
    root,
    text="FUEL LEVEL",
    font=("Segoe UI", 23, "bold"),
    fg=WHITE,
    bg=BG
).pack()

# ==========================================
# GAUGE CANVAS
# ==========================================

canvas = tk.Canvas(
    root,
    width=500,
    height=245,
    bg=BG,
    highlightthickness=0
)
canvas.pack(pady=5)


def draw_gauge(value):

    canvas.delete("all")

    # Gauge dimensions
    x1, y1 = 90, 15
    x2, y2 = 410, 335

    value = max(0, min(100, value))

    # Background upward semicircle
    canvas.create_arc(
        x1, y1, x2, y2,
        start=0,
        extent=180,
        style=tk.ARC,
        outline=DARK,
        width=24
    )

    # Teal fuel fill - left to right
    if value > 0:
        canvas.create_arc(
            x1, y1, x2, y2,
            start=180,
            extent=-180 * (value / 100),
            style=tk.ARC,
            outline=CYAN,
            width=24
        )

    # Center percentage
    canvas.create_text(
        250, 145,
        text=f"{int(value)}%",
        font=("Segoe UI", 46, "bold"),
        fill=WHITE
    )

    # Subtitle
    canvas.create_text(
        250, 185,
        text="FUEL REMAINING",
        font=("Segoe UI", 10, "bold"),
        fill=GREY
    )

    # Empty and full labels
    canvas.create_text(
        85, 205,
        text="E",
        font=("Segoe UI", 16, "bold"),
        fill=GREY
    )

    canvas.create_text(
        415, 205,
        text="F",
        font=("Segoe UI", 16, "bold"),
        fill=GREY
    )


# ==========================================
# INFORMATION PANEL
# ==========================================

info = tk.Frame(root, bg=PANEL)
info.pack(fill="x", padx=45, pady=10)

# Miles remaining
miles_label = tk.Label(
    info,
    text="315",
    font=("Segoe UI", 32, "bold"),
    fg=CYAN,
    bg=PANEL
)
miles_label.grid(row=0, column=0, pady=(15, 0), padx=45)

tk.Label(
    info,
    text="MILES TO EMPTY",
    font=("Segoe UI", 9, "bold"),
    fg=GREY,
    bg=PANEL
).grid(row=1, column=0, pady=(0, 15))

# Gallons remaining
gallons_label = tk.Label(
    info,
    text="11.25 GAL",
    font=("Segoe UI", 20, "bold"),
    fg=WHITE,
    bg=PANEL
)
gallons_label.grid(row=0, column=1, pady=(15, 0), padx=35)

tk.Label(
    info,
    text="FUEL IN TANK",
    font=("Segoe UI", 9, "bold"),
    fg=GREY,
    bg=PANEL
).grid(row=1, column=1, pady=(0, 15))


# ==========================================
# UPDATE FUEL SYSTEM
# ==========================================

def update_fuel(value):

    global fuel

    fuel = float(value)

    # Calculate fuel information
    gallons = TANK_SIZE * fuel / 100
    miles = gallons * MPG

    # Update gauge
    draw_gauge(fuel)

    # Update information
    miles_label.config(text=str(int(miles)))
    gallons_label.config(text=f"{gallons:.2f} GAL")

    # Low fuel warning
    if fuel <= 15:
        miles_label.config(fg=RED)
    else:
        miles_label.config(fg=CYAN)


# ==========================================
# FUEL ADJUSTMENT SLIDER
# ==========================================

tk.Label(
    root,
    text="FUEL LEVEL ADJUSTMENT",
    font=("Segoe UI", 9, "bold"),
    fg=GREY,
    bg=BG
).pack(pady=(10, 0))

slider = tk.Scale(
    root,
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
    length=420
)

slider.set(fuel)
slider.pack(pady=5)


# ==========================================
# FOOTER
# ==========================================

tk.Label(
    root,
    text="FUEL SYSTEM  |  ONLINE",
    font=("Segoe UI", 8, "bold"),
    fg=CYAN,
    bg=BG
).pack(pady=10)


# ==========================================
# START SYSTEM
# ==========================================

update_fuel(fuel)

root.mainloop()
