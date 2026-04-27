



def build_areas():
    return {
        "Corridor": {
            "desc": "You find yourself in a tiny corridor. You see some light coming from the front.",
            "exits": {
                "1": "North"
            },
            "items": ["Torch", "Hammer"],
            "puzzle": None
        },

        "North": {
            "desc": "A narrow hallway with doors leading to storage and boxes.",
            "exits": {
                "1": "Storage",
                "2": "Boxes",
                "3": "Corridor"
            },
            "items": [],
            "puzzle": None
        },

        "Storage": {
            "desc": "A small storage room full of dusty shelves.",
            "exits": {
                "1": "North",
                "2": "Boxes",
                "3": "Door"
            },
            "items": ["Screwdriver"],
            "puzzle": None
        },

        "Boxes": {
            "desc": "Several old boxes are stacked here.",
            "exits": {
                "1": "Storage",
                "2": "North",
                "3": "Door"
            },
            "items": ["Keys", "Note"],
            "puzzle": None
        },

        "Door": {
            "desc": "A locked door leading to the basement stairs.",
            "exits": {
                "1": "Storage",
                "2": "Boxes",
                "3": "North",
                "4": "Stairs"
            },
            "items": [],
            "puzzle": None
        },

        "Stairs": {
            "desc": "A dark staircase leading down.",
            "exits": {
                "1": "Door",
                "2": "Door2"
            },
            "items": [],
            "puzzle": None
        },

        "Door2": {
            "desc": "A heavy metal door blocks your path. A riddle is carved into it.",
            "exits": {
                "1": "Stairs"
            },
            "items": [],
            "puzzle": "riddle"
        }
    }