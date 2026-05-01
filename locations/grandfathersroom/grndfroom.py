from locations.database import save_feedback

def grand_fathers_room():
    print("\n=== GRANDFATHER'S ROOM ===")

    response = input("Share your idea:\n")

    save_feedback("grandfather", response)

    print("Saved to database.")