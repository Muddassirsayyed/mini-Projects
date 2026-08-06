import random

print("=" * 50)
print("         STUDENT REPORT CARD")
print("=" * 50)

name = input("Enter Student Name : ").title()
age = int(input("Enter Student Age : "))

python = int(input("Enter Python Marks : "))
html = int(input("Enter HTML Marks : "))
css = int(input("Enter CSS Marks : "))
javascript = int(input("Enter JavaScript Marks : "))

marks = [python, html, css, javascript]

total = python + html + css + javascript
percentage = total / 4 

highest = max(marks)
lowest = min(marks)

roll_no = random.randint(1001, 9999)

print("\nChoose an Option")
print("1. Show Report Card")
print("2. Check Result")
print("3. Highest & Lowest Marks")
print("4. Student Details")
print("5. Name Operations")

choice = int(input("Enter Choice : "))

if choice == 1:

    print("\n========== REPORT CARD ==========")
    print(f"Roll No      : {roll_no}")
    print(f"Name         : {name}")
    print(f"Age          : {age}")
    print(f"Python       : {python}")
    print(f"HTML         : {html}")
    print(f"CSS          : {css}")
    print(f"JavaScript   : {javascript}")
    print(f"Total Marks  : {total}")
    print(f"Percentage   : {percentage:.2f}%")

elif choice == 2:

    if percentage >= 75:
        print("Grade : A")
    elif percentage >= 60:
        print("Grade : B")
    elif percentage >= 40:
        print("Grade : C")
    else:
        print("Fail")

elif choice == 3:

    print(f"Highest Marks : {highest}")
    print(f"Lowest Marks  : {lowest}")

elif choice == 4:

    if age >= 18:
        print("Eligible for College Placement")
    else:
        print("Not Eligible for College Placement")

elif choice == 5:

    print("Upper Case :", name.upper())
    print("Lower Case :", name.lower())
    print("Length :", len(name))
    print("Reverse :", name[::-1])
    print("First 3 Letters :", name[:3])
    print("Last 3 Letters :", name[-3:])

else:
    print("Invalid Choice")