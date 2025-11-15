# game.py

import tkinter as tk
from tkinter import messagebox
import random
import string
from config import word_bank, max_lives, hangman_stages
from utils import update_display_word, update_hint_display, update_score, update_points
from timer import set_timer_label, start_timer, stop_timer

# Global state
score = {"wins": 0, "losses": 0}
letter_buttons = {}
highest_score = 0

def start_game_window(category, difficulty="medium"):
    global root, word, hints, guessed_letters, hint_index, lives, round_score
    global display_var, score_label, points_label, hint_label, hangman_label
    global keyboard_frame, high_score_label, feedback_label, timer_display
    global current_difficulty, current_category

    current_difficulty = difficulty
    current_category = category

    word, hints = random.choice(word_bank[category])
    guessed_letters = []
    hint_index = 0
    lives = max_lives
    round_score = 100

    root = tk.Tk()
    root.title(f"Hangman - {category}")
    root.geometry("1200x800")
    root.configure(bg="yellow")

    top_frame = tk.Frame(root, bg="yellow")
    top_frame.pack(pady=10)

    score_label = tk.Label(top_frame, font=("Arial", 14), bg="yellow", fg="black")
    score_label.pack()

    points_label = tk.Label(top_frame, font=("Arial", 14), bg="yellow", fg="black")
    points_label.pack()

    high_score_label = tk.Label(top_frame, font=("Arial", 14), bg="yellow", fg="black")
    high_score_label.pack()

    timer_display = tk.Label(top_frame, font=("Arial", 14), bg="yellow", fg="black")
    timer_display.pack()
    set_timer_label(timer_display)

    hint_label = tk.Label(root, font=("Arial", 14), justify="center", wraplength=800,
                          bg="yellow", fg="black")
    hint_label.pack(pady=5)

    hangman_label = tk.Label(root, font=("Courier", 14), justify="left",
                             bg="yellow", fg="black")
    hangman_label.pack(pady=5)

    display_var = tk.StringVar()
    display_label = tk.Label(root, textvariable=display_var, font=("Courier", 32),
                             bg="yellow", fg="black")
    display_label.pack(pady=10)

    feedback_label = tk.Label(root, font=("Arial", 30), bg="yellow", fg="black")
    feedback_label.pack(pady=5)

    keyboard_frame = tk.Frame(root, bg="yellow")
    keyboard_frame.pack()

    button_frame = tk.Frame(root, bg="yellow")
    button_frame.pack(pady=10)

    tk.Button(button_frame, text="🔁 Restart", font=("Arial", 12),
              bg="white", fg="black", activebackground="gray",
              command=lambda: restart_game(current_category, current_difficulty)).pack(side="left", padx=10)

    tk.Button(button_frame, text="🏠 Home", font=("Arial", 12),
              bg="white", fg="black", activebackground="gray",
              command=go_home).pack(side="left", padx=10)

    restart_game(category, difficulty)
    root.mainloop()

def restart_game(category, difficulty):
    global word, hints, guessed_letters, hint_index, lives, round_score

    word, hints = random.choice(word_bank[category])
    guessed_letters = []
    hint_index = 0
    lives = max_lives
    round_score = 100

    create_keyboard()
    update_display_word(word, guessed_letters, display_var)
    update_hint_display(hints, hint_index, hint_label)
    update_score(score, score_label)
    update_points(round_score, points_label)
    update_high_score()
    update_hangman()
    root.configure(bg="yellow")
    feedback_label.config(text="")

    # Start timer based on difficulty
    if difficulty == "medium":
        start_timer(timeout_handler, 60)
    elif difficulty == "hard":
        start_timer(timeout_handler, 30)

def create_keyboard():
    for widget in keyboard_frame.winfo_children():
        widget.destroy()
    for i, letter in enumerate(string.ascii_uppercase):
        btn = tk.Button(
            keyboard_frame, text=letter, width=4, height=2,
            font=("Arial", 12),
            bg="white", fg="black",
            activebackground="gray",
            command=lambda l=letter.lower(): handle_guess(l)
        )
        btn.grid(row=i // 9, column=i % 9, padx=2, pady=2)
        letter_buttons[letter.lower()] = btn

def handle_guess(letter):
    global lives, round_score, hint_index, highest_score

    if letter in letter_buttons:
        letter_buttons[letter].config(state="disabled")

    if letter in guessed_letters or lives <= 0:
        return

    guessed_letters.append(letter)

    if letter in word:
        show_feedback("🙂")
    else:
        show_feedback("🙁")
        lives -= 1
        round_score = max(0, round_score - int(100 / max_lives))
        if hint_index + 1 < len(hints):
            hint_index += 1

    update_display_word(word, guessed_letters, display_var)
    update_hint_display(hints, hint_index, hint_label)
    update_points(round_score, points_label)
    update_hangman()

    if all(l in guessed_letters for l in word):
        score["wins"] += 1
        update_score(score, score_label)
        disable_keyboard()
        root.configure(bg="green")
        stop_timer()
        if round_score > highest_score:
            highest_score = round_score
        update_high_score()
        messagebox.showinfo(
            "You Win!",
            f"You guessed the word: {word}\nScore: {round_score}/100\n\nYay! Thank You for saving me Chief.. You are really intelligent 🎉"
        )

    elif lives == 0:
        score["losses"] += 1
        update_score(score, score_label)
        disable_keyboard()
        root.configure(bg="red")
        stop_timer()
        if round_score > highest_score:
            highest_score = round_score
        update_high_score()
        messagebox.showinfo(
            "Game Over",
            f"The word was: {word}\nScore: {round_score}/100\n\nOOPS!! Meet you in next life Bye and Study hard... 💀"
        )

def timeout_handler():
    score["losses"] += 1
    update_score(score, score_label)
    disable_keyboard()
    root.configure(bg="red")
    update_high_score()
    messagebox.showinfo(
        "Time's Up!",
        f"The word was: {word}\n\n⏰ Time is over!\n\nOOPS!! Meet you in next life Bye and Study hard... 💀"
    )

def update_hangman():
    hangman_label.config(text=hangman_stages[6 - lives])

def disable_keyboard():
    for btn in letter_buttons.values():
        btn.config(state="disabled")

def update_high_score():
    high_score_label.config(text=f"Highest Score: {highest_score}")

def show_feedback(symbol):
    feedback_label.config(text=symbol)
    feedback_label.after(2000, lambda: feedback_label.config(text=""))

def go_home():
    stop_timer()
    root.destroy()
    from main import main
    main()

def return_to_categories():
    stop_timer()
    root.destroy()
    from categories import open_category_window
    open_category_window(current_difficulty)
