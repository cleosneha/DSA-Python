import sys
print(sys.version)

if(5>2):
    print("5 is greater than 2")
else:
    print("2 is greater than 5")
    
print(2, "and" , 3, "are both less than 5")

x=5
print(type(x))

a,b,c="apple", "banana", "cherry"
print(a)
print(b)
print(c)

fruit = ["apple", "banana", "cherry"]
d,e,f = fruit
print(d+ e+ f)
print(d,e,f)

for x in "banana":
    print(x)
    
print(len(fruit))

txt = "The best things in life are free!"

print("free" in txt)

name = "Sneha"
print(name[2:4])

print(name[:3])

print(name[1:])

print(name[-4:-2])

print(name.upper())

print(name.lower())

name2= "Sneha    "
print(len(name2))
print(len(name2.strip()))

print(name.replace("S", "P"))
print(name)

name3 = "Hello, Sneha"
print(name3.split(","))

print(f"My name is {name}")

name4 = "Hello, my name is \"Sneha\""
print(name4)

num1 = 15
print(isinstance(num1, int))

num2 = 5

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2) # returns float
print(num1 % num2)
print(num1 ** num2)
print(num1 // num2) # floor division - returns integer

numbers = [1, 2, 3, 4, 5]
count = len(numbers)
if count > 3:
    print(f"List has {count} elements")
#Python 3.8 introduced the := operator, known as the "walrus operator". It assigns values to variables as part of a larger expression:
if (count := len(numbers)) > 3:
    print(f"List has {count} elements")
    
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

# Identity Operator: The is operator returns True if both variables point to the same object:
print(x is z)
print(x is y)
print(x == y)

#is - Checks if both variables point to the same object in memory
# == - Checks if the values of both variables are equal