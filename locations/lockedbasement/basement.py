
from .areas import build_areas
from .puzzles import build_puzzles


# --- INPUT VALIDATION ---
def ask_int(prompt, min_value, max_value):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Please type a whole number.")
            continue

        if value < min_value or value > max_value:
            print(f"Please type a number from {min_value} to {max_value}.")
            continue

        return value

def show_areas(areas, state):
    area = areas[state["current_area"]]
    print("\n" + "=" * 40)
    print("Area:", state["current_area"])
    print(area["desc"])


    if area["items"]:
        print("Items here:", ", ".join(area["items"]))
        
    print("\nExits number:")
    for option, destination in area["exits"].items():
        print(f"{option}) {destination}")


def move_player(areas, state, choice):
    area = areas[state["current_area"]]

    if choice not in area["exits"]:
        print("Invalid exit.")
        return

    destination = area["exits"][choice]

    # Locked Door rule
    if destination == "Stairs" and "Keys" not in state["inventory"]:
        print("The door is locked. You need the keys.")
        return

    state["current_area"] = destination


def take_item(areas, state):
    area = areas[state["current_area"]]

    if not area["items"]:
        print("There is nothing to take.")
        return

    # --- CORRIDOR SPECIAL RULE ---
    if state["current_area"] == "Corridor":

        # If only 1 item left → cannot take it
        if len(area["items"]) == 1:
            print("You must leave at least one item here.")
            return

        # First visit rule (only one pick allowed initially)
        if not state.get("corridor_taken", False):
            print("You can only take ONE item from here initially.")
            state["corridor_taken"] = True

    print("\nItems available:")
    for i, item in enumerate(area["items"], 1):
        print(f"{i}) {item}")

    choice = input("Choose item number: ").strip()

    if not choice.isdigit():
        print("Invalid input.")
        return

    choice = int(choice)

    if choice < 1 or choice > len(area["items"]):
        print("Invalid choice.")
        return

    item = area["items"].pop(choice - 1)
    state["inventory"].append(item)

    print(f"You picked up: {item}")

def drop_item(areas, state):
    if not state["inventory"]:
        print("You have nothing to drop.")
        return

    print("\nYour inventory:")
    for i, item in enumerate(state["inventory"], 1):
        print(f"{i}) {item}")

    choice = input("Choose item to drop: ").strip()

    if not choice.isdigit():
        print("Invalid input.")
        return

    choice = int(choice)

    if choice < 1 or choice > len(state["inventory"]):
        print("Invalid choice.")
        return

    item = state["inventory"].pop(choice - 1)

    # Put item back into current area
    area = areas[state["current_area"]]
    area["items"].append(item)

    print(f"You dropped: {item}")

def show_inventory(state):
    print("\nInventory:")
    if not state["inventory"]:
        print("(empty)")
    else:
        for item in state["inventory"]:
            print("-", item)


def run_puzzle(puzzle):
    attempts = 3

    print("\nThis is not a simple puzzle...")
    print("You have 3 attempts.\n")

    while attempts > 0:
        print("\nPuzzle:", puzzle["name"])
        print(puzzle["question"])

        answer = input("Your answer: ").strip().lower()

        if answer == puzzle["answer"]:
            print("Correct!")
            return True
        else:
            attempts -= 1
            print("Wrong! Attempts left:", attempts)

            # Optional hint after first mistake
            if attempts == 2:
                print("Hint:", puzzle["hint"])

    return False



# basement.py

def locked_basement():

    areas = build_areas()
    puzzles = build_puzzles()

    state = {
        "current_area": "Corridor",
        "inventory": [],
        "corridor_taken": False
    }

    

    print("=== THE LOCKED BASEMENT ===")

    while True:

        if state["current_area"] == "North" and not state.get("north_unlocked"):

            print("\nIt's too dark to do anything here...")
            print("You must solve a puzzle to continue.")

            if "Torch" in state["inventory"]:
                print("Your torch lights the room. You feel more confident...")

            show_inventory(state)

            print("\nChoose a puzzle:")
            print("1) Number Pattern")
            print("2) Logic Riddle")
            print("3) Observation Puzzle")

            choice = input("Choose: ").strip()

            if choice == "1":
                success = run_puzzle(puzzles["pattern"])
            elif choice == "2":
                success = run_puzzle(puzzles["logic"])
            elif choice == "3":
                success = run_puzzle(puzzles["observation"])
            else:
                print("Invalid choice.")
                continue

            if success:
                print("\nThe darkness fades. You can now explore this area.")
                state["north_unlocked"] = True
            else:
                print("\nYou failed the challenge...")
                return False
            
            continue

        show_areas(areas, state)

        print("\nActions:")
        print("M) Move")        
        print("T) Take item")
        print("D) Drop item")
        print("I) Inventory")
        print("Q) Quit") 


       

        action = input("Choose an action: ").strip().upper()

        
        if action == "M":
            move_choice = input("Enter exit number: ").strip()
            move_player(areas, state, move_choice)

        elif action == "T":
            take_item(areas, state)
        
        elif action == "D":
            drop_item(areas, state)

        elif action == "I":
            show_inventory(state)

        elif action == "Q":
            print("Goodbye!")
            break


if __name__=="__main__":
    locked_basement()     
    
