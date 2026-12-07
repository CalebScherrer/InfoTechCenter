
import tkinter as tk
from datetime import datetime

# Window setup
root = tk.Tk()
root.title("Vehicle Welcome")
root.geometry("900x550")
root.configure(bg="#080D14")
root.resizable(False, False)

# Colors
BG = "#080D14"
BLUE = "#00CFFF"
WHITE = "#FFFFFF"
GRAY = "#8493A5"

# Main container
main = tk.Frame(root, bg=BG)
main.pack(expand=True, fill="both")

# -------------------------
# LOADING SCREEN
# -------------------------

loading_frame = tk.Frame(main, bg=BG)
loading_frame.pack(expand=True, fill="both")

brand = tk.Label(
    loading_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=BG
)
brand.pack(pady=(130, 25))

loading_text = tk.Label(
    loading_frame,
    text="INITIALIZING SYSTEMS",
    font=("Arial", 24, "bold"),
    fg=WHITE,
    bg=BG
)
loading_text.pack(pady=10)

status = tk.Label(
    loading_frame,
    text="Preparing your vehicle...",
    font=("Arial", 12),
    fg=GRAY,
    bg=BG
)
status.pack(pady=10)

# Progress bar background
bar_bg = tk.Frame(
    loading_frame,
    bg="#1B2938",
    width=350,
    height=5
)
bar_bg.pack(pady=25)
bar_bg.pack_propagate(False)

# Progress bar fill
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

# -------------------------
# WELCOME PAGE
# -------------------------

welcome_frame = tk.Frame(main, bg=BG)

tk.Label(
    welcome_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 13, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(65, 25))

welcome = tk.Label(
    welcome_frame,
    text="WELCOME BACK",
    font=("Arial", 34, "bold"),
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
time_label.pack(pady=25)

def update_time():
    now = datetime.now()
    time_label.config(
        text=now.strftime("%A, %B %d  |  %I:%M %p")
    )
    root.after(1000, update_time)

update_time()

# Start button
def start_drive():
    welcome.config(text="ENJOY THE DRIVE")
    driver.config(text="All systems ready. Have a safe trip!")
    start_button.pack_forget()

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

# Footer
tk.Label(
    welcome_frame,
    text="DRIVE SMART  •  DRIVE SAFE",
    font=("Arial", 9, "bold"),
    fg="#435366",
    bg=BG
).pack(side="bottom", pady=20)

# -------------------------
# LOADING ANIMATION
# -------------------------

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
        welcome_frame.pack(expand=True, fill="both")

# Start loading animation
root.after(500, load)

root.mainloop()









