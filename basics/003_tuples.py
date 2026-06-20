# Tuples are used to store multiple items in a single variable.

# Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.

# A tuple is a collection which is ordered and unchangeable.

# Tuples are written with round brackets.

tuple1 = ("apple", "banana", "cherry" , "apple")
print(tuple1)

# tuple1[0] = "orange"  # This will raise an error because tuples are immutable
print(type(tuple1))
print(len(tuple1))

# to create a tuple with one item, you need to add a comma after the item, otherwise Python will not recognize it as a tuple.
tuple2 = ("apple",)
print(type(tuple2))
tuple3 = ("apple")
print(type(tuple3))

# Accessing tuple items by index
tuple1 = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(tuple1[1])
print(tuple1[-1]) # Negative indexing
print(tuple1[2:5]) # 5 not included
print(tuple1[:4])  # from start to index 4 (not included)
print(tuple1[3:])  # from index 3 to end
print(tuple1[-4:-1]) # negative indexing

if "apple" in tuple1:
    print("Yes, 'apple' is in the fruits tuple")
    
# ------------------------------------------------------------
# Updating tuples
# Tuples are unchangeable, but you can convert the tuple into a list, make changes, and convert it back to a tuple.
tuple1 = ("apple", "banana", "cherry")
list1 = list(tuple1)
list1[1] = "orange"
tuple1 = tuple(list1)
print(tuple1)

tuple2 = ("mango", "grape")
tuple1 += tuple2  # Concatenation
print(tuple1)

# removing items
tuple1 = ("apple", "banana", "cherry")
list1 = list(tuple1)
list1.remove("banana")
tuple1 = tuple(list1)
print(tuple1)

del tuple1  # Deleting the entire tuple
# print(tuple1)  # This will raise an error because the tuple no longer exists

# ------------------------------------------------------------
# Unpacking tuples
tuple1 = ("apple", "banana", "cherry")
(green, yellow, red) = tuple1
print(green)
print(yellow)
print(red)

# using asterisk* to collect remaining values as a list
tuple1 = ("apple", "banana", "cherry", "orange", "kiwi")
(green, yellow, *red) = tuple1
print(green)
print(yellow)
print(red)

# ------------------------------------------------------------
# Looping through a tuple
tuple1 = ("apple", "banana", "cherry")
for i,x in enumerate(tuple1):
    print(i, x)
    
i=0
while i < len(tuple1):
    print(tuple1[i])
    i += 1
    
# ------------------------------------------------------------
# Joining tuples
tuple1 = ("apple", "banana", "cherry")
tuple2 = ("orange", "kiwi", "melon")
tuple3 = tuple1 + tuple2
print(tuple3)

# Multiplying tuples
tuple1 = ("apple", "banana", "cherry")
tuple2 = tuple1 * 2
print(tuple2)

# 2 built in methods for tuples: count() and index()
tuple1 = ("apple", "banana", "apple","cherry", "cherry")
print(tuple1.count("apple"))  # counts occurrences of "apple"
print(tuple1.index("cherry"))  # returns the index of the first occurrence of "cherry"

tuple1 = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(tuple1)
tuple1 = tuple(["apple", "banana", "cherry"])
print(tuple1)
tuple1 = tuple({"apple", "banana", "cherry"})
print(tuple1) # Note: sets are unordered, so the order of items in the tuple may vary