class FloorCeilValue:
    def find_floor(self, nums, target):
        low = 0
        high = len(nums) - 1
        ans = -1
        
        while low<= high:
            mid = (low + high)//2
            if nums[mid] <= target:
                ans = nums[mid]
                low =mid+1
            else:
                high = mid - 1
                
        return ans
    
    def find_ceil(self , nums, target):
        low = 0
        high = len(nums)-1
        ans = -1
        while low<=high:
            mid = (low+high)//2
            if nums[mid] >=target:
                ans = nums[mid]
                high = mid-1
            else:
                low = mid+1
        return ans
    
    def get_floor_and_ceil(self, arr, x):
        floor = self.find_floor(arr, x)
        ceil = self.find_ceil(arr, x)
        return floor, ceil
    
nums = [3,4,4,7,8,10]
target = 5
finder = FloorCeilValue()
f,c = finder.get_floor_and_ceil(nums,target)
print(f,c)
                
        