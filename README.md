# Week 2: Quiz Game with Python

## 1. Project Overview
A terminal-based multiple-choice quiz game built with Python 3.10+ using Object-Oriented Programming (`Quiz` and `QuizGame` classes) and persistent JSON storage.

## 2. Quiz Topic & Reason
* **Topic:** Python & Git Fundamentals
* **Reason:** I chose this topic to reinforce the core programming concepts and version control commands learned during Week 1 and Week 2 of the training program.

## 3. How to Run
1. Make sure Python 3.10 or higher is installed (`python --version`).
2. Navigate to the project folder and run:
   ```bash
   python main.py
   ```

## 4. Feature List
1. **Play Quiz(Random Order & Question Count):** Choose how many questions to play, answer randomized multiple-choice questions one by one with instant feedback, and receive a final score calculation.
2. **Add Quiz:** Create and save new 4-choice questions directly from the terminal.
3. **Quiz List:** View all saved questions along with their choices and correct answers.
4. **Check Score:** View your highest recorded score across sessions.
5. **Persistent Storage & Error Handling:** Automatically saves progress to `state.json` (UTF-8), validates numeric/text inputs, handles `Ctrl+C` safely, and restores default quizzes if `state.json` is missing or corrupted.
6. **Delete Quiz** Remove specific saved questions from the quiz list directly via the terminal.
7.  

## 5. File Structure
```text
week2-quiz-game/
├── .gitignore
├── README.md
├── main.py
└── state.json
```

## 6. Data File Description (`state.json`)
* **Path:** `./state.json` (project root directory)
* **Role:** Stores all quiz questions and the player's highest score in UTF-8 encoded JSON format so data persists after closing the program.

**Structure Example:**
```json
{
  "quizzes": [
    {
      "question": "Who created the Python programming language?",
      "choices": [
        "Guido van Rossum",
        "Linus Torvalds",
        "James Gosling",
        "Bjarne Stroustrup"
      ],
      "answer": 1
    }
  ],
  "best_score": 5
}
```