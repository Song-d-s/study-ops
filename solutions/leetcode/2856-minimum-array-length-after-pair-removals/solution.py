class Solution:
    def minLengthAfterRemovals(self, nums):
        from collections import Counter
        return max(len(nums)%2,2*max(Counter(nums).values())-len(nums))
