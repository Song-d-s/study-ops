class Solution:
    def longestSubseq(self, arr):
        arr.sort()
        dp = [1]*len(arr)
        for i,x in enumerate(arr):
            for j in range(i):
                if x%arr[j]==0:
                    dp[i] = max(dp[i],dp[j]+1)
        best = max(dp)
        return best if best>1 else -1
