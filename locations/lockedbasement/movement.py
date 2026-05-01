

# movement.py 

def move_player(areas, state, choice):
    area = areas[state["current_area"]]

    if choice not in area["exits"]:
        print("Invalid exit.")
        return

    destination = area["exits"][choice]

    if destination == "Stairs" and not state.get("door_unlocked"):
        print("The door is locked.")
        return

    state["current_area"] = destination