def my_function():
  print("Hello from a function")
my_function()

def greeting():
    return "Hello, World!"

message = greeting()
print(message)

#If a function doesn't have a return statement, it returns None by default.

# specify only keyword arguments
def add(*, a, b):
    return a + b
result = add(a=3, b=5)
print(result)  # Output: 8

# specify only positional arguments
def multiply(x, y,/):
    return x * y
result = multiply(4, 6)
print(result)  # Output: 24


# specify positional-only and keyword-only arguments
def my_function(a, b, /, *, c, d):
  return a + b + c + d

result = my_function(5, 10, c = 15, d = 20)
print(result)

# *args - allows a function to accept any number of positional arguments as a tuple.
def sum_all(*args):
    return sum(args)
total = sum_all(1, 2, 3, 4, 5)
print(total)  # Output: 15

# **kwargs - allows a function to accept any number of keyword arguments as a dictionary.
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
        
print_info(name="Alice", age=30, city="New York")

# Unpacking arguments
def introduce(name, age, city):
    print(f"My name is {name}, I'm {age} years old and I live in {city}.")
person_info = ("Bob", 25, "Los Angeles")
introduce(*person_info)

# Unpacking keyword arguments
person_info_dict = {"name": "Charlie", "age": 28, "city":
                      "Chicago"}
introduce(**person_info_dict)

# func inside func
def outer_function(x):
    def inner_function(y):
        return y * 2
    return inner_function(x) + 3
  
result = outer_function(5)
print(result)  # Output: 13
  
# Non local variable
def outer():
    x = "local"
    def inner():
        nonlocal x
        x = "nonlocal"
        print("inner:", x)
    inner()
    print("outer:", x)
outer()