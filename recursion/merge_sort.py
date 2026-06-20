def merge(arr, low, mid, high):
    left = low
    right = mid+1
    ans = []
    while(left <= mid and right <= high):
        if arr[left] < arr[right]:
            ans.append(arr[left])
            left+=1
        else:
            ans.append(arr[right])
            right+=1
    while left <= mid:
        ans.append(arr[left])
        left+=1
    while right <= high:
        ans.append(arr[right])
        right+=1
    for i in range(low, high+1):
        arr[i] = ans[i-low]

def mergeSort(arr, low, high):
    if low >= high:
        return
    mid = (low+high)//2
    mergeSort(arr, low, mid)
    mergeSort(arr, mid+1, high)
    merge(arr, low, mid, high)

arr = [3,4,2,1,5,9,6,7,8]
low = 0
high = len(arr) -1
mergeSort(arr, low, high)
print(arr)