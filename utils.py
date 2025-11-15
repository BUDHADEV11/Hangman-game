# utils.py

def update_display_word(word, guessed_letters, display_var):
    display = " ".join([letter if letter in guessed_letters else "_" for letter in word])
    display_var.set(display)

def update_hint_display(hints, hint_index, hint_label):
    shown_hints = "\n".join(f"- {h}" for h in hints[:hint_index + 1])
    hint_label.config(text=f"Hints:\n{shown_hints}")

def update_score(score, score_label):
    score_label.config(text=f"Wins: {score['wins']}   Losses: {score['losses']}")

def update_points(points, points_label):
    points_label.config(text=f"Points: {points}")
