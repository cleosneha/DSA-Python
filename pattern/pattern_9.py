num =5

for i in range(num):
    
    # leading spaces
    for j in range(num-i-1):
        print(" ", end ="")
        
    for j in range(i*2 + 1):
        print("*" , end = "")
        
    for j in range(num-i-1):
        print(" ", end = "")
        
    print()
        
for i in range(num):
    
    for j in range(i):
        print(" ", end="")
        
    for j in range((num-i)*2-1):
        print("*", end = "")
        
    for j in range(i):
        print(" ", end="")
        
    print()