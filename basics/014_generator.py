def my_generator():
  yield 1
  yield 2
  yield 3

print(*my_generator())

# automatically calls next
for value in my_generator():
  print(value)
  
def simple_gen():
    yield "Emily"
    yield "Steve"
    yield "Dustin"
    
# Creating generator object
gen = simple_gen()
print(gen) # show the address of the object gen
print(next(gen))
print(next(gen))
print(next(gen))
# print(next(gen)) # will raise stop iteration error

# list comprehension
lis = [x *x for x in range(5)]
print(lis)

# generator comprehension
gen = (x*x for x in range (5))
print(gen)

print(next(gen))
for x in gen:
    print(x)
print(list(gen)) # will print empty because generator is exhausted