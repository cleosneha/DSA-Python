def longest_subarray(arr,k):
    left = 0
    right = 0
    max_length = 0
    sums = arr[0]
    n = len(arr)
    
    while right < n:
        while left<=right and sums>k:
            sums -= arr[left]
            left = left+1
            
        if sums == k:
            max_length = max(max_length,right-left+1)
            
        right += 1
        if right<n:
            sums = sums + arr[right]
            
    return max_length

nums = [10, 5, 2, 6,1, 1, 9]
k = 15

print(longest_subarray(nums,k))