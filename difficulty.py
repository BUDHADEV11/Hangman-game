# difficulty.py

import tkinter as tk
from categories import open_category_window

def open_difficulty_window():
    window = tk.Tk()
    window.title("Select Difficulty")
    window.geometry("1200x800")
    window.configure(bg="yellow")

    tk.Label(
        window,
        text="Choose Difficulty Level",
        font=("Arial", 24),
        bg="yellow",
        fg="black"
    ).pack(pady=50)

    def select_difficulty(level):
        window.destroy()
        open_category_window(level)

    difficulties = [("Easy", "easy"), ("Medium", "medium"), ("Hard", "hard")]
    for name, level in difficulties:
        tk.Button(
            window,
            text=name,
            font=("Arial", 18),
            width=20,
            bg="white",
            fg="black",
            activebackground="gray",
            command=lambda l=level: select_difficulty(l)
        ).pack(pady=20)

    window.mainloop()
