class Solution:
    def canBeIncreasing(self, nums):
        prev = nums[0]
        removed = False
        for i in range(1,len(nums)):
            if nums[i] <= prev:
                if removed:
                    return False
                removed = True
                if i >= 2 and nums[i] <= nums[i-2]:
                    continue
            prev = nums[i]
        return True
