class Solution:
    def minOperations(self, nums):
        return int(len(set(nums)) > 1)
