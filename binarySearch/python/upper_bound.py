def upper_bound(nums, target):
    ans = len(nums)
    low = 0
    high = len(nums)-1
    while(low<=high):
        mid = (low+high)//2
        if nums[mid] > target:
            ans = mid
            high = mid-1
        else:
            low = mid+1
            
    return ans

nums = [3,5,8,9,15,19]
target = 9
ans = upper_bound(nums,target)
print(ans)
    