


# those puzzle only for north area.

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

# this is for build_puzzles to run
def run_puzzle(puzzle, state):

    print("\nThis is not a simple puzzle...")
    print("Be careful — wrong answers will cost lives.\n")

    while True:
        print("\nPuzzle:", puzzle["name"])
        print(puzzle["question"])

        answer = input("Your answer: ").strip().lower()

        if answer == puzzle["answer"]:
            print("Correct!")
            return True
        else:
            state["lives"] -= 1
            print("Wrong!")
            print(f"Lives left: {state['lives']}")

            # Show hint after first mistake (optional)
            if state["lives"] == 2:
                print("Hint:", puzzle["hint"])

            if state["lives"] <= 0:
                print("You have no lives left...")
                return False

# for box area.
def box_challenge(state):

    print("\nThere are three boxes:")
# If player open a box then next time it won't showed.
    if not state["boxes_opened"]["wooden"]:
        print("1) Wooden Box")
    if not state["boxes_opened"]["metal"]:
        print("2) Metal Box")
    if not state["boxes_opened"]["dusty"]:
        print("3) Dusty Box")

    choice = input("Choose a box: ").strip()

    # --- WOODEN BOX ---
    if choice == "1" and not state["boxes_opened"]["wooden"]:
        # without hammer player can't brack it to get note
        if "Hammer" not in state["inventory"]:
            print("You need a hammer to break this box.")
            return

        print("\nYou smash the wooden box...")
        print("Inside is a folded note.")

        print("1) Read note")
        print("2) Throw it away")

        decision = input("Choose: ").strip()

        if decision == "1":
            print("\nThe note says: 'Odd number'")
            state["clue_found"] = True
        elif decision == "2":
            print("You throw away the note.")
        else:
            print("Invalid choice.")

        state["boxes_opened"]["wooden"] = True

    # --- METAL BOX ---
    elif choice == "2" and not state["boxes_opened"]["metal"]:
        # need screwdeiver to open the box
        if "Screwdriver" not in state["inventory"]:
            print("The metal box is tightly screwed shut.")
            return

        print("\nYou open the metal box...")
        print("You found two keys: 276 and 253")

        state["inventory"].append("Key 276")
        state["inventory"].append("Key 253")

        state["boxes_opened"]["metal"] = True

    # --- DUSTY BOX ---
    elif choice == "3" and not state["boxes_opened"]["dusty"]:

        print("\nYou open the dusty box...")
        print("A trap triggers!")
        # It's trap, so player will lose a lives.
        state["lives"] -= 1
        print(f"Lives left: {state['lives']}")

        state["boxes_opened"]["dusty"] = True

        if state["lives"] <= 0:
            print("You have no lives left...")
            return False

    else:
        print("Invalid or already opened box.")

    return True


# this challenge for open the first door
def door_puzzle(state):


    print("\nYou stand before a locked door.")

    if "Key 276" not in state["inventory"] or "Key 253" not in state["inventory"]:
        print("You need a key to open the door.")
        return None


    print("\nWhich key will you use?")
    print("1) Key 276")
    print("2) Key 253")

    choice = input("Choose: ").strip()

    if choice == "2":
        print("\nThe key fits. The door unlocks!")

        state["inventory"].remove("Key 253")

        print("The key remains stuck in the lock...")

        return True
    
    elif choice == "1":
        state["lives"] -= 1
        print("\nWrong key! The lock resists...")
        print(f"Lives left: {state['lives']}")

        if state["lives"] <= 0:
            print("You have no lives left...")
            return False

        return None

    else:
        print("Invalid choice.")
        return None
    

# this challenge is for climbing stirs.
def stairs_challenge(state):

    correct_path = ["G", "G", "R", "G", "G"]
    step = 0

    print("\nYou begin climbing the stairs...")
    print("A line divides each step: Green (G) and Red (R).")
    print("Choose carefully...\n")

    while step < len(correct_path):

        print(f"Step {step + 1}:")
        print("Choose where to step:")
        print("G) Green side")
        print("R) Red side")

        choice = input("Your choice: ").strip().upper()

        if choice not in ["G", "R"]:
            print("Invalid input.")
            continue

        if choice == correct_path[step]:
            print("You step forward safely.\n")
            step += 1
        else:
            state["lives"] -= 1
            print("\nWrong step! You slip and fall back to the start...")
            print(f"Lives left: {state['lives']}")

            if state["lives"] <= 0:
                print("You have no lives left...")
                return False

            step = 0  # reset to beginning

    print("\nYou successfully climb the stairs and reach the top.")
    return True

# final challege for door2 to escape the room.
def door2_puzzle(state):

    if "Key 276" not in state["inventory"]:
        print("You need the remaining key to unlock this door.")
        return None

    print("\nYou insert Key 276 into the mechanism...")
    print("A keypad lights up.")

    print("\nA message appears:")
    print("'Combine both keys to find the code'")

    print("You must remember the second key...")

    while True:
        answer = input("Enter code: ").strip()

        if answer == "529":
            print("\nThe keypad flashes green. The door opens!")
            return True
        else:
            state["lives"] -= 1

            print("Wrong code!")
            print(f"Lives left: {state['lives']}")

            if state["lives"] <= 0:
                print("You have no lives left...")
                return False

