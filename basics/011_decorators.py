# Decorators let you add extra behavior to a function, without changing the function's code.

# A decorator is a function that takes another function as input and returns a new function.

def change_case(func):
    def inner(name):
        result = func(name).upper()
        return result
    return inner

@change_case
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))  # Output: "HELLO, ALICE!"

def changecase(func):
  def myinner(*args, **kwargs):
    return func(*args, **kwargs).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))

# decorator having its own arguments
def changecase(num):
    def changecase(func):
        def inner(*args, **kwargs):
            if num==1:
                result = func(*args, **kwargs).upper()
            else:
                result=func(*args, **kwargs).lower()
            return result
        return inner
    return changecase

@changecase(1)
def greet(name):
    return f"Hello, {name}"

print(greet("Nancy"))
    
    
# Multiple decorators on a function

def add_greeting(func):
    def my_func(*args, **kwargs):
        result = "Hello " + func(*args, **kwargs) + " there"
        return result
    return my_func

def lowercase(func):
    def my_func(*args, **kwargs):
        result = func(*args, **kwargs).lower()
        return result
    return my_func

#the one which is closer to the function will be executed first
@lowercase
@add_greeting
def nameprint(name):
    return name

print(nameprint("Sneha"))    
    
            
# Preserving metadata
# when decorators are used, metadata of a function is lost, like __name__ is used to written the name of the func, but it will not return f decorator is used.

# for example
def my_func():
    return "Hello Sneha"

print(my_func.__name__)

# but when decorator is used
# changecase decorator galat hai aur asal mein decorator nahi hai. Yeh func() ko turant (decoration ke time pe) call kar deta hai aur uska result (string ko lowercase karke) return kar deta hai. Isliye, jab aap @changecase ko kisi function pe lagate ho, to woh function replace ho jata hai ek string se, na ki ek callable function se. Matlab, aap usse call nahi kar sakte – woh sirf ek value ban jata hai.
def changecase(func):
    return func().lower()

@changecase
def my_func_2():
    return "HELLO SNEHA"

print(my_func_2)

#Dusra changecase decorator sahi hai. Yeh ek naya function (my_inner) return karta hai, jo original func() ko call karta hai aur uska result lowercase karta hai, lekin sirf tab jab decorated function ko call kiya jata hai. Isliye, aap my_func_2() ko call kar sakte ho aur woh har baar fresh result deta hai.
# change case 2
def changecase(func):
    def my_inner():
        result = func().lower()
        return result
    return my_inner

@changecase
def my_func_2():
    return "Hello Sneha"

print(my_func_2())

print(my_func_2.__name__) # returns my_inner, which is the function name of decorator and not the main function, to prevent this thing functools is used in python

import functools

def changecase(func):
    @functools.wraps(func)
    def my_inner():
        result = func().lower()
        return result
    return my_inner

@changecase
def func():
    return "Hello Sneha"
        
print(func())
print(func.__name__) # now it will preserve the metadata