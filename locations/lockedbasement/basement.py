
from .areas import build_areas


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

    item = area["items"].pop(0)
    state["inventory"].append(item)
    print(f"You picked up: {item}")




def show_inventory(state):
    print("\nInventory:")
    if not state["inventory"]:
        print("(empty)")
    else:
        for item in state["inventory"]:
            print("-", item)


def solve_riddle():
    print("\nRIDDLE:")
    print("What has keys but can't open locks?")
    answer = input("Your answer: ").strip().lower()

    return answer == "keyboard"



# basement.py

def locked_basement():

    areas = build_areas()

    state = {
        "current_area": "Corridor",
        "inventory": []
    }

    print("=== THE LOCKED BASEMENT ===")

    while True:
        show_areas(areas, state)

        print("\nActions:")
        print("M) Move")        
        print("T) Take item")
        print("I) Inventory")
        print("Q) Quit")

        action = input("Choose an action: ").strip().upper()

        
        if action == "M":
            move_choice = input("Enter exit number: ").strip()
            move_player(areas, state, move_choice)

        elif action == "T":
            take_item(areas, state)

        elif action == "I":
            show_inventory(state)

        elif action == "Q":
            print("Goodbye!")
            break


#        if state["current_area"] == "Boxes":
 #           print("There is Three boxes, open the boxes to find the key")
   #         print("\nBoxes:")
   #         print("1) Wooden Box")
   #         print("2) Metal Box")
   #         print("3) Dusty Box")



        # Final puzzle
 #       if state["current_area"] == "Door2":
   #         if solve_riddle():
  #              print("The door unlocks. You escaped the basement!")
   #             break
   #         else:
   #             print("Wrong answer. Try again.")

if __name__=="__main__":
    locked_basement()     
    
