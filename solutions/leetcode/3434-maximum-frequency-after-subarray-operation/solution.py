class Solution:
    def maxFrequency(self, nums, k):
        gains = {}
        count = best = 0
        for x in nums:
            if x==k:
                count += 1
            else:
                gains[x] = max(count,gains.get(x,0))+1
                best = max(best,gains[x]-count)
        return count+best
