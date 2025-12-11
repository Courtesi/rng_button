import tkinter as tk
import os, random

# --- Global counter for active RNG buttons ---
active_buttons = 0

# RNG gradient (red → green)
def interpolate_color(val, min_val=1, max_val=100,
                      start=(229, 31, 31), end=(68, 206, 27)):
    ratio = (val - min_val) / (max_val - min_val)
    r = int(start[0] + (end[0] - start[0]) * ratio)
    g = int(start[1] + (end[1] - start[1]) * ratio)
    b = int(start[2] + (end[2] - start[2]) * ratio)
    return f"#{r:02X}{g:02X}{b:02X}"


class RNGButton:
    def __init__(self, x, y, master=None):
        global active_buttons
        self.root = tk.Toplevel(master)
        self.root.overrideredirect(True)
        transparent_color = "pink"
        self.root.config(bg=transparent_color)
        self.root.wm_attributes("-transparentcolor", transparent_color)
        self.root.wm_attributes("-topmost", True)
        self.root.geometry(f"+{x}+{y}")

        # Circle size
        size = 95
        circle_size = int(size * 0.85)
        offset = (size - circle_size) // 2

        self.canvas = tk.Canvas(self.root, width=size, height=size,
                                bg=transparent_color, highlightthickness=0)
        self.canvas.pack()

        # Start circle solid pink
        self.circle = self.canvas.create_oval(offset, offset,
                                              offset+circle_size, offset+circle_size,
                                              fill="#EF77A9", outline="black", width=3)

        # Start text black
        self.circle_text = self.canvas.create_text(size//2, size//2,
                                                   text="Generate",
                                                   font=("Arial", 10, "bold"),
                                                   fill="black")

        # Bind events
        self.canvas.tag_bind(self.circle, "<Button-1>", self.generate_number)
        self.canvas.tag_bind(self.circle_text, "<Button-1>", self.generate_number)

        self.canvas.bind("<Button-1>", self.start_move)
        self.canvas.bind("<B1-Motion>", self.do_move)
        self.canvas.bind("<Button-3>", self.close_app)

        self.first_click = True
        active_buttons += 1  # track open RNG buttons

    def generate_number(self, event=None):
        # Secure RNG
        if os.name == 'nt':
            num = os.urandom(1)[0] % 100 + 1
        else:
            num = random.SystemRandom().randint(1, 100)

        color_hex = interpolate_color(num)
        self.canvas.itemconfig(self.circle, fill=color_hex)
        self.canvas.itemconfig(self.circle_text, text=str(num), fill="white")
        self.first_click = False
        self.press_effect()

    def press_effect(self):
        self.canvas.move(self.circle, 2, 2)
        self.canvas.move(self.circle_text, 2, 2)
        self.root.after(150, self.release_effect)

    def release_effect(self):
        self.canvas.move(self.circle, -2, -2)
        self.canvas.move(self.circle_text, -2, -2)

    def start_move(self, event):
        self.root.x, self.root.y = event.x, event.y

    def do_move(self, event):
        self.root.geometry(f"+{self.root.winfo_x() + (event.x-self.root.x)}+{self.root.winfo_y() + (event.y-self.root.y)}")

    def close_app(self, event=None):
        global active_buttons
        self.root.destroy()
        active_buttons -= 1
        if active_buttons == 0:
            self.root.master.quit()  # exit Tk loop completely


# --- Startup menu ---
def start_app():
    try:
        count = int(entry.get())
    except ValueError:
        return  # ignore invalid input

    # Create buttons in cascading layout
    start_x, start_y = 200, 200
    offset = 40
    for i in range(count):
        RNGButton(start_x + i*offset, start_y + i*offset, master=root)

    menu.destroy()  # close menu after spawning buttons


def close_menu():
    # If menu is closed before buttons created, quit app
    if active_buttons == 0:
        root.quit()
    else:
        menu.destroy()  # just close the menu window


# === Hidden root ===
root = tk.Tk()
root.withdraw()  # Hide the root completely

# Menu as a Toplevel
menu = tk.Toplevel(root)
menu.title("RNG Button Setup")
menu.geometry("250x120")
menu.resizable(False, False)
menu.protocol("WM_DELETE_WINDOW", close_menu)

label = tk.Label(menu, text="How many RNG buttons?", font=("Arial", 10))
label.pack(pady=10)

entry = tk.Entry(menu, justify="center")
entry.pack(pady=5)

btn = tk.Button(menu, text="Enter", command=start_app)
btn.pack(pady=10)

# Run app
root.mainloop()
