

# display.py is to show player's current area

def show_areas(areas, state):
    area = areas[state["current_area"]]

    print("\n" + "=" * 40)
    print("Area:", state["current_area"])
    print(area["desc"])

    if area["items"]:
        print("Items here:", ", ".join(area["items"]))

    print("\nExits:")
    for option, destination in area["exits"].items():
        print(f"{option}) {destination}")

    if state["current_area"] == "Door":
        print("\nPress ENTER to try unlocking the door.")