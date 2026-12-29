class Solution:
    def maximumCount(self, nums):
        from bisect import bisect_left, bisect_right
        return max(bisect_left(nums,0),len(nums)-bisect_right(nums,0))
