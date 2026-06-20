def leader(arr):
    n = len(arr)
    ans = []
    if n==0:
        return ans
    max_val = arr[n-1]
    ans.append(max_val)
    for i in range(n-2, -1, -1):
        if arr[i] > max_val:
            max_val = arr[i]
            ans.append(max_val)
            
    ans.reverse()
    return ans

arr = [10, 22, 12, 3, 0, 6]  
ans = leader(arr)
print(ans)