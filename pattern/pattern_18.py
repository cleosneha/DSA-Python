num = 5

for i in range(num):
    for j in range(i+1 ,0, -1):
        print(chr(65+num-j), end = "")
    print()
# E
# DE
# CDE
# BCDE
# ABCDE