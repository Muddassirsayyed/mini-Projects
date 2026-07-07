# inputs we neet from users
# total rent
# Total food ordered for snacking
# Electricity unit spend
# charge per unit
#  person living in room/flat 

# output 
# total amount you've to pay is

rent = int(input("Enter Your Flat/hostel/room rent: "))
food = int(input("Enter the amount of food ordered: "))
electricity_spent = int(input("Enter the Total electricity spent: "))
charge_per_unit = int(input("Enter the charge per unit in your area: "))
persons = int(input("Enter the Number of persons living with you: "))

total = electricity_spent * charge_per_unit
output = (rent + food + total ) // persons

print(f"Total amount You've to pay is {output}")