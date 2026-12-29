class Solution:
    def findPrefixScore(self, nums):
        peak = total = 0
        ans = []
        for x in nums:
            peak = max(peak,x)
            total += x+peak
            ans.append(total)
        return ans
