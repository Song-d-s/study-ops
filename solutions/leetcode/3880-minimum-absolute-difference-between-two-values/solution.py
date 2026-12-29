class Solution:
    def minAbsoluteDifference(self, nums):
        last = {}
        best = len(nums)
        for i,x in enumerate(nums):
            if x == 0:
                continue
            if 3-x in last:
                best = min(best,i-last[3-x])
            last[x] = i
        return best if best < len(nums) else -1
