class Solution:
    def countSpecialNumbers(self, n):
        from functools import cache
        digits = list(map(int,str(n)))
        @cache
        def dp(i,mask,tight):
            if i==len(digits):
                return int(mask!=0)
            ans = 0
            for d in range(digits[i]+1 if tight else 10):
                if mask>>d&1:
                    continue
                nxt = mask|1<<d if mask or d else 0
                ans += dp(i+1,nxt,tight and d==digits[i])
            return ans
        return dp(0,0,True)
