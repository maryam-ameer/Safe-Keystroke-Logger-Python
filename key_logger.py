import tkinter as tk
from datetime import datetime

LOG_FILE = "keystrokes.txt"


def log_key(event):
    key = event.keysym

    if key == "Return":
        key = "[ENTER]"
    elif key == "space":
        key = " "
    elif key == "BackSpace":
        key = "[BACKSPACE]"
    elif len(key) > 1:
        key = f"[{key}]"

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{datetime.now().strftime('%H:%M:%S')} : {key}\n")


root = tk.Tk()
root.title("Safe Keystroke Logger")
root.geometry("600x300")

title = tk.Label(
    root,
    text="Safe Keystroke Logger\n(Type only inside this window)",
    font=("Arial", 14)
)
title.pack(pady=20)

textbox = tk.Text(root, width=60, height=10)
textbox.pack()
textbox.focus_set()

textbox.bind("<Key>", log_key)

root.mainloop()