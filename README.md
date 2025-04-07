# Executioners Riddle
Video link: https://youtu.be/FxjFZUxdWAw

# Hangman Game with Integrated AI

Welcome to the Hangman Game with Integrated AI an enhanced version of the classic hangman game, created as my final project for CS50. This version incorporates Gemini 2.0 to dynamically generate new words and create darkthemed catch phrases for both wins and losses. These features make the game more engaging and unpredictable while adding a modern twist to a classic game.

## Project Overview

This project combines traditional hangman mechanics with modern AI features:
- **Dynamic Word Generation:** Instead of using a fixed word list, the AI generates a new word every game, ensuring that no two sessions are the same.
- **Thematic Catch Phrases:** After a win or loss, the AI generates dark, witty catch phrases that enhance the atmosphere of the game.

These elements combine to create an immersive and challenging experience that encourages replayability.

## File Structure

The project is organised into the following components:

### Static Files
- **`static/hangman.js`:** Manages the client side game interactions, including capturing user inputs and updating the game display.
- **`static/styles.css`:** Contains all CSS rules for the game's layout, colors, and typography, giving it a dark, modern look.

### Template Files
- **`templates/base.html`:** The base HTML template that includes common elements like headers and footers.
- **`templates/index.html`:** The main page where players start the game, featuring the hangman graphic and input fields.
- **`templates/hint.html`:** Provides subtle clues to help players without giving away the word.
- **`templates/win.html`:** Displayed when the player wins, with an AI generated catch phrase.
- **`templates/lose.html`:** Displayed when the player loses, featuring a dark, humerous catch phrase from the AI.

All html files have jinja templating. This ensures everything is clean and modular, seperating the logic from the layout.

### Python Modules
- **`app.py`:** The main Python file that runs the Flask application, setting up routes for the different game states (home, hint, win, lose).
- **`ai_word.py`:** The AI component responsible for generating dynamic words.
- **`game_logic.py`:** Contains the core game mechanics, including validating guesses and determining if the game is won or lost.
- **`requirements.txt`:** Lists the necessary Python libraries for the project.

## Design Choices

### Modular Architecture

The project follows a modular architecture, with each module focusing on a specific task (e.g. game logic, AI generation, UI). This makes the code easier to maintain, scale, and debug. For example, updates to AI word generation can be made without affecting the core game mechanics.

### AI Integration

At the heart of this project is Gemini 2.0, an AI model used to enhance both gameplay content and narrative themes. Here's how it contributes:
- **`Dynamic Word Generation`:**
Every time a new game starts, Gemini 2.0 is prompted (via ai_word.py) to generate a unique word. This replaces traditional, static word lists with an endless variety of vocabulary, keeping each session fresh.

Prompts are structured to encourage moderately challenging but guessable words, fitting within the hangman difficulty range.

- **`Thematic Catch Phrase Creation`:**
Upon win or loss, Gemini 2.0 is called to generate a dark themed, often poetic or eerie catch phrase. These phrases are displayed on win.html and lose.html respectively, contributing to the game’s dark atmosphere.
Prompts are carefully crafted to maintain tone consistency dark, humerous, but slightly ominous.

- **`API Interaction`:**
The backend (via app.py) sends requests to Gemini 2.0 using the requests library. AI responses are parsed and seamlessly integrated into the game’s frontend, ensuring fast and fluid experiences for the player.

This integration demonstrates how generative AI can be integrated not only for data (like a new word) but mood and tone, helping to create a more immersive player experience, hopefully improve replayability.

### User Interface and Experience

The interface is designed to be simple and intuitive, providing a seamless gameplay experience. The layout and styling are centralized, ensuring a consistent look across all pages no matter the outcome of the gameplay.


## Reflections and Future Directions

While developing this project, I had to balance AI complexity with game simplicity. The goal was to enhance gameplay without sacrificing usability or performance. Future improvements could include:
- **Advanced AI Techniques:** Implementing machine learning models to refine word and catch phrase generation.
- **Graphical Upgrades:** Adding more detailed graphics, animations and sounds to improve the visual experience.
- **User Feedback:** Incorporating user feedback to make the game more interactive and enjoyable.
- **Multiplayer:** Implementing the option for single or multiplayer. Allowing players the option to interact and compete in a social setting with friends or an additional AI integration to compete against with varying diffculties.

This project demonstrates how AI can be integrated into a classic game to create a fresh, engaging experience. Thank you for reviewing this project your feedback is welcome as I continue to improve it.


