def linear_search(arr, key):
    for num in arr:
        if num == key:
            return True
    
    return False

arr = [3,4,5,1,2,6]
print(linear_search(arr,12))

