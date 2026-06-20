# None is a special constant in Python that represents the absence of a value.

# Its data type is NoneType, and None is the only instance of a NoneType object.

x= None
print(x)
print(type(x))

result = None
if result is None:
  print("No result yet")
else:
  print("Result is ready")
  
# A function without a return statement returns None:
def func():
    print(5)
    
x = func()
print(x)