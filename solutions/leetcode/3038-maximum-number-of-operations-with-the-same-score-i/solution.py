class Solution:
    def maxOperations(self, nums):
        target = nums[0]+nums[1]
        count = 0
        for a,b in zip(nums[::2],nums[1::2]):
            if a+b != target:
                break
            count += 1
        return count
