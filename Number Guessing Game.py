import random
def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("\n" + "=" * 50)
    print("🎯 WELCOME TO THE NUMBER GUESSING GAME! 🎯")
    print("=" * 50)
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?")
    print("=" * 50)
    while True:
        try:
            guess = input("\n🔢 Enter your guess (1-100): ").strip()
            
            if guess.lower() == 'quit':
                print(f"\n😢 The number was {secret_number}. Better luck next time!")
                break 
            guess = int(guess)
            attempts += 1       
            if guess < 1 or guess > 100:
                print("❌ Please enter a number between 1 and 100!")
                continue        
            if guess < secret_number:
                print("📈 TOO LOW! Try a higher number.")
            elif guess > secret_number:
                print("📉 TOO HIGH! Try a lower number.")
            else:
                print("\n" + "🎉" * 10)
                print(f"✨ CORRECT! You guessed it in {attempts} attempts! ✨")
                print("🎉" * 10)
                break
        except ValueError:
            print("❌ Invalid input! Please enter a valid number or type 'quit' to exit.")
    return attempts
def main():
    while True:
        attempts = play_game()
        while True:
            play_again = input("\n🔄 Would you like to play again? (yes/no): ").strip().lower()
            if play_again in ['yes', 'y']:
                break
            elif play_again in ['no', 'n']:
                print("\n👋 Thanks for playing! Goodbye!")
                return
            else:
                print("❌ Please enter 'yes' or 'no'.")
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Game interrupted. Thanks for playing!")

        