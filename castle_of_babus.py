def print_intro():
    for line in intro_lines:
        print(line)


def play_card(card, player, enemy):
    if "heal" in card:
        player["hp"] = min(player["max_hp"], player["hp"] + card["heal"])
    else:
        enemy["hp"] = max(0, enemy["hp"] - card["damage"])


def enemy_attack(enemy, player):
    player["hp"] = max(0, player["hp"] - enemy["damage"])
  

def battle(player, enemy):
    while player["hp"] > 0 and enemy["hp"] > 0:
        print(f"YOU: {player["hp"]} HP, ENEMY: {enemy["hp"]} HP")
        print("AVAILABLE CARDS")

        for number, card in enumerate(player["deck"], start=1):
            print(number, card["name"])

        print("--YOUR TURN--")
        choice = int(input("CHOOSE A CARD TO PLAY: ")) - 1
        card = player["deck"][choice]
        print(f"YOU CHOSE: {card['name']}")
        play_card(card, player, enemy)
        print(f"YOUR TURN RESULTS: your hp {player['hp']}, enemy hp {enemy['hp']}")

        if enemy["hp"] > 0:
            print("--ENEMY TURN--")
            enemy_attack(enemy, player)
            print(f"ENEMY TURN RESULT: your hp {player['hp']}, enemy hp {enemy['hp']}")

    if enemy["hp"] == 0:
        print("YOU WON")
    else:
        print("YOU DIED")


intro_lines = [
    "WELCOME TO THE CASTLE OF BABUS", 
    "In a faraway land, there stands a castle like no other...", 
    "It beckons brave souls to dare to probe into its secrets...", 
    "The castle walls tell of a grim tale...", 
    "...of when Babus the deceiver took prince Alphonse's life...", 
    "...all for the unimaginable glory of the castle throne...", 
    "...now belonging to THE CASTLE OF BABUS"
]

materials = {
    "copper fragment": 0, 
    "smalted ore": 0, 
    "wild dandaberry": 0, 
    "dragon tooth": 0, 
    "undead bone": 0, 
    "dread eye": 0, 
    "phoenix feather": 0, 
    "spectral residue": 0, 
    "angelic dust": 0
}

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

starting_cards = [
    {"name": "novice blade", "type": "sword", "damage": 7},
    {"name": "fire spell", "type": "scroll", "damage": 8}, 
    {"name": "lower heal", "type": "scroll", "heal": 9}, 
    {"name": "rusted dagger", "type": "dagger", "damage": 7}, 
    {"name": "crossbow", "type": "bow", "damage": 6}
]

player = {
    "name": "", 
    "hp": 20,
    "max_hp": 20, 
    "deck": starting_cards, 
    "current room": "", 
    "currency": 0
}

player["name"] = "Theo"  # TEMP: skip typing while testing

enemies = [
    {"name": "skeleton", "hp": 15, "damage": 8}, 
    {"name": "bat", "hp": 8, "damage": 5},
    {"name": "spider", "hp": 6, "damage": 4}
]

print_intro()
print("----------------------------------------")
target = enemies[0]

battle(player, enemies[0])
print(f"RESULTS: {player["name"]}: {player["hp"]}/{player["max_hp"]} HP | enemy: {target["hp"]} HP")