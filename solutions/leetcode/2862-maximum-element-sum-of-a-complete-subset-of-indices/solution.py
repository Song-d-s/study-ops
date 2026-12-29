class Solution:
    def maximumSum(self, nums):
        best = 0
        for i in range(1,len(nums)+1):
            j = 1
            total = 0
            while i*j*j<=len(nums):
                total += nums[i*j*j-1]
                j += 1
            best = max(best,total)
        return best
