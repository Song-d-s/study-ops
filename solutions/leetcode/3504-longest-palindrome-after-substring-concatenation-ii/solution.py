class Solution:
    def longestPalindrome(self, s, t):
        def pal(a):
            n = len(a)
            dp = [0]*(n+1)
            for i in range(2*n-1):
                l,r = i//2,(i+1)//2
                while l>=0 and r<n and a[l]==a[r]:
                    dp[l] = max(dp[l],r-l+1)
                    l -= 1
                    r += 1
            return dp
        t = t[::-1]
        a,b = pal(s),pal(t)
        best = max(max(a),max(b))
        dp = [0]*(len(t)+1)
        for i,c in enumerate(s,1):
            for j in range(len(t),0,-1):
                if c==t[j-1]:
                    dp[j] = dp[j-1]+2
                    best = max(best,dp[j]+max(a[i],b[j]))
                else:
                    dp[j] = 0
        return best
