num = 4

for i in range(num):
    for j in range(num-i):
        print(" ", end="")
        
    for j in range(i+1):
        print(chr(65+j) , end = "")
        
    for j in range(i):
        print(chr(65+j) , end = "")
    print()
#     A
#    ABA
#   ABCAB
#  ABCDABC