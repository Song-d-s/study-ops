class Solution:
    def minCost(self, nums, x):
        best = nums[:]
        result = sum(nums)
        for i in range(1,len(nums)):
            if i*x>=result:
                break
            best = list(map(min,best,nums[i:]+nums[:i]))
            result = min(result,sum(best)+i*x)
        return result
