num = 4

for i in range(num):
    # first triangle
    
    for j in range(i+1):
        print(j+1, end="")
        
    # space triangle
    for j in range((num-i)*2-1):
        print(" " , end="")
        
    #counting triangle
    for j in range(i+1,0,-1):
        print(j, end="")
    print()
    
# 1       1
# 12     21
# 123   321
# 1234 4321