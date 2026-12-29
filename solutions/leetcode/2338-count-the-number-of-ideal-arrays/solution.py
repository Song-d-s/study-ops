class Solution:
    def idealArrays(self, n, maxValue):
        from math import comb
        m = 1000000007
        ans = 0
        for x in range(1,maxValue+1):
            p = 2
            ways = 1
            while p*p<=x:
                e = 0
                while x%p==0:
                    x //= p
                    e += 1
                if e:
                    ways *= comb(n+e-1,e)
                p += 1
            if x>1:
                ways *= n
            ans = (ans+ways)%m
        return ans
