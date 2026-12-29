class Solution:
    def solveWordWrap(self, arr, k):
        n = len(arr)
        dp = [float('inf')]*n+[0]
        for i in range(n-1,-1,-1):
            left = k+1
            for j in range(i,n):
                left -= arr[j]+1
                if left<0: break
                dp[i] = min(dp[i],0 if j==n-1 else left*left+dp[j+1])
        return dp[0]
