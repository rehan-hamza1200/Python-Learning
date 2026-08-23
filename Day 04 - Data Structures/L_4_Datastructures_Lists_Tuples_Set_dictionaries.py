print("Data structures - Lists , Tuples & Set dictionaries")
print("Difference between Lists , Tuples & Set dictionaries")

# Mutable Data = Changeable Data
# Immutable Data = UnChangeable Data


#Lists-[] Ordered and changeable collection
 
fruits_1 = ["Apple" , "Banana" , "Grapes" , "Orange" , "Guava" , "Melon" , "Watermelon"]
print(fruits_1)
fruits_2 = ["Apple" , "Banana" , "Grapes" , "Banana"]
print(fruits_2)     #Duplicate elements are not ignored by python

# Accessing the individual emements
print(fruits_1[2])
print(fruits_1[3])
print(fruits_2[3])
print(fruits_1[-1]) #last element
print(fruits_1[-2]) # 2nd last element

#Adding or Deleting elements
fruits_1.append("Pine Apple") #Add element at last index
print(fruits_1)
fruits_1.insert(1 , "Apple") #Add element at specific index
print(fruits_1)
fruits_1.pop() #Remove element at last index
print(fruits_1)
fruits_1.remove("Melon") #Remove specific element  
print(fruits_1)
fruits_1.sort() #Sort element - 
print(fruits_1)

#Looping these elements
for fruit in fruits_1:
    print(fruit)



#Tuples-() Ordered but Immutable(unchangeable) collection

colors = ("Red" , "Green" , "Blue")

print(colors)

# Accessing Tuple emements
print(colors[2])
print(colors[0])

#Adding or removing 
# colors.append("Yellow")       # Not Added due to immutable
# colors.remove("Yellow")       # Not Removed due to immutable  

#Counting or indexing
print(colors.count("Blue")) #Count how many times this element in tuple
print(colors.index("Blue")) #Find index of this element in tuple



#Sets - {} Unique & UnOrdered collection

numbers = {1 , 2 , 3 , 4 , 5}
print(numbers)

# Adding or removing elements
numbers.add(4)          # no dupliacte element in set
print(numbers)
numbers.add(6)          # no dupliacte element in set
print(numbers)
numbers.remove(4)          # remove element from set
print(numbers)


#Dictionaries - {} key : value collection

myInfo = {
    "name": "Rehan",
    "tech" : "cit",
    "age" : 20
}

print(myInfo)

#Accessing elements
print(myInfo["name"])
print(myInfo["age"])

#Assigning new value 
myInfo["name"] = "Rehan_Hamza" #Add
myInfo["age"] = 21              #Update
myInfo.pop("tech")              #Delete
print(myInfo)