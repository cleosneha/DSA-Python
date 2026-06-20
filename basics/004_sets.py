# Sets are used to store multiple items in a single variable.

# Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.

# A set is a collection which is unordered, unchangeable*, and unindexed.

# frozenset is an immutable version of a set.

# Like sets, it contains unique, unordered, unchangeable elements.

# Unlike sets, elements cannot be added or removed from a frozenset.

thisSet = {"apple", "banana", "cherry"}
print(thisSet)
print(type(thisSet))

duplicateSet = {"apple", "banana", "cherry", "apple"}
print(duplicateSet)  # Duplicates will be removed

# Note: The values True and 1 are considered the same value in sets, and are treated as duplicates:

boolSet = {True, 1, 2}
print(boolSet)

# Note: The values False and 0 are considered the same value in sets, and are treated as duplicates:

boolSet2 = {False, 0, 2}
print(boolSet2)

print(len(thisSet))  # Get the number of items in a set

thisset = set(("apple", "banana", "cherry")) # note the double round-brackets
print(thisset)

thisSet = set(["apple", "banana", "cherry"])
print(thisSet)

# ------------------------------------------------------------
# Accessing set items
# for loop will loop through the set items and the order of the items may vary each time you run the code.
for item in thisSet:
    print(item)

thisSet = {"apple", "banana", "cherry"}
print("banana" in thisSet)  # Check if "banana" is in the set

# Changing items is not possible, but you can add new items.

# ------------------------------------------------------------
thisSet.add("orange")  # Add an item to the set
print(thisSet)

set1 = {"apple", "banana", "cherry"}
set2 = {"orange", "kiwi", "melon"}
set1.update(set2)  # Add items from another set
print(set1)
print(set2)

set1.update(["mango", "grape"])  # Add items from a list
print(set1)

set1 = {"apple", "banana", "cherry"}
set1.remove("banana")  # Remove an item, raises KeyError if not found
print(set1)
# set1.remove("banana")  # This will raise an error because "banana" is no longer in the set
set1.discard("cherry")  # Remove an item, does not raise an error if not found

# pop method removes a random item
# clear method empties the set
set1.clear()
print(set1)

# del keyword to delete the set completely
del set1
# print(set1)  # This will raise an error because the set no longer exists

# ------------------------------------------------------------
# Joining sets
set1 = {"apple", "banana", "cherry"}
set2 = {"orange", "kiwi", "melon"}
set3 = set1.union(set2)  # Join two sets
print(set3)
set3 = set1 | set2  # Another way to join two sets
print(set3)
# The  | operator only allows you to join sets with sets, and not with other data types like you can with the  union() method.

# The update() method inserts all items from one set into another.
set1 = {"apple", "banana", "cherry"}
set2 = {"orange", "kiwi", "melon"}
set1.update(set2)
print(set1)

# intersection of two sets
set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "cherry", "kiwi"}
set3 = set1.intersection(set2)
print(set3)

set3 = set1 & set2  # Another way to get the intersection
print(set3)
# The  &  operator only allows you to get the intersection of sets with sets, and not with other data types like you can with the  intersection()  method.

set1 = {"apple", "banana", "cherry", "google"}
set2 = {"google", "microsoft", "apple"}

set1.intersection_update(set2)

print(set1)

# Difference of two sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.difference(set2)
print(set3)
set3 = set1 - set2  # Another way to get the difference
print(set3)
# The  -  operator only allows you to get the difference of sets with sets, and not with other data types like you can with the  difference()  method.

set1.difference_update(set2)
print(set1)

# Symmetric difference of two sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.symmetric_difference(set2)
print(set3)
set3 = set1 ^ set2  # Another way to get the symmetric difference
print(set3)
# The  ^  operator only allows you to get the symmetric difference of sets with sets, and not with other data types like you can with the  symmetric_difference()  method.

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.symmetric_difference_update(set2)

print(set1)

# ------------------------------------------------------------
# Frozenset
thisSet = frozenset(["apple", "banana", "cherry"])
print(thisSet)
thisSet = frozenset(("apple", "banana", "cherry"))
print(thisSet)
thisSet = frozenset({"apple", "banana", "cherry"})
print(thisSet)
# thisSet.add("orange")  # This will raise an error because frozensets are immutable
print(type(thisSet))

# empty set
emptySet = {} # This creates an empty dictionary, not a set
print(type(emptySet))

# for empty set, use the set() function
emptySet = set()
print(type(emptySet))