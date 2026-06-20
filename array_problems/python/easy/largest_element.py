def find_largest(arr):
    maximum = arr[0]
    for i in range(len(arr)):
        if arr[i] > maximum:
            maximum = arr[i]
            
    return maximum

arr = [3,4,5,6,2,1]

max_element = find_largest(arr)

print("Largest element: ", max_element)

# direct iteration

def find_largest_2(arr):
    maximum=arr[0]
    for num in arr:
        if num > maximum:
            maximum = num
    return maximum

arr = [3,4,5,6,2,1]

max_element = find_largest_2(arr)

print("Largest element: ", max_element)

# built in method

def find_largest_3(arr):
    max_element = max(arr)
    return max_element

arr = [3,4,5,6,2,1]

max_element = find_largest_3(arr)

print("Largest element: ", max_element)