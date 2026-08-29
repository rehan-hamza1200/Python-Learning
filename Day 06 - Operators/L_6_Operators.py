print("Operators - Arithmetic , Comparison , ")


# Day 6 - Python Operators


# 1. Arithmetic Operators
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)


# 2. Assignment Operators
x = 10

x += 5
print("After += :", x)

x -= 3
print("After -= :", x)

x *= 2
print("After *= :", x)

x /= 2
print("After /= :", x)


# 3. Comparison Operators
num1 = 10
num2 = 5

print(num1 == num2)
print(num1 != num2)
print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)


# 4. Logical Operators
age = 20
has_id = True

print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)


# 5. Identity Operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)
print(a is c)
print(a is not c)


# 6. Membership Operators
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" in fruits)
print("orange" not in fruits)


# 7. Operator Precedence
result = 10 + 5 * 2

print("Result:", result)



print("____________________________________________________________________________")
#Arithmetic Operator
print(5+8)
print(10-4)
print(3*4)
print(4/2)
print(6%4)
print(2**3)         #Exponent


#Comparison Operator
print(5==5)
print(5!=5)
print(5<7)
print(5>7)
print(5<=7)
print(5>=7)

#Logic Operator
print(True and False)
print(True or False)
print(not True)

#Assignment Operator
x = 10
x+=2
print(x)
x-=3
print(x)
x*=2
print(x)
x/=6
print(x)
x%=3
print(x)
