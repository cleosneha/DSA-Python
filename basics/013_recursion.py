# Recursion is when a function calls itself.

def countdown(n):
    if n<0:
        print("Done")
    else:
        countdown(n-1)
        print(n)
        
countdown(5)
        
# base case and recursive case
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
    
print(factorial(5))

# fibonacci series
def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)

# Print first 5 Fibonacci numbers
for i in range(5):
    print(fib(i) , end=" ")
    
print("\n")
# recursion with list
list1 = [1,2,3,4,5,6,7,8]
def sum_list(lis): 
    if len(lis) == 0:
        return 0
    else:
        return lis[0] + sum_list(lis[1:])
    
print(sum_list(list1))

# find max in a list
def max_list(lis):
    if len(lis) == 1:
        return lis[0]
    else:
        max_of_rest = max_list(lis[1:])
        return lis[0] if lis[0] > max_of_rest else max_of_rest
    
print(max_list(list1))