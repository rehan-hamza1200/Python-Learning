# Day 5 - Type Conversion and Casting

print("1")
# 1. Integer to Float
number = 10
converted_number = float(number)
print("Integer : ", number , " Datatype : " , type(number))
print("Float : ", converted_number , " Datatype : " , type(converted_number))


print("2")
# 2. Float to Integer
price = 99.99
converted_price = int(price)
print("Float : " , price , " Datatype : " , type(price))
print("Integer : " ,converted_price , " Datatype : " ,type(converted_price))


print("3")
# 3. Integer to String
age = 20
age_text = str(age)
print("Integer : " , age ," Datatype : " , type(age))
print("String : " , age_text , " Datatype : " , type(age_text))


print("4")
# 4. String to Integer
number_text = "100"
number = int(number_text)
print("String : ", number_text , " Datatype : " ,  type(number_text))
print("Integer : " , number ," Datatype : " , type(number))


print("5")
# 5. String to Float
price_text = "49.99"
price = float(price_text)
print("String : " , price_text , " Datatype : " , type(price_text))
print("Float : " , price , " Datatype : " , type(price))


print("6")
# 6. Integer to Boolean
number = 1
result = bool(number)


print( "Integer : " , number , " Datatype : " , type(number))
print("Boolean : " , result , " Datatype : " , type(result))


print("7")
# 7. Boolean to Integer
is_student = True
number = int(is_student)
print("Boolean : " , is_student , " Datatype : " , type(is_student) )
print("Integer : " , number , " Datatype : " , type(number))


print("8 - Practical Example")
# 8 - Practical Example
marks = "85"
marks = int(marks)
print("My marks are:", marks)
print("Data type:", type(marks))
