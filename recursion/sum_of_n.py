def sumofNums(num):
    if num == 1:
        return 1
    else:
        return num + sumofNums(num-1)
    
print(sumofNums(4))