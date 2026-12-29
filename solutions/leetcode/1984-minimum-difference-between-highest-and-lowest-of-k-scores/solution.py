class Solution:
    def minimumDifference(self, nums, k):
        a = sorted(nums)
        return min(b-x for x,b in zip(a,a[k-1:]))
