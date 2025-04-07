# 1. starts the web server
# 2. handles user requests - guessing letters, getting hints
# 3. manages game using flask
# 4. renders html templates

# connects Flask, AI word generation, and game logic
import os
from flask import Flask, render_template, request, session, redirect, url_for
from game_logic import Hangman
from dotenv import load_dotenv
from ai_word import get_ai_generated_word, get_loser_phrase, get_winner_phrase

load_dotenv() # load environment variables from .env file

app = Flask('__name__') # initializes flask app
app.secret_key = os.getenv("SECRET_KEY")

print(app.secret_key)

@app.route("/", methods=["GET", "POST"])
def index():

    print(session)  # Debugging: See current session state

    # If no game is in session, initialize it
    print(session)
    if request.method == "GET":
        # if "word" not in session or "attempts" not in session:
        session["word"] = get_ai_generated_word()  # Get AI-generated word
        session["attempts"] = 6  # Start with 6 attempts
        session["game"] = Hangman(session["word"]).to_dict()
        print(f"New game started with word: {session['word']} and attempts: {session['attempts']}")

    # Retrieve game state from session
    game = Hangman(session["word"])
    game.__dict__.update(session["game"])
    message = ""

    print(f"Session state before POST: {session}")
    print(f"Attempts before guess: {session.get('attempts', 6)}")

    if request.method == "POST":
        letter = request.form.get("letter")

        if letter:
            message = game.guess(letter)

            # If incorrect guess, decrement attempts
            if letter not in session["word"]:
                session["attempts"] = max(0, session["attempts"] - 1)  # Prevent negative values
                print(f"Incorrect guess '{letter}', attempts remaining: {session['attempts']}")

        if "hint" in request.form:
            message = game.get_hint()

        # Update the game state in the session
        session["game"] = game.to_dict()

    # Check if the player has won (all letters are guessed correctly)
    if game.is_game_won():  # You can implement the logic in the `Hangman` class
        print("You won!")

        winner_message = get_winner_phrase(session["word"])
        print(f"Winner phrase from AI: {winner_message}")

        # Clear session data after win
        session.pop("word", None)
        session.pop("game", None)
        session.pop("attempts", None)

        # Render win page and pass word for display
        return render_template("win.html", word=game.word, message=winner_message)

    # Check if game is over
    if session["attempts"] == 0 or game.is_game_over():
        print("Game over! Resetting session...")

        # Use get_loser_phrase() to generate a funny message
        loser_message = get_loser_phrase(session["word"])
        print(f"Loser phrase from AI: {loser_message}")


        # Clear session data
        session.pop("word", None)
        session.pop("game", None)
        session.pop("attempts", None)

        return render_template("lose.html", word=game.word, message=loser_message)


    return render_template("index.html", word=game.get_display_word(), message=message, attempts=game.remaining_attempts) #attempts=session.get("attempts", 6))

if __name__ == "__main__":
    app.run(debug=True)



@app.route("/new_game", methods=["POST"])
def new_game():
    # Reset the game and attempts
    session["word"] = get_ai_generated_word()  # Generate a new word
    session["attempts"] = 6  # Set attempts back to 6
    session["game"] = Hangman(session["word"]).to_dict()  # Initialize new game object
    return redirect(url_for('index'))  # Redirect to the main game page



















# @app.route("/guess", methods=["POST"])
# def guess():





# @app.route("/hint")
# def hint():

