import random
words=['python','java','html','javascript','flask']
secret_word=random.choice(words)
guessed_letters=[]
wrong_guesses=0
max_wrong_guesses=6
while wrong_guesses<max_wrong_guesses:
    display_word=''
    for letter in secret_word:
        if letter in guessed_letters:
            display_word+=letter+' '
        else:
            display_word+='_'
    print('word:',display_word)

    if '_' not in display_word:
        print('Congratulations! You guessed the word:',secret_word)
        break
    guess=input('Enter a letter: ').lower()

    # Prevent invalid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in secret_word:
        if guess not in guessed_letters:
            guessed_letters.append(guess)
            print("Correct guess!")
        else:
            print("You already guessed that letter.")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining attempts:", max_wrong_guesses - wrong_guesses)

# If user loses
if wrong_guesses == max_wrong_guesses:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

