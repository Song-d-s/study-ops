class Solution:
    def countExcellentPairs(self, nums, k):
        from collections import Counter
        freq = Counter(x.bit_count() for x in set(nums))
        ans = 0
        for a,c in freq.items():
            for b,d in freq.items():
                if a+b>=k:
                    ans += c*d
        return ans
