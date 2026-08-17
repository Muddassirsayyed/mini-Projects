import random

choices = ["rock","paper","scissors"]

is_true = True

while is_true:
    print("========== Rock Paper Scissors =============")
    print("\n1.Rock\n2.Paper\n3.Scissors\n4.Exit")

    user = input("Enter Your Choice (1-4): ")

    if user == "4":
        print("Thanks For Playing")
        is_true = False

    elif user == "1" or user == "2" or user == "3":

        if user == "1":
            user = "rock"     # overwriting the user
        elif user == "2":
            user = "paper"
        elif user == "3":
            user = "scissors"

        pc_choice = random.choice(choices)

        print("User Choice:",user)
        print("Computer Choice:",pc_choice)

        if user == pc_choice:
            print("Match Tie")

        elif user == "rock":
            if pc_choice == "paper":
                print("Computer win")
            else:
                print("You win")

        
        elif user == "paper":
            if pc_choice == "scissors":
                print("computer win")
            else:
                print("you win")

        elif user == "scissors":
            if pc_choice == "rock":
                print("computer win")
            else:
                print("you win")

    else:
        print("Please Enter The value between (1-4)")
                
            
        
        # This is the Code of ROck Paper Scissors Game

        







        

