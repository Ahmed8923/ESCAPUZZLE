from .lockedbasement.basement import locked_basement
from .midnightlibrary.library import midnight_library
from .grandfathersroom.grndfroom import grand_fathers_room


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


def choose_location():
    while True:
        print("\n--- CHOOSE YOUR LOCATION ---")
        print("1) The Locked Basement")
        print("\nCooming Soon....")
        print("2) The Midnight Library")
        print("3) Grandfather's Room")
        print("")
        print("4) Back to the Main Menu")

        choice = ask_int("Choose: ", 1, 4)

        if choice == 1:
            result = locked_basement()
            return result

        elif choice == 2:
            result = midnight_library()
            return result

        elif choice == 3:
            result = grand_fathers_room()
            return result

        elif choice == 4:
            return None