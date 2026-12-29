class Solution:
    def countGoodIntegers(self, n, k):
        from math import factorial
        from collections import Counter
        m = (n+1)//2
        seen = set()
        ans = 0
        for x in range(10**(m-1),10**m):
            s = str(x)
            s += s[::-1][n%2:]
            if int(s)%k:
                continue
            key = ''.join(sorted(s))
            if key not in seen:
                seen.add(key)
                c = Counter(s)
                ways = (n-c['0'])*factorial(n-1)
                for v in c.values():
                    ways //= factorial(v)
                ans += ways
        return ans
