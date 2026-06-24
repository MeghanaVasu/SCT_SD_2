import random

def get_difficulty():
    """Sets the range based on user choice."""
    print("\nSelect Difficulty:")
    print("1. Easy (1 - 50, 7 attempts)")
    print("2. Medium (1 - 100, 10 attempts)")
    print("3. Hard (1 - 500, 15 attempts)")
    
    choice = input("Enter choice (1/2/3): ")
    if choice == '1': return 50, 7
    if choice == '3': return 500, 15
    return 100, 10 # Default to Medium

def play_game():
    max_range, max_attempts = get_difficulty()
    target_number = random.randint(1, max_range)
    attempts_left = max_attempts
    
    print(f"\nI'm thinking of a number between 1 and {max_range}.")
    print(f"You have {max_attempts} attempts to guess it!")

    while attempts_left > 0:
        try:
            guess = int(input(f"\nAttempts left: {attempts_left}. Enter your guess: "))
            
            if guess < 1 or guess > max_range:
                print(f"Please guess a number between 1 and {max_range}.")
                continue
                
            if guess < target_number:
                print("Too low!")
            elif guess > target_number:
                print("Too high!")
            else:
                print(f"🎉 Correct! The number was {target_number}. You won!")
                return
            
            attempts_left -= 1
            
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            
    print(f"\nGame Over! You've run out of attempts. The number was {target_number}.")

if __name__ == "__main__":
    while True:
        play_game()
        if input("\nPlay again? (y/n): ").lower() != 'y':
            print("Thanks for playing!")
            break