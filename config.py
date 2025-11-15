# config.py

max_lives = 6
score_per_miss = int(100 / max_lives)

hangman_stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========="""
]

word_bank = {
    "Animals": [
        ("elephant", ["Largest land animal", "Has a trunk"]),
        ("giraffe", ["Tall with long neck", "Eats leaves"]),
        ("kangaroo", ["Hops and has a pouch", "From Australia"]),
        ("dolphin", ["Intelligent sea animal", "Jumps and plays"]),
        ("panda", ["Black and white bear", "Eats bamboo"]),
    ],
    "Games": [
        ("hangman", ["Word guessing game", "Stick figure"]),
        ("chess", ["Board game with kings", "Checkmate"]),
        ("ludo", ["Colorful board game", "Dice and tokens"]),
        ("carrom", ["Coins and striker", "Played on board"]),
        ("snake", ["Classic phone game", "Eat and grow"]),
    ],
    "Instruments": [
        ("guitar", ["Has strings", "Acoustic or electric"]),
        ("piano", ["88 keys", "Played with fingers"]),
        ("violin", ["Small, bowed", "High-pitched"]),
        ("drums", ["Rhythmic and loud", "Hit with sticks"]),
        ("flute", ["Wind instrument", "Played by blowing"]),
    ],
    "Programming": [
        ("python", ["Popular language", "Snake or script"]),
        ("variable", ["Stores data", "Can change"]),
        ("function", ["Reusable code block", "Has parameters"]),
        ("loop", ["Repeats code", "for/while"]),
        ("compiler", ["Translates code", "Used in C++"]),
    ],
    "Space": [
        ("planet", ["Orbits star", "Earth is one"]),
        ("satellite", ["Orbits Earth", "Used for signals"]),
        ("astronaut", ["Goes to space", "Wears a suit"]),
        ("galaxy", ["Huge group of stars", "Milky Way"]),
        ("comet", ["Has a tail", "Orbits sun"]),
    ]
}
