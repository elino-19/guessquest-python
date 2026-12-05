
# GuessQuest | Python Word Guessing Game

## 📌 Project Overview

GuessQuest is an interactive desktop word guessing game developed using Python, CustomTkinter and JSON.

The application challenges players to identify words from randomly selected clues while tracking their scores, remaining attempts and leaderboard rankings.

Originally developed as a college programming project, the application was subsequently enhanced with AI assistance to improve its user interface, functionality and code quality.

## 🚀 Key Features

- Modern dark-mode graphical user interface
- Random selection of six questions from 24 available clues
- Three attempts per question
- Automatic score calculation
- Visual question progress bar
- Correct and incorrect answer feedback
- Persistent top-ten leaderboard
- Bubble sort ranking algorithm
- Player name and answer validation
- Keyboard support for submitting answers
- Replay functionality
- Built-in gameplay instructions

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application and game logic |
| CustomTkinter | Modern graphical user interface |
| JSON | Question and leaderboard data storage |
| Pathlib | File path management |
| Random | Random question selection |

## 🧠 Programming Concepts

- Object-oriented programming (OOP)
- Classes and objects
- Sorting algorithms
- Lists and dictionaries
- File handling
- Exception handling
- Input validation
- Event-driven programming
- Modular application design

## 🏗 Application Architecture

The application is organised into four main classes:

| Class | Responsibility |
|---|---|
| Player | Manages player information and scores |
| Game | Handles questions, answers, attempts and scoring |
| Leaderboard | Ranks players and manages persistent scores |
| App | Controls the graphical interface and application flow |

## 🎮 How to Play

1. Launch the application.
2. Select New Game.
3. Enter your player name.
4. Read the displayed clue and enter your answer.
5. Earn one point for each correct answer.
6. Complete all six questions or until your attempts run out.
7. View your final score and leaderboard ranking.


## 📸 Application Screenshots

### Welcome Screen

![Welcome Screen](screenshots/welcome.png)

### Gameplay

![Gameplay](screenshots/gameplay.png)

### Leaderboard

![Leaderboard](screenshots/leaderboard.png)

### Final Results

![Final Results](screenshots/results.png)


## 🔧 Installation and Setup

### Prerequisites

- Python 3
- pip package manager

### Clone the Repository

```bash
git clone https://github.com/elino-19/guessquest-python.git
cd guessquest-python
```

Alternatively, download the repository as a ZIP file and extract it.

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

## 📂 Project Structure

```text
guessquest-python/
├── main.py
├── items.json
├── leaderboard.json
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Data Storage

The application uses two JSON files:

- `items.json`: Stores the available words and their corresponding clues.
- `leaderboard.json`: Stores player names and scores between application sessions.

The leaderboard uses a manually implemented bubble sort algorithm to rank players by score and retain the top ten results.

## 🔮 Future Improvements

- Multiple difficulty levels
- Additional questions and categories
- Countdown timer
- Player performance statistics
- Automated unit testing
- Expanded accessibility options
- Standalone executable for Windows

## 👤 Author

**Elias Estifanos**

Artificial Intelligence student at King's College London.

- [LinkedIn](https://www.linkedin.com/in/elias-estifanos/)
- [GitHub](https://github.com/elino-19)
