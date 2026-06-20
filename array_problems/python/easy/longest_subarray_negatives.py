def longest_subarray(arr,key):
    curr_sum = 0
    prefix_sum = {}
    max_len = 0
    
    n = len(arr)
    
    for i in range(n):
        curr_sum += arr[i]
        
        if curr_sum == key:
            max_len = i+1
            
        if curr_sum-key in prefix_sum:
            length = i - prefix_sum[curr_sum - key]
            max_len = max(length , max_len)
        
        if curr_sum not in prefix_sum:
            prefix_sum[curr_sum] = i
            
    return max_len

arr = [10,5,2,7,1,9]
max_length = longest_subarray(arr, 15)
print(max_length)