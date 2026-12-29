class Solution:
    def minimumScore(self, s, t):
        n,m = len(s),len(t)
        suffix = [m]*(n+1)
        j = m
        for i in range(n-1,-1,-1):
            if j and s[i]==t[j-1]:
                j -= 1
            suffix[i] = j
        ans = j
        j = 0
        for i,c in enumerate(s):
            if j<m and c==t[j]:
                j += 1
            ans = min(ans,max(0,suffix[i+1]-j))
        return ans
