class Solution:
    def maxValue(self, nums):
        from itertools import accumulate
        ans = list(accumulate(nums,max))
        low = nums[-1]
        for i in range(len(nums)-2,-1,-1):
            if ans[i]>low:
                ans[i] = ans[i+1]
            low = min(low,nums[i])
        return ans
