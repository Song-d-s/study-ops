class Solution:
    def maximumSubarraySum(self, nums, k):
        low = {}
        total = 0
        best = float('-inf')
        for v in nums:
            low[v] = min(low.get(v,total),total)
            total += v
            for x in (v-k,v+k):
                if x in low:
                    best = max(best,total-low[x])
        return best if best!=float('-inf') else 0
