
import random

def play_game():
    choices = ["rock", "paper", "scissors"]

    print("\n===== ROCK PAPER SCISSORS =====")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    while True:
        user_choice = input("\nEnter your choice (rock/paper/scissors): ").lower()

        if user_choice not in choices:
            print("Invalid choice! Please try again.")
            continue

        computer_choice = random.choice(choices)

        print("\nYour choice:", user_choice)
        print("Computer choice:", computer_choice)

        if user_choice == computer_choice:
            print("Result: It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors")
            or (user_choice == "paper" and computer_choice == "rock")
            or (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("Result: You win!")
        else:
            print("Result: Computer wins!")

        again = input("\nDo you want to play again? (yes/no): ").lower()

        if again != "yes":
            print("Thanks for playing!")
            break

play_game()
