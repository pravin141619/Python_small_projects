import random

print("Welcome to Rock Paper Scissor")
game = ["rock", "paper", "scissor"]

user = int(input("make your choice: 0 for Rock 1 for Paper or 2 for Scissor: "))
computer = random.randint(0, 2)

user1 = game[user]
computer1 = game[computer]

print(f"you chose {user1}")
print(f"computer chose {computer1}")

if user == 0 and computer == 1:
    print("You lose")
elif user == 0 and computer == 2:
    print("You Win")
elif user == 1 and computer == 2:
    print("You lose")
elif user == 1 and computer == 0:
    print("You Win")
elif user == 2 and computer == 0:
    print("You lose")
elif user == 2 and computer == 1:
    print("You win")
else:
    print("game is Draw")

