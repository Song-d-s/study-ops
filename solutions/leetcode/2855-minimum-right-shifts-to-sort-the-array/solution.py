class Solution:
    def minimumRightShifts(self, nums):
        p = nums.index(min(nums))
        if nums[p:]+nums[:p] != sorted(nums):
            return -1
        return (-p)%len(nums)
