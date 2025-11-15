# main.py

import tkinter as tk
import threading
import time
from difficulty import open_difficulty_window

running = True  

def animate_hangman(canvas, parts):
    direction = 1
    while running:
        for part in parts:
            canvas.move(part, 6 * direction, 0)
        canvas.update()
        time.sleep(0.15)
        direction *= -1

def main():
    global running

    welcome_root = tk.Tk()
    welcome_root.title("Welcome to Hangman")
    welcome_root.geometry("1200x800")
    welcome_root.configure(bg="yellow")

    def on_close():
        global running
        running = False
        welcome_root.destroy()

    welcome_root.protocol("WM_DELETE_WINDOW", on_close)

    left_frame = tk.Frame(welcome_root, width=300, height=700, bg="yellow")
    left_frame.pack(side="left", fill="both", expand=False)

    center_frame = tk.Frame(welcome_root, bg="yellow")
    center_frame.pack(side="right", fill="both", expand=True)

    canvas = tk.Canvas(left_frame, width=300, height=700, bg="yellow", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Gallows
    canvas.create_line(150, 50, 150, 120, width=4)
    canvas.create_line(80, 120, 220, 120, width=6)
    canvas.create_line(220, 120, 220, 500, width=10)
    canvas.create_line(180, 500, 260, 500, width=8)

    # Stickman
    head = canvas.create_oval(130, 120, 170, 160, width=3)
    body = canvas.create_line(150, 160, 150, 240, width=3)
    left_arm = canvas.create_line(150, 180, 125, 210, width=3)
    right_arm = canvas.create_line(150, 180, 175, 210, width=3)
    left_leg = canvas.create_line(150, 240, 125, 280, width=3)
    right_leg = canvas.create_line(150, 240, 175, 280, width=3)
    parts = [head, body, left_arm, right_arm, left_leg, right_leg]

    threading.Thread(target=animate_hangman, args=(canvas, parts), daemon=True).start()

    welcome_label = tk.Label(
        center_frame,
        text="WELCOME TO THE HANGMAN GAME\n\nCREATED BY:\nLAV (23BCS11274)\nBUDDHA DEV (23BCS12709)",
        font=("Courier", 20, "bold"),
        fg="black",
        bg="yellow",
        justify="center"
    )
    welcome_label.pack(expand=True)

    start_button = tk.Button(
        center_frame,
        text="Press ENTER or Click to Start",
        font=("Arial", 14),
        bg="white",
        fg="black",
        activebackground="gray",
        activeforeground="white",
        command=lambda: start_game(welcome_root)
    )
    start_button.pack(pady=20)

    welcome_root.bind("<Return>", lambda event: start_game(welcome_root))
    welcome_root.mainloop()

def start_game(window):
    global running
    running = False
    window.destroy()
    open_difficulty_window()

if __name__ == "__main__":
    main()
