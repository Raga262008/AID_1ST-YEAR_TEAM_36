import tkinter as tk
from tkinter import messagebox
import random

# Dictionary of words and their corresponding hints
WORD_HINTS = {
    "python": "A popular programming language.",
    "banana": "A yellow fruit.",
    "guitar": "A musical instrument with strings.",
    "elephant": "The largest land animal.",
    "notebook": "Used for taking notes.",
    "hangman": "A classic word guessing game.",
    "computer": "Used for coding and internet browsing.",
    "developer": "A person who writes software.",
    "coffee": "A popular caffeinated beverage.",
    "mountain": "A large natural elevation of the earth's surface."
}

MAX_ATTEMPTS = 6

class GuessWordGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Guess the Word Game")

        # Select a random word and hint
        self.secret, self.hint = random.choice(list(WORD_HINTS.items()))
        self.guessed_letters = set()
        self.wrong_guesses = set()
        self.attempts_left = MAX_ATTEMPTS

        self.title_label = tk.Label(root, text="Guess the Word!", font=("Arial", 18, "bold"))
        self.title_label.pack(pady=10)

        self.hint_label = tk.Label(root, text=f"Hint: {self.hint}", font=("Arial", 12, "italic"))
        self.hint_label.pack(pady=5)

        self.word_label = tk.Label(root, text=self.display_progress(), font=("Arial", 24))
        self.word_label.pack(pady=20)

        self.info_label = tk.Label(root, text=f"Attempts left: {self.attempts_left}", font=("Arial", 12))
        self.info_label.pack()

        self.entry = tk.Entry(root, font=("Arial", 14), justify="center")
        self.entry.pack(pady=10)
        self.entry.focus()

        self.guess_button = tk.Button(root, text="Guess", font=("Arial", 12), command=self.make_guess)
        self.guess_button.pack()

        self.guessed_label = tk.Label(root, text="Guessed: (none)", font=("Arial", 12))
        self.guessed_label.pack(pady=10)

        self.reset_button = tk.Button(root, text="Restart Game", font=("Arial", 12), command=self.reset_game)
        self.reset_button.pack(pady=10)

    def display_progress(self):
        return " ".join(c if c in self.guessed_letters else "_" for c in self.secret)

    def make_guess(self):
        guess = self.entry.get().strip().lower()
        self.entry.delete(0, tk.END)

        if not guess:
            return

        if len(guess) > 1:
            # User guessed the whole word
            if guess == self.secret:
                self.end_game(True)
            else:
                self.attempts_left -= 1
                self.update_labels()
                if self.attempts_left <= 0:
                    self.end_game(False)
            return

        if not guess.isalpha() or len(guess) != 1:
            messagebox.showinfo("Invalid", "Please enter a single letter.")
            return

        if guess in self.guessed_letters or guess in self.wrong_guesses:
            messagebox.showinfo("Already guessed", f"You already guessed '{guess}'.")
            return

        if guess in self.secret:
            self.guessed_letters.add(guess)
            self.word_label.config(text=self.display_progress())

            if all(c in self.guessed_letters for c in set(self.secret)):
                self.end_game(True)
        else:
            self.wrong_guesses.add(guess)
            self.attempts_left -= 1
            if self.attempts_left <= 0:
                self.end_game(False)

        self.update_labels()

    def update_labels(self):
        guessed = ", ".join(sorted(self.guessed_letters | self.wrong_guesses)) or "(none)"
        self.guessed_label.config(text=f"Guessed: {guessed}")
        self.info_label.config(text=f"Attempts left: {self.attempts_left}")

    def end_game(self, win):
        if win:
            messagebox.showinfo("You Win!", f"Great job! The word was '{self.secret}'.")
        else:
            messagebox.showinfo("Game Over", f"Out of attempts! The word was '{self.secret}'.")
        self.guess_button.config(state="disabled")
        self.entry.config(state="disabled")

    def reset_game(self):
        self.secret, self.hint = random.choice(list(WORD_HINTS.items()))
        self.guessed_letters.clear()
        self.wrong_guesses.clear()
        self.attempts_left = MAX_ATTEMPTS

        self.word_label.config(text=self.display_progress())
        self.info_label.config(text=f"Attempts left: {self.attempts_left}")
        self.guessed_label.config(text="Guessed: (none)")
        self.hint_label.config(text=f"Hint: {self.hint}")
        self.guess_button.config(state="normal")
        self.entry.config(state="normal")
        self.entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    game = GuessWordGame(root)
    root.mainloop()
