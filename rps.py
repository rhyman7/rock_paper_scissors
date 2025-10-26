import time
import random
choices = ["rock", "paper", "scissors"]
user_choice = input("Type rock, paper, or scissors\n")
lowercase_choice = user_choice.lower()
if lowercase_choice not in choices:
    print("Please choose either rock, paper, or scissors\n")
    user_choice = input("Type rock, paper, or scissors\n")
    lowercase_choice = user_choice.lower()

print(f"You chose: {lowercase_choice}") 
my_pick = random.choice(choices)
time.sleep(.5)
print(f"I chose: {my_pick}")
time.sleep(.5)
if lowercase_choice == my_pick:
    print("It's a tie")
elif lowercase_choice == "rock" and my_pick == "paper":
    print("I win. Paper beats rock")
elif lowercase_choice == "rock" and my_pick == "scissors":
    print("You win. Rock beats scissors")
elif lowercase_choice == "paper" and my_pick == "rock":
    print("You win. Paper beats rock")
elif lowercase_choice == "paper" and my_pick == "scissors":
    print("I win. Scissors beats paper")
elif lowercase_choice == "scissors" and my_pick == "rock":
    print("I win. Rock beats scissors")
elif lowercase_choice == "scissors" and my_pick == "paper":
    print("You win. Scissors beats paper")
