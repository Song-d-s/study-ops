class Solution:
    def largestPalindrome(self, n, k):
        m = (n+1)//2
        p = [1]
        for _ in range(n):
            p.append(p[-1]*10%k)
        weights = [(p[i]+(p[n-1-i] if 2*i!=n-1 else 0))%k for i in range(m)]
        suffix = [0]*(m+1)
        suffix[m] = 1
        from math import gcd
        g = k
        for i in reversed(range(m)):
            g = gcd(g,weights[i])
            suffix[i] = g
        suffix[m] = k
        half = []
        total = 0
        for i,w in enumerate(weights):
            for d in range(9,-1,-1):
                if (total+d*w)%suffix[i+1]==0:
                    total += d*w
                    half.append(str(d))
                    break
        s = ''.join(half)
        return s+s[::-1][n%2:]
