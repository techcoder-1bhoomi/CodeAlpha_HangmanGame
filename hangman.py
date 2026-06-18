import random
words=["python","coding","apple","laptop","robot"]
word=random.choice(words)
display=["_"]*len(word)
attempts=6
print("Welcome to Hangman Game!")
print("Guess the word one letter at a time.")
while(attempts>0):
    print("\nWord"," ".join(display))
    guess=input("enter a letter:").lower()

    if guess in word:
        for i in range(len(word)):
            if(word[i]==guess):
               display[i]=guess
        print("correct guess!")

    else:
        attempts-=1
        print("Wrong guess!")
        print("remaining attempts:",attempts)

    if"_"not in display:
        print("\nCongratulations! you guessed the word")
        print("the word was:",word)
        break
    if"_" in display:
        print("\n Game over!")
        print("The word was:",word)

               
