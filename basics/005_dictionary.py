# Dictionaries are used to store data values in key:value pairs.

# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
#   "model" : 2020  # Duplicate keys will overwrite previous value
}
print(thisdict)
print(thisdict["brand"])  # Accessing items by referring to its key name

print(len(thisdict))

print(type(thisdict))

thisdict = dict(brand="Ford", model="Mustang", year=1964)  # Using the dict() constructor
print(thisdict)

print(thisdict.get("model"))  # Accessing items using the get() method

x=thisdict.keys()  # Getting all the keys
print(x)
y=thisdict.values()  # Getting all the values
print(y)

thisdict["color"] = "red"  # Adding an item to the dictionary
print(thisdict)

# The items() method will return each item in a dictionary, as tuples in a list.
x = thisdict.items()
print(x)

if "model" in thisdict:
    print("Yes, 'model' is one of the keys in the thisdict dictionary")
    
# changing items
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.update({"year": 2020})  # Using the update() method to change value
print(thisdict)

# adding new item
thisdict.update({"color": "red"})
print(thisdict)
thisdict["owner"] = "John"  # Adding a new key:value pair
print(thisdict)

# removing items
# pop method returns the value of the removed item
value = thisdict.pop("model")  # Using pop() method to remove item with specified key
print(thisdict)
print("Removed value:", value)

# popitem() method removes the last inserted key:value pair
# it returns a tuple containing the removed key and its value
value2 = thisdict.popitem()  # Removes the last inserted key:value pair
print("Removed item:", value2)
print(thisdict)
# print(thisdict["owner"]) # KeyError if the key does not exist

# del won't return the removed value
# del is a statement, not a method
del thisdict["year"]  # Using del keyword to remove item with specified key
print(thisdict)

# clear method empties the dictionary
thisdict.clear()
print(thisdict)

emptydict = {}
print(emptydict)
print(type(emptydict))

# ---------------------------------------------------
# Looping through a dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for x in thisdict:
  print(x)  # prints keys
  
for x in thisdict:
    print(thisdict[x])  # prints values
    
for x in thisdict.values():
    print(x)  # prints values
    
# looping through both keys and values
for key, value in thisdict.items():
    print(key, value)
    
# copying a dictionary
dict1 = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
dict2 = dict1 #  both variables point to the same dictionary
dict2["year"] = 2020
print("dict1:", dict1)

dict3 = dict1.copy()  # creates a shallow copy of the dictionary
dict3["year"] = 2018
print("dict1:", dict1)

# for deep copy, nested dictionaries
dict1 = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "specs": {
        "color": "red",
        "engine": "V8"
    }
}
dict2 = dict1.copy()  # shallow copy
dict2["specs"]["color"] = "blue"
print("dict1:", dict1)  # change in dict2 reflects in dict1

dict3 = dict(dict1)  # shallow copy
dict3["specs"]["engine"] = "V6"
print("dict1:", dict1)  # change in dict3 reflects in dict1

import copy
dict3 = copy.deepcopy(dict1)  # deep copy
dict3["specs"]["color"] = "green"
print("dict1:", dict1)  # change in dict3 does not reflect in dict1

# looping through nested dictionary
for key, value in dict1.items():
    if isinstance(value, dict):
        print(f"{key}:")
        for subkey, subvalue in value.items():
            print(f"  {subkey}: {subvalue}")
    else:
        print(f"{key}: {value}")