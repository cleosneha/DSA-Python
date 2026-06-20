# The built-in range() function returns an immutable sequence of numbers, commonly used for looping a specific number of times.

# This set of numbers has its own data type called range.
# range(start, stop, step)

# start is optional, if not given it starts from 0
# stop is excluded, it starts from the number given else 0.

x = range(5)
print(type(x))
print(x)
for i in x:
    print(i)
    
x = range(2,5)
for i in x:
    print(i)
    
x = range(1,10,3)
for i in x:
    print(i)
    
# using list to display range
print(list(x))

# slicing range

r = range(1,10)
print(r[2])
print(r[:3])
print(r[2:])

r = range(0, 10, 2)
print(len(r))