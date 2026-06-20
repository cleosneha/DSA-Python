num = 5

for i in range(num):
    for j in range(i+1):
        if j%2 == i%2:
            print(1,end="")
        else:
            print(0,end="")
    print()
    
# 1
# 01
# 101
# 0101
# 10101