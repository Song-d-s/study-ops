class Solution:
    def findNonMinOrMax(self, nums):
        return sorted(nums[:3])[1] if len(nums)>2 else -1
