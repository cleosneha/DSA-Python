num = 5

for i in range(num):
    for j in range(num-i):
        print("*" , end="")
    
    for j in range(i*2):
        print(" ",end="")
        
    for j in range(num-i):
        print("*" , end="")
    print()

for i in range(num):
    for j in range(i+1):
        print("*" , end="")
    for j in range(2*(num-i-1)):
        print(" ",end ="")
    for j in range(i+1):
        print("*" , end="")
    print()
    
# **********
# ****  ****
# ***    ***
# **      **
# *        *
# *        *
# **      **
# ***    ***
# ****  ****
# **********