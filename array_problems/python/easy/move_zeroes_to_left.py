def move_zeroes(arr):
    i = 0
    j = 0
    for j in range(len(arr)):
        if arr[j] != 0:
            arr[i] , arr[j] = arr[j] , arr[i]
            i = i+1
            
arr = [0,1,0,3,12]
move_zeroes(arr)
print(arr)