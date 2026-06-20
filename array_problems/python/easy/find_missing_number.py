# xor

def missing_number(arr):
    n = len(arr)+1
    xor_all = 0
    xor_elements = 0
    for i in range(n-1):
        xor_elements ^= arr[i]
        
    for i in range(1, n+1):
        xor_all ^=i
        
    return xor_all^xor_elements

arr = [1,2,3,4,5,6]
print(missing_number(arr))