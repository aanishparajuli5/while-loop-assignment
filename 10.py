secret = "python"

while True:
    guess = input("Guess the word (or 'quit'): ")

    if guess.lower() == "quit":
        break

    if guess == secret:
        print("Congratulations, you guessed the word!")
        break
    else:
        print("Incorrect, try again")