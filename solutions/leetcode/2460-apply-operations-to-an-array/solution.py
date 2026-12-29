class Solution:
    def applyOperations(self, nums):
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1]:
                nums[i] *= 2
                nums[i+1] = 0
        values = [x for x in nums if x]
        return values + [0]*(len(nums)-len(values))
