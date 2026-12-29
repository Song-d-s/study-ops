class Solution:
    def countSubarrays(self, nums, k):
        from collections import Counter
        dp = Counter()
        ans = 0
        for x in nums:
            nxt = Counter({x:1})
            for v,c in dp.items():
                nxt[v&x] += c
            ans += nxt[k]
            dp = nxt
        return ans
