class Solution:
    def minimumTime(self, s):
        n = len(s)
        left = 0
        ans = n
        for i,c in enumerate(s):
            if c=='1':
                left = min(left+2,i+1)
            ans = min(ans,left+n-i-1)
        return ans
