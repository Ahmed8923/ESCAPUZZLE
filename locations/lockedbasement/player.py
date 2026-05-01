
# player.py is for player taking items and drop items look dor the items they have,

def take_item(areas, state):
    area = areas[state["current_area"]]

    if not area["items"]:
        print("There is nothing to take.")
        return

    if state["current_area"] == "Corridor":
        if len(area["items"]) == 1:
            print("You must leave at least one item here.")
            return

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
    areas[state["current_area"]]["items"].append(item)

    print(f"You dropped: {item}")


def show_inventory(state):
    print("\nInventory:")
    if not state["inventory"]:
        print("(empty)")
    else:
        for item in state["inventory"]:
            print("-", item)