class Solution:
    def subarraySum(self, nums):
        from itertools import accumulate
        prefix = list(accumulate(nums,initial=0))
        return sum(prefix[i+1]-prefix[max(0,i-x)] for i,x in enumerate(nums))
