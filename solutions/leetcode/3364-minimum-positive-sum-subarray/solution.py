class Solution:
    def minimumSumSubarray(self, nums, l, r):
        from itertools import accumulate
        sums = list(accumulate(nums,initial=0))
        return min((sums[j]-sums[i] for i in range(len(nums)) for j in range(i+l,min(i+r,len(nums))+1) if sums[j]>sums[i]), default=-1)
