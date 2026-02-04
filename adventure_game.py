"""
The Adventure Game
This is a simple text-based adventure game where the player makes choices to navigate through different scenarios.
Tasks:
1. Set up the game environment  
2. Create a function to start the game
3. Create the forest path
4. Create the cave path
5. Run the adventure game
"""     

"""Task 2: Create a function to start the game
#Actions:
• Define the function start_game() to display the game introduction
• Ask the player for their name and store it in a variable
• Provide the player with an initial choice (explore a forest or enter a cave)
• Use GitHub Copilot to generate the function body
"""
def start_game():
    player_name = input("What is your name? ")
    print(f"Hello, {player_name}! Let's start your adventure.")
    print("You find yourself at the edge of a mysterious forest.")
    print("Do you want to explore the forest or enter the cave?")
    choice = input("Type 'forest' to explore the forest or 'cave' to enter the cave: ").lower()

    if choice == 'forest':
        print("You venture into the forest and discover a hidden treasure chest!")
        forest_path()
    elif choice == 'cave':
        print("You enter the cave and encounter a sleeping dragon!")
        cave_path() 
    else:
        print("Invalid choice. Please choose 'forest' or 'cave'.")


"""
Task 3: Create the forest path
Actions:
• Define the function forest_path() that describes the forest scenario
• Provide the player with choices (follow a river or climb a tree)
• Use an if-else structure to handle player choices
"""
def forest_path():
    print("You decide to explore the forest.")
    print("As you walk deeper, you come across a river and a tall tree.")
    choice = input("Do you want to follow the river or climb the tree? (type 'river' or 'tree'): ").lower()

    while True:
        if choice == 'river':
            print("You follow the river and find a hidden waterfall with sparkling water!")
            break
        elif choice == 'tree':
            print("You climb the tree and see a beautiful view of the entire forest!")
            break
        else:
            print("Invalid choice. Please choose 'river' or 'tree'.")
            choice = input("Do you want to follow the river or climb the tree? (type 'river' or 'tree'): ").lower()


"""
Task 4: Create the cave path
Actions:
• Define the function cave_path() that describes the cave scenario
• Provide the player with choices (light a torch or proceed in the dark)
• Use conditionals to determine the outcome
"""
def cave_path():    
    print("You decide to enter the cave.")
    print("The cave is dark and eerie. You can either light a torch or proceed in the dark.")
    choice = input("Do you want to light a torch or proceed in the dark? (type 'torch' or 'dark'): ").lower()

    while True:
        if choice == 'torch':
            print("You light a torch and discover a hidden passage leading to a treasure room!")
            break
        elif choice == 'dark':
            print("You proceed in the dark and stumble upon a sleeping dragon, narrowly escaping with your life!")
            break
        else:
            print("Invalid choice. Please choose 'torch' or 'dark'.")
            choice = input("Do you want to light a torch or proceed in the dark? (type 'torch' or 'dark'): ").lower()
        print("Invalid choice. Please choose 'torch' or 'dark'.")

"""
Task 5: Run the adventure game
Actions:
• Call start_game() to begin the adventure
• Ensure the program runs in a loop until the player completes their journey
• Provide an option to restart the game after completion
"""
def main():
    while True:
        start_game()
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thank you for playing the Adventure Game! Goodbye!")
            break

"""Run the adventure game"""  
print("Welcome to the Adventure Game!")    
main()