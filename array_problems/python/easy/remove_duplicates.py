def remove_duplicates(arr):
    n = len(arr)
    j = 0
    for i in range(1,n):
        if arr[j]!=arr[i]:
            arr[j+1] = arr[i]
            j = j+1
            
    return j+1

arr = [0,0,0,1,2,2,3,3,4]
print(remove_duplicates(arr))