def second_largest(arr):
    if len(arr) < 2:
        return None
    
    largest = float('-inf')
    sec_largest = float('-inf')
    
    for num in arr:
        if num > largest:
            sec_largest = largest
            largest = num
        elif num < largest and num > sec_largest:
            sec_largest = num
    
    return sec_largest

arr = [3,4,5,2,1,6]

element = second_largest(arr)

print(element)
    