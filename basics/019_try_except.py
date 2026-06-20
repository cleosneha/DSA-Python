try:
    print(x)
except NameError:
    print("No variable declared")
except:
    print("Something went wrong")
    
# You can use the else keyword to define a block of code to be executed if no errors were raised
x = 5
try:
    print(x)
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")
    
# The finally block, if specified, will be executed regardless if the try block raises an error or not.
try:
    print(y)
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")
finally:
    print("Don't care if anything went wrong or not.")
    
# raise keyword is used to throw the error