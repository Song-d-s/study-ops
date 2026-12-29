class Solution:
    def findSmallestInteger(self, nums, value):
        from collections import Counter
        counts = Counter(x%value for x in nums)
        for i in range(len(nums)+1):
            r = i%value
            if not counts[r]:
                return i
            counts[r] -= 1
