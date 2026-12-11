# Python Tic-Tac-Toe Game

A simple two-player Tic-Tac-Toe game developed using Python and Tkinter. This project provides an interactive graphical interface where two players take turns marking X and O on a 3×3 game board.

The application automatically detects winning combinations and draws, and allows players to restart the game without reopening the application.

## Features

- **Two-Player Gameplay:** Supports two players, X and O, taking alternate turns.
- **Interactive Game Board:** Provides a 3×3 graphical game board using Tkinter.
- **Winner Detection:** Automatically identifies the winning player by checking all eight possible winning combinations.
- **Draw Detection:** Detects when the board is full and no player has won.
- **Move Validation:** Prevents players from selecting an already occupied cell.
- **Game Over Handling:** Prevents further moves after a player wins or the game ends in a draw.
- **Restart Functionality:** Allows players to reset the board and start a new game without restarting the application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical User Interface (GUI) |
| Pytest | Automated testing of game logic |
| Git | Version control |
| GitHub | Source code hosting |

## Project Structure

```text
Python-TicTacToe-Game/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── game_logic.py
│
├── tests/
│   └── test_game_logic.py
│
├── .gitignore
├── README.md
└── LICENSE
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Adwaidh-G/Python-TicTacToe-Game.git
```

### 2. Navigate to the Project Directory

```bash
cd Python-TicTacToe-Game
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

Install pytest for running the automated tests:

```bash
python -m pip install pytest
```

Tkinter is included with many standard Python installations. If it is unavailable, install the appropriate Tkinter package for your operating system and Python distribution.

## How to Run the Application

From the project root directory, execute:

```bash
python -m src.main
```

The Tic-Tac-Toe game window will open, allowing two players to start playing.

## Running Tests

This project uses Pytest to test the game logic independently of the graphical interface.

Run the following command from the project root directory:

```bash
python -m pytest
```

The test suite checks:

- X winning conditions.
- O winning conditions.
- Situations where no winner exists.
- Draw detection.
- Non-draw board conditions.
- Empty board conditions.

## Game Rules

1. The game is played between two players: X and O.
2. Player X takes the first turn.
3. Players alternate turns by selecting an empty cell.
4. A player wins by placing three identical marks in a horizontal, vertical, or diagonal line.
5. If all nine cells are occupied without a winner, the game ends in a draw.
6. Players can use the Restart button to begin a new game.

## Future Improvements

The following features could be considered for future versions:

- Highlighting the winning combination.
- Adding a single-player mode with computer-controlled moves.
- Implementing a score-tracking system.
- Improving the graphical interface.

## Author

Developed as a Python learning project to practise programming fundamentals, GUI development, game logic, automated testing, and version control.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
