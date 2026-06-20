fruits = ["apple","banana","cherry","dragonfruit"]

for x in fruits:
    print(x)
    
print(len(fruits))

fruits.append("Strawberry")

print(list(fruits))

poppedFruit = fruits.pop()
print(fruits)
print(poppedFruit)

fruits.remove("banana")
print(fruits)