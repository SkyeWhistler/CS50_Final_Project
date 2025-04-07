# AI word generation
# generate words using OpenAI’s API dynamically.
from google import genai


# import openai


# import random

# def get_ai_generated_word():
#     # Example logic to generate an AI word (replace this with your actual AI logic)
#     words = ["apple", "banana", "cherry"]
#     return random.choice(words)
import os
def get_ai_generated_word():
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=GEMINI_API_KEY)
    print(GEMINI_API_KEY)

    response = client.models.generate_content(
        model="gemini-2.0-flash", contents="return 1 randomly generated word between 4 and 10 letters long, never answer with anything else, I only require the 1 word."
    )
    return response.text


def get_loser_phrase(word):
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    if not GEMINI_API_KEY:
        print("ERROR: GEMINI_API_KEY is missing!")
        return f"Oh no! You lost! Better luck next time!"  # Fallback message

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"Create a single, creative 'Game Over' message for a Hangman game. The message should include the word the player was supposed to guess, represented as {word}. The tone should be playful, dramatic, and or humerous. Make it engaging, concise, and fun, with a bit of personality."
    try:
        response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        return response.text if response else "Game Over! You lost!"

    except Exception as e:
        print(f"Error generating AI response: {e}")
        return "Game Over! But don’t worry, you can try again!"

def get_winner_phrase(word):
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    if not GEMINI_API_KEY:
        print("ERROR: GEMINI_API_KEY is missing!")
        return f"Well done! You Won! Who knew you were so smart!"  # Fallback message

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"Create a single, creative 'Congratualtions' message for a Hangman game. The message should include the word the player was supposed to guess, represented as {word}. The tone should dramatic, humerous, and dark. Make it engaging, concise, and fun, with a bit of personality."
    try:
        response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        return response.text if response else "Congratulations! You Won!"

    except Exception as e:
        print(f"Error generating AI response: {e}")
        return "Congrats!"






if __name__ == "__main__":
    print(get_ai_generated_word())
