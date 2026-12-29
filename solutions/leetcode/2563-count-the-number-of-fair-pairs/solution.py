class Solution:
    def countFairPairs(self, nums, lower, upper):
        from bisect import bisect_left,bisect_right
        nums.sort()
        return sum(bisect_right(nums,upper-x,i+1)-bisect_left(nums,lower-x,i+1) for i,x in enumerate(nums))
