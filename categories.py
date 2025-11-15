# categories.py

import tkinter as tk
from game import start_game_window
from config import word_bank

def open_category_window(difficulty="medium"):
    category_window = tk.Tk()
    category_window.title("Choose Category")
    category_window.geometry("1200x800")
    category_window.configure(bg="yellow")

    tk.Label(
        category_window,
        text="Select a Category",
        font=("Arial", 18),
        bg="yellow",
        fg="black"
    ).pack(pady=20)

    for category in word_bank.keys():
        tk.Button(
            category_window,
            text=category,
            font=("Arial", 14),
            width=20,
            bg="white",
            fg="black",
            activebackground="gray",
            command=lambda c=category: select_category(c, difficulty, category_window)
        ).pack(pady=5)

    category_window.mainloop()

def select_category(category, difficulty, window):
    window.destroy()
    start_game_window(category, difficulty)
