import random

def play_game():
    print("\n" + "="*40)
    print("  NUMBER GUESSING GAME  ")
    print("="*40)

    print("\nChoose difficulty:")
    print("  1. Easy   (1–50,  10 chances)")
    print("  2. Medium (1–100,  7 chances)")
    print("  3. Hard   (1–200,  5 chances)")

    while True:
        choice = input("\nEnter 1, 2 or 3: ").strip()
        if choice == "1":
            max_num, max_tries = 50, 10
            break
        elif choice == "2":
            max_num, max_tries = 100, 7
            break
        elif choice == "3":
            max_num, max_tries = 200, 5
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    secret = random.randint(1, max_num)
    tries  = 0
    won    = False

    print(f"\nI've picked a number between 1 and {max_num}.")
    print(f"You have {max_tries} chances. Good luck!\n")

    while tries < max_tries:
        remaining = max_tries - tries
        print(f"[{remaining} guess{'es' if remaining != 1 else ''} left]", end=" ")

        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.\n")
            continue

        if guess < 1 or guess > max_num:
            print(f"Out of range! Guess between 1 and {max_num}.\n")
            continue

        tries += 1
        diff  = abs(secret - guess)

        if guess == secret:
            won = True
            break
        elif guess < secret:
            direction = "too low ↑"
        else:
            direction = "too high ↓"

        # Hint based on how close
        if diff <= 5:
            warmth = "Very hot!"
        elif diff <= 15:
            warmth = "Getting warm"
        elif diff <= 30:
            warmth = "Lukewarm"
        else:
            warmth = "Cold"

        print(f"  {direction}  {warmth}\n")

    print("\n" + "-"*40)
    if won:
        if tries == 1:
            print(f"INCREDIBLE! Got it in 1 guess!")
        elif tries <= max_tries // 2:
            print(f"Great job! You got it in {tries} guesses!")
        else:
            print(f"You got it in {tries} guesses!")
    else:
        print(f"Out of guesses! The number was {secret}.")
    print("-"*40)

def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for playing! \n")
            break

if __name__ == "__main__":
    main()
