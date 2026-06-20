num = 5

for i in range(num+1):
    for j in range(num-i):
        print(chr(65+j) , end="")
    print()
    
# ABCDE
# ABCD
# ABC
# AB
# A