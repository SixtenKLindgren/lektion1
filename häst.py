import random
print("Cybersteed not online, in terminal!")

player_horse = {
    "name": "",
    "speed": 0,
    "agility": 0
}


def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def stat_input (stat):

    while player_horse[stat] < 1 or player_horse[stat] > 6:
        player_horse[stat] = input_int(f"Hur mycket {stat} har din häst(1-6): ")


player_horse["name"] = input("Vad ska din häst heta: ")
print("Din häst har speed och agility, max 6 i en stat, max 8 totalt.")
stats_ok = False
while stats_ok == False :
    stat_input("agility")
    stat_input("speed")

    if player_horse["speed"] + player_horse["agility"] <= 8:
        stats_ok = True
    else:
        print("Ogiltiga stats. Försök igen.")
        player_horse["speed"] = 0
        player_horse["agility"] = 0

def create_computer_horse():
    speed = random.randint(2, 6)
    name_parts = ["ai", "tech", "lord", "evil", "clanker",
                  "pony", "horse", "oat", "elvis", "cyber", "steed", "musk"]
    horse = {
        "name": random.choice(name_parts).capitalize() + " " + random.choice(name_parts),
        "speed": speed,
        "agility": 8 - speed
    }
    return horse


computer_horse = create_computer_horse()