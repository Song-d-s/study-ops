class Solution:
    def minimumDifference(self, nums, k):
        cur = set()
        best = float('inf')
        for x in nums:
            cur = {x}|{x|y for y in cur}
            best = min(best,min(abs(v-k) for v in cur))
        return best
