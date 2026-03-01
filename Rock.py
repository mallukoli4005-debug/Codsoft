import random
options=["Rock","Paper","Scissors"]
user=input("Enter Rock,Paper,Scissors :").lower()
computer=random.choice(options)
print("Computer Choise :",computer)
if user == computer:
    print("It's a Tie!!")
elif (user == "Rock"and computer == "Scissors")or\
     (user == "Paper"and computer == "Rock")or\
     (user == "Scissors"and computer == "Paper"):
    print("You Are Win")

else :
    print("You Are Lose!!!!!")
