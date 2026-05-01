from locations.database import save_feedback

def midnight_library():
    print("\n=== THE MIDNIGHT LIBRARY ===")

    response = input("Share your idea:\n")

    save_feedback("library", response)

    print("Saved to database.")