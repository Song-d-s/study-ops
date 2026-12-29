class Solution:
    def countSubMultisets(self, nums, l, r):
        from collections import Counter
        freq = Counter(nums)
        dp = [freq.pop(0,0)+1]+[0]*r
        m = 1000000007
        for x,c in freq.items():
            for j in range(x,r+1):
                dp[j] = (dp[j]+dp[j-x])%m
            d = x*(c+1)
            for j in range(r,d-1,-1):
                dp[j] = (dp[j]-dp[j-d])%m
        return sum(dp[l:])%m
