num = 5

for i in range(num):
    # spaces leading
    for j in range(num-i-1):
        print(" ", end="")
        
    # stars
    for j in range(2*i +1):
        print("*", end ="")
    
    # for back spaces
    for j in range(num-i-1):
        print(" ", end="")
        
    print()
    
#     *
#    ***
#   *****
#  *******
# *********