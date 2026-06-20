def nse(arr):
    n = len(arr)
    nse = [-1] * n
    stack = []
    
    for i in range(n-1, -1,-1): 
        num = arr[i]
        while stack and stack[-1] >= num:
            stack.pop()
        
        if stack:
            nse[i] = stack[-1]
        else:
            nse[i] = -1
        
        stack.append(num)
    
    return nse

arr = [1, 3, 2, 4]
print(nse(arr))        
