def play_card(card, player, enemy):
    if "heal" in card:
        player["hp"] = min(player["max_hp"], player["hp"] + card["heal"])
    else:
        enemy["hp"] = max(0, enemy["hp"] - card["damage"])


def enemy_attack(enemy, player):
    player["hp"] = max(0, player["hp"] - enemy["damage"])
        

def print_intro():
    for line in intro_lines:
        print(line)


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
    {"name": "novice blade", "type": "sword", "damage": 6},
    {"name": "fire spell", "type": "scroll", "damage": 8}, 
    {"name": "lower heal", "type": "scroll", "heal": 5}, 
    {"name": "rusted dagger", "type": "dagger", "damage": 4}, 
    {"name": "crossbow", "type": "bow", "damage": 3}
]

player = {
    "name": "", 
    "hp": 10,
    "max_hp": 20, 
    "deck": starting_cards, 
    "current room": "", 
    "currency": 0
}

player["name"] = "Theo"  # TEMP: skip typing while testing
print(player)

enemies = [
    {"name": "skeleton", "hp": 30, "damage": 7}, 
    {"name": "bat", "hp": 14, "damage": 6},
    {"name": "spider", "hp": 13, "damage": 5}
]

print_intro()

target = enemies[0]

for card in player["deck"]:
    play_card(card, player, target)
    print(f"player hp: {player["hp"]}, enemy hp after player's attack: {target["hp"]} after using {card["name"]}")

for enemy in enemies:
    enemy_attack(enemy, player)
    print(f"{enemy["name"]} damage: {enemy["damage"]}, player hp: {player["hp"]}")