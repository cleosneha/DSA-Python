def bubble_sort(arr, n):
    if n == 1:
        return
    
    did_swap = False
    
    for j in range(n-1):
        if arr[j+1] < arr[j]:
            arr[j] , arr[j+1] = arr[j+1] , arr[j]
            did_swap = True
            
    if not did_swap:
        return
    
    bubble_sort(arr , n-1)
    
arr=[3,2,4,5,1,6]
print("Before sorting: ", arr)
bubble_sort(arr , len(arr))
print("After sorting: ", arr)