class Solution:
    def countNumbers(self, l, r, b):
        from math import comb
        def count(n):
            if n<0:
                return 0
            a = []
            while n:
                a.append(n%b)
                n //= b
            ans = prev = 0
            for i in reversed(range(len(a))):
                for d in range(prev,a[i]):
                    ans += comb(i+b-d-1,i)
                if a[i]<prev:
                    return ans
                prev = a[i]
            return ans+1
        return (count(int(r))-count(int(l)-1))%1000000007
