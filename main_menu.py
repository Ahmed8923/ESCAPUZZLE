from locations.locations import choose_location
from locations.database import create_db

create_db()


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


# --- TITLE ---
def show_title():
    print("====================")
    print("     ESCAPUZZLE     ")
    print("====================")


# --- INTRO STORY ---
def show_intro():
    print("\nEverything is dark...")
    input("...")

    print("\nYou feel dizzy, like you’ve just woken up from a deep sleep.")
    print("You don’t remember how you got here.")
    input("...")

    print("\nAs your vision clears, you realise you are in a strange room.")
    print("The walls are cold. The air is silent.")
    input("...")

    print("\nIn front of you, three flags hang on the wall.")
    print("Each one has a different name written on it:")

    print("\n• The Locked Basement")
    print("• The Midnight Library")
    print("• Grand Father's Room")

    input("...")

    print("\nA voice echoes around you:")
    print("'Choose your path... and begin your escape.'")

    print("\nYou are trapped in a puzzle world.")
    print("Your journey begins now.\n")


# --- TUTORIAL ---
def show_tutorial():
    print("\n--- TUTORIAL ---")
    print("• Enter numbers to choose options")
    print("• Explore rooms and collect items")
    print("• Solve puzzles to progress")
    print("• You may have limited lives—be careful!\n")


# --- LOCATIONS INFO ---
def show_locations_info():
    print("\n--- LOCATIONS ---")
    print("1. The Locked Basement")
    print("\nCooming Soon....")
    print("2. The Midnight Library")
    print("3. Grand Father's Room")
    print("\nChoose locations after starting the game.\n")


# --- MAIN MENU ---
def show_menu():
    print("\n--- MAIN MENU ---")
    print("1) Start Game")
    print("2) Tutorial")
    print("3) Locations")
    print("4) Quit")


# --- START GAME ---
def start_game():
    print("\nStarting game...\n")
    input("Press Enter to begin...")

    show_intro()

    result = choose_location()

    if result is True:
        print("\nYou completed the location!")
    elif result is False:
        print("\nGame Over.")
    else:
        print("\nReturning to main menu...")


# --- MAIN LOOP ---
def main():
    while True:
        show_title()
        show_menu()

        choice = ask_int("Choose: ", 1, 4)

        if choice == 1:
            start_game()

        elif choice == 2:
            show_tutorial()
            input("Press Enter to return to menu...")

        elif choice == 3:
            show_locations_info()
            input("Press Enter to return to menu...")

        elif choice == 4:
            print("Goodbye")
            break


# --- RUN PROGRAM ---
if __name__ == "__main__":
    main()