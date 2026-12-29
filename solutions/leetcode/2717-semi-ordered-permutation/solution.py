class Solution:
    def semiOrderedPermutation(self, nums):
        n = len(nums)
        i, j = nums.index(1), nums.index(n)
        return i+n-1-j-int(i>j)
