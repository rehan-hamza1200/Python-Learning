# Day 5 - Type Conversion and Casting


# 1. Integer to Float
number = 10
converted_number = float(number)

print("Integer : ", number)
print("Float : ", converted_number)
print(type(number))
print(type(converted_number))


# 2. Float to Integer
price = 99.99
converted_price = int(price)

print("Float : " , price)
print("Integer : " ,converted_price)
print(type(converted_price))


# 3. Integer to String
age = 20
age_text = str(age)

print("Integer : " , age)
print("String : " , age_text)
print(type(age_text))


# 4. String to Integer
number_text = "100"
number = int(number_text)

print("String : ", number_text)
print("Integer : " , number)
print(type(number))


# 5. String to Float
price_text = "49.99"
price = float(price_text)

print("String : " , price_text)
print("Float : " , price)
print(type(price))


# 6. Integer to Boolean
number = 1
result = bool(number)

print(result)
print(type(result))


# 7. Boolean to Integer
is_student = True
number = int(is_student)

print(number)
print(type(number))


# 8. Practical Example
marks = "85"

marks = int(marks)

print("My marks are:", marks)
print("Data type:", type(marks))