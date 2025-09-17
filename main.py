import random

print("""
___________                        _________                      __  .__    .__                 
\__    ___/__.__.______   ____    /   _____/ ____   _____   _____/  |_|  |__ |__| ____    ____   
  |    | <   |  |\____ \_/ __ \   \_____  \ /  _ \ /     \_/ __ \   __\  |  \|  |/    \  / ___\  
  |    |  \___  ||  |_> >  ___/   /        (  <_> )  Y Y  \  ___/|  | |   Y  \  |   |  \/ /_/  > 
  |____|  / ____||   __/ \___  > /_______  /\____/|__|_|  /\___  >__| |___|  /__|___|  /\___  /  
          \/     |__|        \/          \/             \/     \/          \/        \//_____/   """)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
choices=input("Choose a difficulty. Type 'easy' or 'hard':").lower()
num=int(random.randint(1,100))
stop=True
attempts_easy = 10
attempts_hard = 5
while stop:
    if choices=='easy':

        print(f"You have {attempts_easy} attempts remaining to guess the number.")
        guess=int(input("Make a guess:"))
        if guess>num:
            attempts_easy-=1
            print("Too high")
            print("Guess again.")

        elif guess==num:
            print(f"You got it! The answer was {num}.")
            stop=False
        elif guess<num:
            attempts_easy -= 1
            print("Too low")
            print("Guess again.")


    elif choices=='hard':


        print(f"You have {attempts_hard} attempts remaining to guess the number.")
        guess = int(input("Make a guess:"))
        if guess > num:
            attempts_hard -= 1
            print("Too high")
            print("Guess again.")

        elif guess == num:
            print(f"You got it! The answer was {num}.")
            stop = False

        elif guess<num:
            attempts_hard -= 1
            print("Too low")
            print("Guess again.")


    else:
        print("good bye")
        stop=False


