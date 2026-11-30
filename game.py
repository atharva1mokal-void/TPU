import random
print("Welcome to Rock-Paper-Scissors!\n")
print("Winning Rules:")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissors -> Rock wins")
print("Paper vs Scissors -> Scissors wins\n")

print("1. Rock  2. Paper  3. Scissors  4. Quit")

while True:
    ch = int(input("Enter choice: "))
    if ch == 4:
        break
    if ch not in (1, 2, 3):
        print("Invalid choice")
        continue

    comp = random.randint(1, 3)
    print("Computer chose:", comp)

    if ch == comp:
        print("Tie")
    elif (ch == 1 and comp == 3) or (ch == 2 and comp == 1) or (ch == 3 and comp == 2):
           print("You win")
    else:
           print("Computer wins")