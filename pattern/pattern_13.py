num = 5
count = 1
for i in range(num):
    for j in range(i+1):
        print(count, end=" ")
        count = count+1
    print()
    
# 1 
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15