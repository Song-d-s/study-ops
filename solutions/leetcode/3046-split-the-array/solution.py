class Solution:
    def isPossibleToSplit(self, nums):
        from collections import Counter
        return max(Counter(nums).values()) <= 2
