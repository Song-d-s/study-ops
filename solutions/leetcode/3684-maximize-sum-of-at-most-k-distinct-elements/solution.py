class Solution:
    def maxKDistinct(self, nums, k):
        return sorted(set(nums),reverse=True)[:k]
