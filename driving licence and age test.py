# take a input from user age
# then check user have licence or not
# if user have age 18 + and also have licence so they will go
# if user dont have licence the please pay the chalan 





age = int(input("Enter Your age: "))
have_licence = True # we can use user input here also

if age >= 18:
    if have_licence:
        print("You can drive")
    else:
        print("You need a Licence")
else:
    print("You are to young to drive ")