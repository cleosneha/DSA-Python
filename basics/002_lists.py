# Lists are used to store multiple items in a single variable.

# Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.

#List is a collection which is ordered and changeable. Allows duplicate members.
# Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
# Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# Dictionary is a collection which is ordered** and changeable. No duplicate members.

# Lists are created using square brackets

thislist = ["apple", "banana", "cherry"]
print(thislist)
print(type(thislist))

# Double brackets isliye lag rahe hain kyunki list() ke andar ek tuple pass kiya gaya hai.
newList = list(("apple", "banana", "cherry")) # note the double round-brackets
print(newList)

# list() function can be used to convert iterables to a list.
listOfString = list("hello")
print(listOfString)

print(thislist[1])  # Accessing list items by index
print(thislist[-1]) # Negative indexing

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5]) # 5 not included
print(thislist[:4])  # from start to index 4 (not included)
print(thislist[3:])  # from index 3 to end
print(thislist[-4:-1]) # negative indexing

if "apple" in thislist:
    print("Yes, 'apple' is in the fruits list")
    
thislist[1] = "blackcurrant"  # Modifying list item
print(thislist)

fruits = ["apple", "banana", "cherry"]
fruits.insert(1, "orange")  # Inserting item at specific index
print(fruits)
fruits.append("kiwi")  # Adding item to the end of the list
print(fruits)
fruits.extend(["mango", "grapes"])  # Adding multiple items to the end of the list
print(fruits)
fruits.remove("banana")  # Removing specific item
print(fruits)
fruits.pop(3)
print(fruits)
# fruits.clear()
# print(fruits)

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])
  
for x in thislist:
  print(x)
  
for i, x in enumerate(thislist):
    print(i, x)
    
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1
  
[print(x) for x in thislist if x[0] == 'a']

# newlist = [expression for item in iterable if condition == True]

newList = ["hello" for x in thislist ]
[print(x) for x in newList]

thislist2 = ["banana", "kiwi", "cherry", "apple" ]
thislist2.sort()  # Sorts the list alphabetically
print(thislist2)
print(thislist2[0])
thislist2.sort(reverse=True)  # Sorts the list in descending order
print(thislist2)

# Customizing sort function
# Sort the list based on how close the number is to 50
def myFunc(n):
  return abs(n - 50)  
thislist3 = [100, 50, 65, 82, 23]
thislist3.sort(key=myFunc)
print(thislist3)

# Usually, sorting is case sensitive, resulting in all capital letters being sorted before lower case letters:
thislist4 = ["Apple" , "banana", "cherry", "kiwi", "Orange"]
thislist4.sort()  # Case insensitive sort
print(thislist4)

# To perform a case insensitive sort, use str.lower as a key function:
thislist4.sort(key=str.lower)
print(thislist4)

# reverse() method reverses the current order of the list.
thislist4.reverse()
print(thislist4)

# Copying a list

# list2 = list1 ,  isme nayi copy nahi banti hai, list2 aur list1 same object ko point karte hain.
# To make a copy, use one of the following methods:
list1 = ["apple", "banana", "cherry"]
list2 = list1.copy()  
print(list2)
list3 = list(list1) 
print(list3)
print(id(list1), id(list2), id(list3))
print(list2 is list1)
list5 = list1
print(list5 is list1)

# .copy is shallow copy, for nested lists, it will give shared list only
list1 = [["apple", "banana"], ["cherry", "dates"]]
list2 = list1.copy()
list2[0][0] = "orange"
print(list1) # change in list2 reflects in list1 also
list3 = list1[:]
print(list3)

# To make a deep copy of a nested list, use the copy module
import copy
list1 = [["apple", "banana"], ["cherry", "dates"]]
list2 = copy.deepcopy(list1)
list2[0][0] = "orange"
print(list1) # change in list2 does not reflect in list1
print(list2)

# Joining two lists
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
list3 = list1 + list2 # new list created
print(list3)
list1.extend(list2) # changes list 1
print(list1)
for x in list2: # changes list1
    list1.append(x)
print(list1)