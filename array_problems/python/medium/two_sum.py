def twoSum(nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        arr = []
        prev_num={}
        n = len(nums)
        for i in range(n):
            req_sum = target - nums[i]
            if req_sum in prev_num:
                arr.append(i)
                arr.append(prev_num[req_sum])
                return arr
            prev_num[nums[i]] = i