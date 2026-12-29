class Solution:
    def gcdValues(self, nums, queries):
        from collections import Counter
        from itertools import accumulate
        from bisect import bisect_right
        m = max(nums)
        c = Counter(nums)
        freq = [c[i] for i in range(m+1)]
        exact = [0]*(m+1)
        for i in range(m,0,-1):
            n = sum(freq[i::i])
            exact[i] = n*(n-1)//2-sum(exact[2*i::i])
        p = list(accumulate(exact))
        return [bisect_right(p,x) for x in queries]
