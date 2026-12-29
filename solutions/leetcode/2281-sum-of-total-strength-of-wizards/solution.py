class Solution:
    def totalStrength(self, strength):
        from itertools import accumulate
        m = 1000000007
        p = list(accumulate(accumulate(strength,initial=0),initial=0))
        stack = [-1]
        ans = 0
        for r,x in enumerate(strength+[0]):
            while stack[-1]>=0 and strength[stack[-1]]>=x:
                i = stack.pop()
                l = stack[-1]
                a = (p[r+1]-p[i+1])*(i-l)
                b = (p[i+1]-p[l+1])*(r-i)
                ans += strength[i]*(a-b)
            stack.append(r)
        return ans%m
