# Day 7 - Conditional Statements


# 1. Simple if statement

age = 20

if age >= 18:
    print("You are an adult")


# 2. if - else

age = 16

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")


# 3. if - elif - else

marks = 75

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# 4. Multiple conditions

age = 22
has_id = True

if age >= 18 and has_id:
    print("You can enter")
else:
    print("You cannot enter")


# 5. Comparison operators with conditions

number = 10

if number > 5:
    print("Number is greater than 5")

if number == 10:
    print("Number is equal to 10")


# 6. Even or Odd

number = 7

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# 7. Positive, Negative or Zero

number = -5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# 8. Nested if

age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID is required")
else:
    print("You are under 18")