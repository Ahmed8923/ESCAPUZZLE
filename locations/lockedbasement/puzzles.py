

# puzzles.py

def build_puzzles():
    return {
        "pattern": {
            "name": "Number Pattern",
            "question": "3, 6, 7, 14, 15, ?",
            "answer": "30",
            "hint": "Try alternating operations."
        },

        "logic": {
            "name": "Logic Riddle",
            "question": (
                "I speak without a mouth and hear without ears.\n"
                "I have no body, but I come alive with wind.\n"
                "What am I?"
            ),
            "answer": "echo",
            "hint": "Think about sound."
        },

        "observation": {
            "name": "Observation Puzzle",
            "question": "1 = 3, 2 = 3, 3 = 5, 4 = 4, 5 = ?",
            "answer": "4",
            "hint": "Think about words, not numbers."
        }
    }