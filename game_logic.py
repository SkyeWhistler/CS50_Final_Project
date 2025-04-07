import random

class Hangman:
    def __init__(self, word):
        """Initialize the Hangman game with a given word."""
        self.word = word.strip().lower()  # Ensure word is in lowercase
        self.guessed_letters = []  # Track guessed letters using a list
        self.remaining_attempts = 6  # Standard hangman rules
        self.hints_used = 0  # Track how many hints are used
        self.max_hints = 2  # Limit number of hints

    def guess(self, letter):
        """Process the player's guessed letter."""
        letter = letter.lower()

        if letter in self.guessed_letters:
            return f"You already guessed '{letter}'. Try a different letter."

        self.guessed_letters.append(letter)  # Store guess in a list

        if letter not in self.word:
            self.remaining_attempts -= 1
            return f"'{letter}' is incorrect! Attempts left: {self.remaining_attempts}"

        if self.is_won():
            return f"Congratulations! You guessed the word: {self.word}"

        return f"'{letter}' is correct! Keep going."

    def get_display_word(self):
        """Return the word with guessed letters revealed and others as underscores."""
        if self.is_won():  # If the player has won, display the full word
            return self.word
        display_word = " ".join(letter if letter in self.guessed_letters else "_" for letter in self.word
        ).strip() # strip extra spaces at the end

        print(f"DEBUG: get_display_word() -> '{display_word}'")
        return display_word

    def is_won(self):
        """Check if the player has won by guessing all letters."""
        return all(letter in self.guessed_letters for letter in self.word)

    def is_lost(self):
        """Check if the player has lost all attempts."""
        return self.remaining_attempts <= 0

    def get_hint(self):
        """Provide a hint by revealing one letter."""
        if self.hints_used >= self.max_hints:
            return "No more hints available."

        # Logic for providing a hint
        remaining_letters = [letter for letter in self.word if letter not in self.guessed_letters]
        if remaining_letters:
            hint_letter = random.choice(remaining_letters)
            self.guessed_letters.append(hint_letter)
            self.hints_used += 1
            return f"Hint: The letter '{hint_letter}' is in the word."

    def is_game_over(self):
        return self.remaining_attempts <= 0 or all(letter in self.guessed_letters for letter in self.word)

    def is_game_won(self):
        return all(letter in self.guessed_letters for letter in self.word)

    def to_dict(self):
        """Convert the game state to a dictionary for session storage."""
        return {
            "word": self.word,
            "guessed_letters": self.guessed_letters,  # Using list instead of set
            "remaining_attempts": self.remaining_attempts,
            "hints_used": self.hints_used
        }

    @classmethod
    def from_dict(cls, data):
        """Recreate a Hangman game object from a saved dictionary."""
        game = cls(data["word"])
        game.guessed_letters = data["guessed_letters"][:]  # Ensure it's a copy of the list
        game.remaining_attempts = data["remaining_attempts"]
        game.hints_used = data["hints_used"]
        return game















