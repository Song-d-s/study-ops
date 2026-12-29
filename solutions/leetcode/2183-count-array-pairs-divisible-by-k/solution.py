class Solution:
    def countPairs(self, nums, k):
        from math import gcd
        from collections import Counter
        count = Counter(gcd(x,k) for x in nums)
        ans = 0
        for a,c in count.items():
            for b,d in count.items():
                if a*b%k==0:
                    ans += c*(d-(a==b))
        return ans//2
