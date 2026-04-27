



def build_areas():
    return {
        "Corridor": {
            "desc": "You find yourself in a tiny corridor. You see some light coming from the front.",
            "exits": {
                "front": "North"
            },
            "items": ["Torch", "Hammer"],
            "puzzle": None
        },

        "North": {
            "desc": "A narrow hallway with doors leading to storage and boxes.",
            "exits": {
                "storage": "Storage",
                "boxes": "Boxes",
                "back": "Corridor"
            },
            "items": [],
            "puzzle": None
        },

        "Storage": {
            "desc": "A small storage room full of dusty shelves.",
            "exits": {
                "north": "North",
                "boxes": "Boxes",
                "door": "Door"
            },
            "items": ["Screwdriver"],
            "puzzle": None
        },

        "Boxes": {
            "desc": "Several old boxes are stacked here.",
            "exits": {
                "storage": "Storage",
                "north": "North",
                "door": "Door"
            },
            "items": ["Keys", "Note"],
            "puzzle": None
        },

        "Door": {
            "desc": "A locked door leading to the basement stairs.",
            "exits": {
                "storage": "Storage",
                "boxes": "Boxes",
                "north": "North",
                "stairs": "Stairs"
            },
            "items": [],
            "puzzle": None
        },

        "Stairs": {
            "desc": "A dark staircase leading down.",
            "exits": {
                "up": "Door",
                "down": "Door2"
            },
            "items": [],
            "puzzle": None
        },

        "Door2": {
            "desc": "A heavy metal door blocks your path. A riddle is carved into it.",
            "exits": {
                "back": "Stairs"
            },
            "items": [],
            "puzzle": "riddle"
        }
    }