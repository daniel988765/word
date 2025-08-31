import random

# list of words to choose from
word_list = ['python' , 'javascript', 'java', 'html', 'css', 'developer']

def jumble_word(word):
    word_list = list(word) #convert the word to a list of characters
    random.shuffle(word_list) # shuffle the characters
    return ''.join(word_list) # convert the shuffled list back into a 
def get_hint(word):
    # provide  the first letter of the word as a hint
    return "the first ;etter of the word is : {}". format(word[0].upper())
def play_game():
    score = 0
    round = 5  #  number of rounds to play

    print("welcome to the Advanced World Jumble Game!")
    
    for round_number in range(1, round +1):
        # Choose a random word from the list
        word = random.choice(word_list)
        scrambled_word = jumble_word(word)

        print("\nRound {}:".format(round_number))
        print("Here is the scrambled word:{}".format(scrambled_word))

        #option for  a hint
        hint_choice = input("do you want a hint? (yes/no): ").lower()
        if hint_choice == 'yes':
            print(get_hint(word))

        # Allow the user to guess the original word
        guess = input("Guess the original word: ").lower()

        # Input validation
        while not guess.isalpha():
            print("please enter a valid word!")
            geuss = input("Guess the original word: ").lower()

        # Check if the guess is correct
        if guess == word:
            print("Congratulations! You guessed it right!")
            score+= 1 # increase the score for a correct guess
        else:
            print("Oops! The correct word was: {}". format(word))

# Final score
    print("\nGame Over! Your final score is {}/{}.". format(score,rounds))

#run the game
play_game()
