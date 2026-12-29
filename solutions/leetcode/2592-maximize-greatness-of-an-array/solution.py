class Solution:
    def maximizeGreatness(self, nums):
        nums.sort()
        i = 0
        for x in nums:
            if x>nums[i]:
                i += 1
        return i
