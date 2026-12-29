class Solution:
    def maxFrequency(self, nums, k, numOperations):
        from collections import Counter
        freq = Counter(nums)
        delta = Counter()
        for x,v in freq.items():
            delta[x-k] += v
            delta[x+k+1] -= v
            delta[x] += 0
        ans = active = 0
        for x in sorted(delta):
            active += delta[x]
            ans = max(ans,min(active,freq[x]+numOperations))
        return ans
