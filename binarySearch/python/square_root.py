def find_square_root(num):
    low = 1
    high = num
    ans = -1
    while low <= high:
        mid = (low + high)//2
        if mid * mid == num:
            return mid
        elif mid*mid > num:
            high = mid - 1
        else:
            ans = mid
            low = mid + 1
    
    return ans

num = 15
ans = find_square_root(num)
print(ans)