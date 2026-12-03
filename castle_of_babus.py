print("WELCOME TO THE CASTLE OF BABUS")
print("In a faraway land, there stands a castle like no other...")
print("It beckons brave souls to dare to probe into its secrets...")
print("The castle walls tell of a grim tale...")
print("...of when Babus the deceiver took prince Alphonse's life...")
print("...all for the unimaginable glory of the castle throne...")
print("...now belonging to THE CASTLE OF BABUS")


materials = {"copper fragment": 0,
             "smalted ore": 0,
             "wild dandaberry": 0,
             "dragon tooth": 0,
             "undead bone": 0,
             "dread eye": 0,
             "phoenix feather": 0,
             "spectral residue": 0,
             "angelic dust": 0
             }

player_info = {"name": "",
               "deck": ["novice blade", "fire spell", 
                        "lower heal", "rusted dagger", 
                        "crossbow"
                        ],
                "current room": "",
                "currency": 0
               }

player_info["name"] = "Theo"  # TEMP: skip typing while testing

common_cards = [
    "fire spell", "rusted dagger", 
    "crossbow", "frost spell", 
    "lower heal", "novice blade", 
    "soldier spear", "brute axe"
]

rare_cards = [
    "iron cleaver", "claymore", "lightning spell", 
    "greater heal", "dragon spear", "pristine bow"
]

epic_cards = [
    "decimation spell", "tornado spell", 
    "sword of luminity", "elf bow", 
    "spear of heaven"
]

legendary_cards = [
    "prince Alphonse", "tome of ages", 
    "the Deceiver", "princess Ludmilla"
]

print(player_info)

starting_cards = [
    {"name": "novice blade", "type": "sword", "damage": 6},
     {"name": "fire spell", "type": "scroll", "damage": 8},
     {"name": "lower heal", "type": "scroll", "heal": 5},
     {"name": "rusted dagger", "type": "dagger", "damage": 4},
     {"name": "crossbow", "type": "bow", "damage": 3}
]

for card in starting_cards:
    if card["name"] == "lower heal":
        print(f"{card["name"]} ({card["type"]}): heals {card["heal"]}")
    else:
        print(f"{card["name"]} ({card["type"]}): {card["damage"]} damage")

