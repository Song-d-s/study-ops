class Solution:
    def beautifulNumbers(self, l, r):
        from functools import cache
        def count(n):
            digits = list(map(int,str(n)))
            @cache
            def dp(i,s,p,tight):
                if i==len(digits):
                    return int(s>0 and p%s==0)
                limit = digits[i] if tight else 9
                total = 0
                for d in range(limit+1):
                    total += dp(i+1,s+d,p*d if s or d else 1,tight and d==limit)
                return total
            return dp(0,0,1,True)
        return count(r)-count(l-1)
