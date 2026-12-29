class Solution:
    def minimizeArrayValue(self, nums):
        total = best = 0
        for i,x in enumerate(nums,1):
            total += x
            best = max(best,(total+i-1)//i)
        return best
