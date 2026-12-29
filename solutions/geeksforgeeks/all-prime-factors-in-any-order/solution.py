class Solution:
    def primeFactors(self, n):
        ans = []
        d = 2
        while d*d <= n:
            while n%d == 0:
                ans.append(d)
                n //= d
            d += 1 if d == 2 else 2
        if n > 1:
            ans.append(n)
        return ans
