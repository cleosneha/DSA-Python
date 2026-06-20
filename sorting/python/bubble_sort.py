def bubble_sort(arr):
    n = len(arr)
    swapped = None
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if arr[j+1] < arr[j]:
                swapped = True
                arr[j] , arr[j+1] = arr[j+1] , arr[j]
        if swapped == False:
            break
        
arr = [4,3,2,5,6,1]
print("Before Sorting:")
print(arr)

print("After Sorting: ")
bubble_sort(arr)
print(arr)
        