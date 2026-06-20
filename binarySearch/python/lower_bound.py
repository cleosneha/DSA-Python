def lower_bound(nums , target:int):
    ans = len(nums)
    low = 0
    high = len(nums) - 1
    while(low <= high):
        mid = (low+high) // 2
        if nums[mid] >= target:
            ans = mid
            high = mid-1
        else:
            low = mid+1
    return ans

nums = [1,2,2,3,4,6,7]
target = 5
ans = lower_bound(nums,target)
print(ans)