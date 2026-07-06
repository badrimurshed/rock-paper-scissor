import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_options = [rock, paper, scissors]

print("Welcome to the Rock Paper Scissors international game! \n")
print("Are you ready to play the game?")

user_choice = input("Play with the computer now, you just need to type:\n "
                    "0 for Rock, 1 for Paper or 2 for Scissors. \n")
if user_choice not in ("0", "1", "2"):
    print("Invalid choice and Computer wins. Please try again.")
else:
    user_choice = int(user_choice)
    print(game_options[user_choice])

computer_choice = random.randint(0, 2)
print(f"Computer choice is: " + str(computer_choice))
print(game_options[computer_choice])

if user_choice == computer_choice:
    print("It is tie! Please try again.")

elif (user_choice == 0 and computer_choice == 2) or \
     (user_choice == 1 and computer_choice == 0) or \
     (user_choice == 2 and computer_choice == 1):
    print("You win!")
else:
    print("Computer wins!")