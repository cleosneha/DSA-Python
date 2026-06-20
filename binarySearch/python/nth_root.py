def nth_root(n,m):
    low = 1
    high = m
    while low<=high:
        mid = (low+high)//2
        ans = 1
        for _ in range(n):
            ans *= mid
            if ans > m:
                break
            
        if ans == m:
            return mid
        
        elif ans < m:
            low = mid+1
            
        else:
            high = mid - 1
            
    return -1

n,m = 3,27
ans = nth_root(n,m)
print(ans)