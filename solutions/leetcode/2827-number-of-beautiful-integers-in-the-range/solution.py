class Solution:
    def numberOfBeautifulIntegers(self, low, high, k):
        from functools import cache
        def count(n):
            s = str(n)
            @cache
            def dp(i,d,r,tight,started):
                if i==len(s):
                    return int(started and not d and not r)
                ans = 0
                limit = int(s[i]) if tight else 9
                for x in range(limit+1):
                    active = started or x!=0
                    change = (1 if x%2 else -1) if active else 0
                    ans += dp(i+1,d+change,(10*r+x)%k,tight and x==limit,active)
                return ans
            return dp(0,0,0,True,False)
        return count(high)-count(low-1)
