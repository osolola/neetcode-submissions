class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for i in range(len(nums)):
            seen[nums[i]] = i
        
        for i, num in enumerate(nums):
            if (target - num in seen) and (i != seen.get(target- num)):
                return [i, seen.get(target - num)]
            

        