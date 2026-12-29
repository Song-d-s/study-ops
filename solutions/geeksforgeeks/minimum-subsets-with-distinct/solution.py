class Solution:
    def minSubsets(self, arr):
        from collections import Counter
        return max(Counter(arr).values())
