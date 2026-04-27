
from areas import build_areas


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
    print("Exits:", ", ".join(area["exits"].keys()))

def show_actions():

    print("\n--- ACTIONS ---")
    print("1) Move")
    print("2) Inventory")
    print("3) Puzzle")
    print("4) Quit")




# basement.py

def locked_basement():
    areas = build_areas()
    
    state = {
        "current_area": "Corridor",
        "inventory": [],
        "puzzles": {},
    }

    while True:
        show_areas(areas, state)
        show_actions()
        choice = ask_int("Choose: ", 1, 4)

        if choice == 1:
            exits = areas[state["current_area"]]["exits"]
            directions = list(exit.keys())

            for i, direction in enumerate(directions, start=1):
                print(f"{1}) {direction} -> {exits[direction]}")

                exit_choice = ask_int("Exit: ", 1, len(directions))
                direction = directions[exit_choice - 1]
                state["current_area"] = exits[direction]

        elif choice == 2:
            print("\nInventory:")
            if not state["inventory"]:
                print("(Nothing you have at the moment)")
            else:
                print(",".join(state["inventory"]))

        elif choice == 3:
            area = areas[state["current_area"]]
            puzzle_name = area.get("puzzle")

            if puzzle_name is None:
                print("No puzzle in this area.")

        elif choice == 4:
            print("Goodbye!!!")
            break

if __name__=="__main__":
    locked_basement()     
    
