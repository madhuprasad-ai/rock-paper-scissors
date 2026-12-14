
# It is used for computer's random choice
import random 

# Correct Moves
choices = ["rock", "paper", "scissors"]

# Each key defeats its values, suppose paper beats rock
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

# Scores start at zero, outside the loop so they aren't reset each round
player_score = 0
computer_score = 0

print("Rock, Paper, Scissors! Type 'q' to quit.")

# Keep playing until the player quits
while True:
    player = input("\nYour choice (rock/paper/scissors): ").strip().lower()

    if player == "q":
        break 
    if player not in choices:
        print("Invalid choice, Try again.")
        continue
    
    # Computer picks a random move
    computer = random.choice(choices)
    print(f"Computer chose {computer}.")
    
    # Decide Winner
    if player == computer:
        print("It's a tie!")
    elif beats[player] == computer:
        print("You Win!")
        player_score += 1
     
     # Show the running score
    print(f"Score: You {player_score} - {computer_score} Computer")

# Run once the Loop ends
print(f"\nFinal score: You {player_score} - {computer_score} Computer")
