def selection_sort(arr):
    n = len(arr)
    i = 0
    for i in range(n):
        min_index = i
        for j in range(i,n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i] , arr[min_index] = arr[min_index] , arr[i]
    
    print("After sorting:")
    print(arr)
    
arr = [4,3,2,1,5,6]
print("Before Sorting: ")
print(arr)
selection_sort(arr)
