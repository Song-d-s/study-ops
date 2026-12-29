class Solution:
    def maximumOr(self, nums, k):
        suffix = [0]*(len(nums)+1)
        for i in range(len(nums)-1,-1,-1):
            suffix[i] = suffix[i+1]|nums[i]
        prefix = best = 0
        for i,x in enumerate(nums):
            best = max(best,prefix|(x<<k)|suffix[i+1])
            prefix |= x
        return best
