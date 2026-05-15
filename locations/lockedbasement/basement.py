
from secrets import choice
from .areas import build_areas
from .challenges import build_puzzles, door_puzzle, run_puzzle, stairs_challenge, door2_puzzle, box_challenge
from .player import take_item, drop_item, show_inventory
from .movement import move_player
from .display import show_areas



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


# locked_basement loop...
def locked_basement():

    areas = build_areas()
    puzzles = build_puzzles()

    # 
    state = {
        "current_area": "Corridor",
        "inventory": [],
        "corridor_taken": False,
        "north_cleared": False,
        "lives": 5,
        "clue_found": False,
        "boxes_opened": {
            "wooden": False,
            "metal": False,
            "dusty": False
        },
        "door_unlocked": False,
    }

    print("=== THE LOCKED BASEMENT ===")

    while True:

        # --- North area ---
        if state["current_area"] == "North":

            # If player DOES NOT have torch then block with puzzle
            if "Torch" not in state["inventory"] and not state.get("north_cleared", False):

                print("\nIt's too dark to do anything here...")
                print("You must solve a puzzle to continue.")

                print("\nChoose a puzzle:")
                print("1) Pattern")
                print("2) Logic")
                print("3) Observation")

                choice = input("Choose: ").strip()

                if choice == "1":
                    success = run_puzzle(puzzles["pattern"], state)

                elif choice == "2":
                    success = run_puzzle(puzzles["logic"], state)

                elif choice == "3":
                    success = run_puzzle(puzzles["observation"], state)

                else:
                    print("Invalid choice.")
                    continue

                if not success:
                    print("\nYou failed the challenge...")
                    return False

                print("\nThe darkness fades... you can now move forward.")

                state["north_cleared"] = True

                continue

                # If player HAS torch allow to move next
            else:
                print("\nYour torch lights the hallway.")
                print("You can clearly see the path ahead.")

        # --- Boxes area ---
        if state["current_area"] == "Boxes":
            print("\nPress ENTER to open a box.")

            action = input().strip().upper()

            if action == "":
                if box_challenge(state) is False:
                    return False
                continue

        show_areas(areas, state)

        # --- First Door ---
        if state["current_area"] == "Door":

            if state.get("door_unlocked"):
                print("\nThe door is already unlocked.")

            else:
                action = input("\nPress ENTER to open the door or M to leave: ").strip().upper()

                if action == "":
                    result = door_puzzle(state)

                    if result:
                        print("\nThe door unlocks with a heavy click...")
                        state["door_unlocked"] = True  # If player go back to the other area and come back again they don't need to unlock again
                        state["current_area"] = "Stairs"

                    elif result is False:
                        return False

                    continue       
        # --- stairs ---
        if state["current_area"] == "Stairs" and not state.get("stairs_done"):
            if stairs_challenge(state):
                state["stairs_done"] = True
            else:
                return False
            continue

        # --- Final door ---
        if state["current_area"] == "Door2":
            input("Press ENTER to unlock...")

            if door2_puzzle(state):
                print("YOU ESCAPED!")
                return True
            else:
                return False

        # --- ACTIONS ---
        print("\nActions:")
        print("M) Move")
        print("T) Take item")
        print("D) Drop item")
        print("I) Inventory")
        print("Q) Quit")
        
        action = input("Choose: ").strip().upper()

        if action == "M":
            move_player(areas, state, input("Exit: "))
        elif action == "T":
            take_item(areas, state)
        elif action == "D":
            drop_item(areas, state)
        elif action == "I":
            show_inventory(state)
        elif action == "Q":
            return False