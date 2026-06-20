num = int(input("Enter a number: "))

for i in range(num):
    for j in range(1, num - i + 1):
        print(j, end=" ")
    print()
    
    
# 1 2 3 4 5 
# 1 2 3 4
# 1 2 3
# 1 2
# 1