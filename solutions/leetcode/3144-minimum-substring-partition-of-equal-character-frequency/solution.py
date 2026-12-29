class Solution:
    def minimumSubstringsInPartition(self, s):
        n = len(s)
        dp = [0]+[n]*n
        for i in range(n):
            freq = {}
            peak = 0
            for j in range(i,n):
                c = s[j]
                freq[c] = freq.get(c,0)+1
                peak = max(peak,freq[c])
                if peak*len(freq)==j-i+1:
                    dp[j+1] = min(dp[j+1],dp[i]+1)
        return dp[n]
