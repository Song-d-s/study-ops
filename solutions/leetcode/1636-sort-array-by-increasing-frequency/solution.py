class Solution:
    def frequencySort(self, nums):
        from collections import Counter
        counts = Counter(nums)
        return sorted(nums, key=lambda x: (counts[x], -x))
