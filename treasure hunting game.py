user_inp = input("Choose The Door which You want to go (Left or Right): ").capitalize()

if user_inp == "Left":
    user1 = input("What Do you want To choose (Swim OR wait): ").capitalize()
    if user1 == "Wait":
        user2 = input("Enter The Door Color Which You want To Go (Yellow,red,blue): ").capitalize()
        if user2 == "Yellow":
            print("You Win the Game")
        else:
            print("Game Over")
    else:
        print("Game Over")
else:
    print("Game Over")
