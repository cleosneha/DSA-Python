# arr - matrix row
# n - number of columns
# x - element to search
# find lower bound - smallest indes where the value >= x
def lower_bound(arr,n,x):
    low = 0
    high = n-1
    ans = n
    while low<=high:
        mid = (low+high)//2
        if arr[mid]>=x:
            ans = mid
            high = mid-1
        else:
            low = mid+1
    return ans

def find_max_one(matrix,n,m):
    cnt_max = 0
    ans = -1
    
    for i in range(n):
        ones = m - lower_bound(matrix[i] , m , 1)
        if ones>cnt_max:
            cnt_max = ones
            ans = i
    return ans

matrix = [[0,0, 1], [1, 1,1], [0, 0, 0]]
n, m = 3, 3

ans = find_max_one(matrix,n,m)
print(ans)