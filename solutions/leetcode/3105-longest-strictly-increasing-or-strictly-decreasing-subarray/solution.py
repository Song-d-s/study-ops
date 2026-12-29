class Solution:
    def longestMonotonicSubarray(self, nums):
        inc = dec = best = 1
        for a,b in zip(nums,nums[1:]):
            inc = inc+1 if a<b else 1
            dec = dec+1 if a>b else 1
            best = max(best,inc,dec)
        return best
