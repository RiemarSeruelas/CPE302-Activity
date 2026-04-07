import tkinter as tk
from datetime import datetime, time as dt_time
import random

START_TIME = dt_time(7, 30)
END_TIME = dt_time(16, 30)

WIDTH = 180
HEIGHT = 50
RADIUS = 25  # for pill shape

# ---------------- TIMER ----------------
def update_timer():
    try:
        now = datetime.now()
        current_time = now.time()

        if START_TIME <= current_time <= END_TIME:
            end_today = now.replace(hour=16, minute=30, second=0, microsecond=0)
            remaining = end_today - now

            if remaining.total_seconds() <= 0:
                text = "Done"
            else:
                h = int(remaining.total_seconds() // 3600)
                m = int((remaining.total_seconds() % 3600) // 60)
                s = int(remaining.total_seconds() % 60)
                text = f"{h:02d}:{m:02d}:{s:02d}"
        else:
            text = ""

        label.config(text=text)

    except Exception as e:
        print("Error:", e)  # so you can debug

    root.after(1000, update_timer)


def keep_on_screen():
    try:
        x = root.winfo_x()
        y = root.winfo_y()

        if x < 0 or y < 0:
            root.geometry("+10+10")

    except:
        pass

    root.after(2000, keep_on_screen)

# ---------------- DRAG ----------------
def start_move(event):
    root.x = event.x
    root.y = event.y

def do_move(event):
    x = event.x_root - root.x
    y = event.y_root - root.y
    root.geometry(f"+{x}+{y}")

# ---------------- WINDOW ----------------
root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.attributes("-alpha", 0.97)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, highlightthickness=0)
canvas.pack()

# -------- Gradient background --------
for i in range(HEIGHT):
    r = int(18 + i * 0.3)
    g = int(10 + i * 0.2)
    b = int(50 + i * 0.6)
    color = f"#{r:02x}{g:02x}{b:02x}"
    canvas.create_line(0, i, WIDTH, i, fill=color)

# -------- Pill Shape Mask (fake rounded ends) --------
canvas.create_oval(0, 0, HEIGHT, HEIGHT, fill="", outline="")
canvas.create_oval(WIDTH-HEIGHT, 0, WIDTH, HEIGHT, fill="", outline="")

# -------- Subtle Stars --------
for _ in range(12):
    x = random.randint(10, WIDTH-10)
    y = random.randint(10, HEIGHT-10)
    canvas.create_oval(x, y, x+1, y+1, fill="#ffffff", outline="")

# -------- Text --------
label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 14, "bold"),
    fg="#e9e4ff",
    bg="#1a1338"
)

canvas.create_window(WIDTH//2, HEIGHT//2, window=label)

# -------- Position (top-left) --------
root.geometry(f"{WIDTH}x{HEIGHT}+10+10")

# -------- Drag --------
root.bind("<Button-1>", start_move)
root.bind("<B1-Motion>", do_move)

update_timer()
root.mainloop()