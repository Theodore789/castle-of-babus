import random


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


def choose_room():
    options = random.sample(rooms, 2)
    print(f"AVAILABLE PATHS:")
    for number, room in enumerate(options, start=1):
        print(f"{number}. {room}")
    choice = int(input("CHOOSE YOUR PATH: ")) - 1
    room = options[choice]
    print(f"YOU HAVE CHOSEN TO ENTER THE {room.upper()}")
    return room


def battle(player, enemy):
    hand = player["deck"].copy()
    print("START OF BATTLE")
    while player["hp"] > 0 and enemy["hp"] > 0:
        print(f"YOU: {player['hp']} HP, {enemy["name"]}: {enemy['hp']} HP")
        print("AVAILABLE CARDS")
        if not hand: hand = player["deck"].copy()
        for number, card in enumerate(hand, start=1):
            if "heal" in card:
                print(f"{number}. {card['name']}: heals for {card['heal']}")
            else:
                print(f"{number}. {card['name']}: deals {card['damage']} damage")

        choice = int(input("CHOOSE A CARD TO PLAY: ")) - 1
        while choice < 0 or choice >= len(hand):
            print("YOU DONT HAVE THAT CARD")
            choice = int(input("CHOOSE A CARD FROM YOUR HAND: ")) - 1
        card = hand.pop(choice)

        print("------------------------------")
        print("--YOUR TURN--")
        print(f"YOU CHOSE: {card['name']}")
        play_card(card, player, enemy)
        if "heal" in card:
            print(f"RESTORED {card['heal']} HP")
        else:
            print(f"{card['damage']} DAMAGE DEALT")
        print(f"YOUR TURN RESULTS: YOU: {player['hp']} HP, ENEMY: {enemy['hp']} HP")

        if enemy["hp"] > 0:
            print("------------------------------")
            print("--ENEMY TURN--")
            enemy_attack(enemy, player)
            print(f"{enemy['damage']} DAMAGE TAKEN")
            print(f"ENEMY TURN RESULT: YOU: {player['hp']} HP, ENEMY: {enemy['hp']} HP")

    print("------------------------------")
    if enemy["hp"] == 0:
        print("YOU HAVE WON")
        player["currency"] += random.randint(1, 3)
        drop = random.choices(["copper fragment", "smalted ore", 
                               "wild dandaberry", "dragon tooth", 
                               "undead bone", "dread eye", 
                               "phoenix feather", "spectral residue", 
                               "angelic dust"], 
                               weights=[90, 85, 80, 75, 60, 50, 40, 20, 10])[0]
          
        player["materials"][drop] += 1
        print("----------") 
        print(f"ROYAL SLABS GAINED: {player["currency"]}, NEW MATERIALS GAINED: {drop}")
        print("----------")
    else:
        print("YOU HAVE DIED")
        print("YOUR FOOLISHNESS HAS COST YOU EVERYTHING")
        player["currency"] = 0

        for name in player["materials"]:
            player["materials"][name] = 0

        player["hp"] = player["max_hp"]

    print("END OF BATTLE")
    print(f"RESULTS: {player['name']}: {player['hp']}/{player['max_hp']} HP | enemy: {enemy['hp']} HP")

    return enemy["hp"] == 0


intro_lines = [
    "WELCOME TO THE CASTLE OF BABUS", 
    "In a faraway land, there stands a castle like no other...", 
    "It beckons brave souls to dare to probe into its secrets...", 
    "The castle walls tell of a grim tale...", 
    "...of when Babus the deceiver took prince Alphonse's life...", 
    "...all for the unimaginable glory of the castle throne...", 
    "...now belonging to THE CASTLE OF BABUS!"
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
    {"name": "novice blade", "type": "sword", "damage": 1000},
    {"name": "fire spell", "type": "scroll", "damage": 6}, 
    {"name": "lower heal", "type": "scroll", "heal": 5}, 
    {"name": "rusted dagger", "type": "dagger", "damage": 4}, 
    {"name": "crossbow", "type": "bow", "damage": 1}
]

rooms = [
    "battle room", "shop room",
    "boss room", "secret room", 
    "danger room"
]

player = {
    "name": "", 
    "hp": 1,
    "max_hp": 1, 
    "deck": starting_cards, 
    "current room": rooms, 
    "currency": 0,
    "materials": materials
}

player["name"] = "Theo"  # TEMP: skip typing while testing

babus = {"name": "BABUS THE DECEIVER",
         "hp": 100,
         "damage": 50}

bosses = [ 
    {"name": "THE BUTCHER", "hp": 30, "damage": 15}, 
    {"name": "THE CRIMSON KNIGHT", "hp": 60, "damage": 25}, 
    {"name": "THE ABOMINATION", "hp": 75, "damage": 35}
]

enemies = [
    {"name": "skeleton", "hp": 10, "damage": 4}, 
    {"name": "bat", "hp": 7, "damage": 3},
    {"name": "spider", "hp": 5, "damage": 2},
    {"name": "agile goblin", "hp": 11, "damage": 11}, 
    {"name": "wolf", "hp": 5, "damage": 9}, 
    {"name": "foot soldier", "hp": 9, "damage": 8},
    {"name": "vampire", "hp": 10, "damage": 12}, 
    {"name": "viper", "hp": 6, "damage": 13},
    {"name": "zombie", "hp": 12, "damage": 11},
    {"name": "ghost", "hp": 12, "damage": 8}, 
    {"name": "undead archer", "hp": 8, "damage": 7},
    {"name": "fabricator", "hp": 13, "damage": 14}
]

print_intro()
print("----------------------------------------")

target = None
room_number = 1
while room_number <= 10:
    print(f"ROOM {room_number}/10")
    target = random.choice(enemies).copy()
    if room_number == 10:
        print("--FINAL ROOM: THE THRONE OF THE DECEIVER--")
        print("MONGREL INTRUDER...YOUR DEATH AWAITS!")
        print("It's time to finish this!")
        target = babus.copy()

    won = battle(player, target)
    if won:
        room_number += 1
        print(f"--YOU CONTINUE YOUR JOURNEY WITH {player['hp']} HP REMAINING--")
        if room_number != 10:
            choose_room()
    else:
        room_number = 1
        print(f"--YOU RESTART YOUR JOURNEY WITH {player['hp']} HP--")
        battle(player, target)

print("YOU HAVE CONQUERED THE CASTLE OF BABUS")