class Solution:
    def destroyTargets(self, nums, space):
        from collections import Counter
        freq = Counter(x%space for x in nums)
        return min(nums,key=lambda x:(-freq[x%space],x))
