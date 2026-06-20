# A lambda function is a small anonymous function.

# A lambda function can take any number of arguments, but can only have one expression.

x = lambda a : a+10

print(x(5))

x = lambda a,b : a*b
print(x(2,3))

#using lambda func inside another func

def my_func(a):
    x = lambda b : a**b
    return x

# this returns a function x which will execute lambda func
abc = my_func(2) # 2^b
# here b=3
print(abc(3))

# Lambda with Built-in Functions
# use with map
lis = [1,2,3,4,5]

doubled = list(map(lambda x : x*2 , lis))
print(doubled)

#using with filter

evens = list(filter(lambda x : x%2 == 0 , lis))
print(evens)

# use with sorted
students = [("Lucas" , 22) , ("Mike" , 12) , ("Dustin" , 13) , ("Eleven" , 11)]
sortedStudents = list(sorted(students , key=lambda x : x[1]))
print(sortedStudents)