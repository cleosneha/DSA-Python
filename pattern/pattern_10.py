num = 5

for i in range(num):
    for j in range(i+1):
        print("*" , end="")
    print()
    
for i in range(num):
    for j in range(1,num-i):
        print("*" , end="")
    print()
    
# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *