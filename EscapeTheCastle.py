# Welcome the player
print("\njp------ Escape the Castle ------")
print("Welcome, adventurer!")

# Get info
player_name = input("What is your name? ")
player_class = input("Choose your class ")
player_age = int(input("How old are you? "))

# Set starting values
player_health = 100
gold = 20
key = False

# Display the character profiles
print(f"\n------ Your Character Profile ------")
print(f"Name: {player_name}")
print(f"Class: {player_class}")
print(f"Age: {player_age}")
print(f"Health: {player_health}")
print(f"Starting Gold: {gold}")
print(f"Key: {key}")

# Begin the story
print(f"\n{player_name}, you find yourself trapped in a dark and mysterious castle. Your goal is to escape, but beware of the dangers that lie ahead.")