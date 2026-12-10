import random

TESTING = True
start_hp = 1 if TESTING else 20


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


def enter_room(room, player):
    if room == "battle room":
        enemy = random.choice(enemies).copy()
    elif room == "danger room":
        enemy = random.choice(danger).copy()
    elif room == "boss room":
        enemy = random.choice(bosses).copy()
    elif room == "shop room":
        browse_shop(player)
        get_cards()
        craft()
        return True
    else:
        print("CURRENTLY IN PRODUCTION")
        return True
    return battle(player, enemy)


def browse_shop(player):
    mats = player["materials"]
    print("AVAILABLE MATERIALS: ")
    for number, material in enumerate(mats, start=1):
        print(f"{number}. {material['name']}: {material['price']} RS")
    choice = int(input("CHOOSE MATERIALS TO PURCHASE: ")) - 1
    item = mats[choice]
    if player["currency"] >= item["price"]:
        print(f"YOU HAVE PURCHASED {item['name']}")
        player["currency"] -= item["price"]
        item += 1
    else:
        print("YOU DO NOT HAVE ENOUGH CURRENCY")


def get_cards():
    all_cards = common_cards + rare_cards + epic_cards + legendary_cards
    card_name = [card["name"] for card in all_cards]
    offer = random.sample(all_cards, 10)
    card_prices = {"common": 5, "rare": 10, "epic": 20, "legendary": 40}
    for card in common_cards:
        card["rarity"] = "common"
    for card in rare_cards:
        card["rarity"] = "rare"
    for card in epic_cards:
        card["rarity"] = "epic"
    for card in legendary_cards:
        card["rarity"] = "legendary"
    price = card_prices[card["rarity"]]
    for number, card in enumerate(offer, start=1):
        print(f"{number}. {card_name[card]} | price: {price}")

    choice = int(input("CHOOSE CARDS TO PURCHASE: ")) - 1
    item = offer[choice]
    print(f"YOU HAVE PURCHASED {item}")
    player["deck"].append(card)
    return item


def craft():

    pass


def battle(player, enemy):
    hand = player["deck"].copy()
    print("START OF BATTLE")
    while player["hp"] > 0 and enemy["hp"] > 0:
        print(f"YOU: {player['hp']} HP, {enemy['name']}: {enemy['hp']} HP")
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
        print(f"YOUR TURN RESULTS: YOU: {player['hp']} HP, {enemy['name']}: {enemy['hp']} HP")

        if enemy["hp"] > 0:
            print("------------------------------")
            print("--ENEMY TURN--")
            enemy_attack(enemy, player)
            print(f"{enemy['damage']} DAMAGE TAKEN")
            print(f"ENEMY TURN RESULT: YOU: {player['hp']} HP, {enemy['name']}: {enemy['hp']} HP")

    print("------------------------------")
    if enemy["hp"] == 0:
        print("YOU HAVE WON")
        gain = random.randint(1, 3)
        player["currency"] += gain
        weights = [material["weight"] for material in player["materials"]]
        drop = random.choices(player["materials"], 
                               weights=weights)[0]
          
        drop["count"] += 1
        print("----------") 
        print(f"ROYAL SLABS GAINED: {gain}, NEW MATERIALS GAINED: {drop["name"]}")
        print("----------")
    else:
        print("YOU HAVE DIED")
        print("YOUR FOOLISHNESS HAS COST YOU EVERYTHING")
        player["currency"] = 0

        for material in player["materials"]:
            material["count"] = 0

        player["hp"] = player["max_hp"]

    print("END OF BATTLE")
    print(f"RESULTS: {player['name']}: {player['hp']}/{player['max_hp']} HP | {enemy['name']}: {enemy['hp']} HP")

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

materials = [
    {"name": "copper fragment", "rarity": "common", "weight": 90, "price": 1, "count": 0}, 
    {"name": "smalted ore", "rarity": "common", "weight": 85, "price": 2, "count": 0}, 
    {"name": "wild dandaberry", "rarity": "rare", "weight": 75, "price": 3, "count": 0}, 
    {"name": "undead bone", "rarity": "rare", "weight": 70, "price": 4, "count": 0}, 
    {"name": "dragon tooth", "rarity": "rare", "weight": 65, "price": 5, "count": 0}, 
    {"name": "phoenix feather", "rarity": "epic", "weight": 50, "price": 7, "count": 0}, 
    {"name": "dread eye", "rarity": "epic", "weight": 40, "price": 8, "count": 0}, 
    {"name": "spectral residue", "rarity": "legendary", "weight": 20, "price": 9, "count": 0}, 
    {"name": "angelic dust", "rarity": "legendary", "weight": 10, "price": 10, "count": 0}
]

common_cards = [
    {"name": "frost spell", "type": "scroll", "damage": 1000},
    {"name": "soldier spear", "type": "spear", "damage": 6}, 
    {"name": "brute axe", "type": "axe", "damage": 5}, 
    {"name": "pocket knife", "type": "dagger", "damage": 4}, 
    {"name": "invocation", "type": "scroll", "heal": 1}
]

rare_cards = [
    {"name": "iron cleaver", "type": "axe", "damage": 1000},
    {"name": "claymore", "type": "sword", "damage": 6}, 
    {"name": "lightning spell", "type": "scroll", "damage": 5}, 
    {"name": "greater heal", "type": "scroll", "heal": 4}, 
    {"name": "dragon spear", "type": "spear", "damage": 1},
    {"name": "long bow", "type": "bow", "damage": 1}
]

epic_cards = [
    {"name": "decimation spell", "type": "scroll", "damage": 1000},
    {"name": "tome of ages", "type": "scroll", "heal": 6}, 
    {"name": "sword of luminity", "type": "sword", "damage": 5}, 
    {"name": "elf bow", "type": "bow", "damage": 4},
    {"name": "spear of heaven", "type": "spear", "damage": 1},
    {"name": "pristine bow", "type": "bow", "damage": 1} 
]

legendary_cards = [
    {"name": "prince Alphonse", "type": "axe", "damage": 1000},
    {"name": "the church", "type": "scroll", "heal": 6}, 
    {"name": "the Deceiver", "type": "dagger", "damage": 5}, 
    {"name": "princess Ludmilla", "type": "bow", "damage": 4}, 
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
    "hp": start_hp,
    "max_hp": start_hp, 
    "deck": starting_cards, 
    "current room": "", 
    "currency": 0,
    "materials": materials
}

player["name"] = "Theo"  # TEMP: skip typing while testing

babus = {"name": "BABUS THE DECEIVER",
         "hp": 100,
         "damage": 50}

bosses = [ 
    {"name": "THE BUTCHER", "hp": 30, "damage": 15},
    {"name": "THE CRAZED DISCIPLE", "hp": 45, "damage": 20}, 
    {"name": "THE SEWER THING", "hp": 55, "damage": 25}, 
    {"name": "THE CRIMSON KNIGHT", "hp": 60, "damage": 30}, 
    {"name": "THE ABOMINATION", "hp": 75, "damage": 35}
]

enemies = [
    {"name": "skeleton", "hp": 10, "damage": 4}, 
    {"name": "bat", "hp": 7, "damage": 3},
    {"name": "spider", "hp": 5, "damage": 2},
    {"name": "agile goblin", "hp": 11, "damage": 11}, 
    {"name": "wolf", "hp": 5, "damage": 9}, 
    {"name": "foot soldier", "hp": 9, "damage": 8},
    {"name": "ghoul", "hp": 10, "damage": 12}, 
    {"name": "viper", "hp": 6, "damage": 13},
    {"name": "runner", "hp": 12, "damage": 11},
    {"name": "phantasm", "hp": 12, "damage": 8}, 
    {"name": "undead archer", "hp": 8, "damage": 7},
    {"name": "fabricator", "hp": 13, "damage": 14}
]

danger = [
    {"name": "worg prime", "hp": 26, "damage": 18}, 
    {"name": "assassin", "hp": 23, "damage": 24}, 
    {"name": "goat spawn", "hp": 27, "damage": 33}, 
    {"name": "interloper", "hp": 30, "damage": 36}, 
    {"name": "eyesore", "hp": 41, "damage": 23}
]

print_intro()
print("----------------------------------------")

room = "battle room"
room_number = 1
while room_number <= 10:
    if room_number < 10:
        print(f"{room_number}/10: {room.upper()}")
    if room_number == 10:
        print("----------------------------------------------------")
        print("-- 10/10 FINAL ROOM: THE THRONE OF THE DECEIVER--")
        print("MONGREL INTRUDER...YOUR DEATH AWAITS!")
        print("It's time to finish this!")
        won = battle(player, babus.copy())
    else:
        won = enter_room(room, player)
    if won:
        room_number += 1
        print(f"--YOU CONTINUE YOUR JOURNEY WITH {player['hp']} HP REMAINING--")
        if room_number < 10:
            room = choose_room()
    else:
        room_number = 1
        print(f"--YOU RESTART YOUR JOURNEY WITH {player['hp']} HP--")
        room = "battle room"

print("YOU HAVE CONQUERED THE CASTLE OF BABUS")