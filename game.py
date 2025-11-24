# Imports modules
import random
import time

# Function that prints characters one at a time
def print_dramatic(text, delay=0.03):
    # Print the text with a delay
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# Class that represents the player
class Player:
    def __init__(self, name):
        # Enables the player's name, flood level, health, & safety status
        self.name = name
        self.flood_level = 0  # The current level of the flood
        self.health = 100  # The player's current health (100% = full health)
        self.safe = True  # Whether the player is still safe (not dead)

    # Method to roll the die and determine the outcome
    def roll_die(self, use_guidance=False):
        # Rolls a number between 1 and 6
        roll = random.randint(1, 6)
        # Enables the guidance bonus
        guidance_bonus = 0
        # If guidance is used, a bonus is calculated
        if use_guidance:
            # Selects a random guidance bonus
            guidance_effect = random.randint(-3, 3)
            # Prints a message based on the guidance bonus
            if guidance_effect > 0:
                print_dramatic(f"Guidance used! +{guidance_effect} added to the roll.")
            elif guidance_effect < 0:
                print_dramatic(f"Guidance used! The flood slows down by {abs(guidance_effect)} levels.")
            else:
                print_dramatic("Guidance used, but it had no effect.")
            # Adds the guidance to the roll
            guidance_bonus = guidance_effect
        # Calculates the total roll
        total_roll = roll + guidance_bonus
        # Determines the flood rise based on the total roll
        if total_roll <= 2:
            print_dramatic("You're safe this round. The flood doesn't rise.")
            return 0
        elif total_roll <= 3:
            print_dramatic("The flood rises 1 level!")
            return 1
        elif total_roll <= 4:
            print_dramatic("The flood rises 3 levels!")
            return 3
        elif total_roll <= 5:
            print_dramatic("The flood rises 5 levels!")
            return 5
        else:
            print_dramatic("The flood rises 10 levels! RUN!")
            return 10

# Function that draws the visuals
def draw_scene(flood_level):
    # Prevents the flood level from going past 10
    level = min(flood_level, 10)
    # Defines the house
    house = [
        "🧍",
        "🏠",
    ]
    # Prints the house
    for line in house:
        print(line)
    # Defines the water
    water = "🌊"
    # Prints the water
    for i in range(level):
        print(water * 13)

# Prints the introduction
print_dramatic("Welcome to FLOOD ESCAPE!", delay=0.05)
print("~")

# Allows for player name input
player_name = input("What would you like to name your character? ")
# Creates a new player
player = Player(player_name)

# Prints the intro storyline
print_dramatic(f"Narrator: {player.name} is a happy human with a happy life.", delay=0.05)
print_dramatic(f"Narrator: {player.name} likes to stand on the rooftop of their house and look at the sky.", delay=0.05)
print_dramatic(f"Narrator: Say hi!", delay=0.05)
print_dramatic(f"Narrator: {player.name}...", delay=0.05)
print_dramatic(f"Narrator: {player.name}!!!", delay=0.05)
print_dramatic(f"{player.name}: Oh hi there! Sorry, the clouds appear awfully grey.", delay=0.05)
print_dramatic(f"{player.name}: They certainly have my attention!", delay=0.05)
print_dramatic("Narrator: Please, it's not like there's going to be a storm or anything...", delay=0.05)
print("(lightning strikes)")

print_dramatic("Narrator: ...Or so I thought.", delay=0.05)
print_dramatic("Narrator: How long can they survive?", delay=0.05)
print_dramatic("Narrator: Press ENTER to roll the die each round.", delay=0.05)

# Makes a loop
while player.safe:
    # Prompts the player to roll the die
    input("Roll the die --> ")
    # Allows the player to choose guidance
    use_guidance_input = input("Do you want to use Guidance this round? (y/n) ").lower()
    use_guidance = use_guidance_input == "y"
    # Roll the dies and determine the increase in flood levels
    rise = player.roll_die(use_guidance)
    # Updates the flood level
    player.flood_level += rise
    # Prevents the flood level from going below 0
    if player.flood_level < 0:
        player.flood_level = 0
    # Updates the player's health
    player.health = max(0, 100 - player.flood_level * 10)
    # Prints the current flood level and health
    print_dramatic(f"Current flood level: {player.flood_level}")
    print_dramatic(f"Health: {player.health}%")
    # Draws the visuals
    draw_scene(player.flood_level)
    # Checks if the game should ened
    if player.health <= 0:
        player.safe = False

# Prints the end of game message
print_dramatic("GAME OVER")
print_dramatic(f"R.I.P {player.name}. They were just a happy human with a happy life.")
print_dramatic("Thanks for playing Flood Escape!")