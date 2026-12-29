class Solution:
    def beautifulSubarrays(self, nums):
        counts = {0:1}
        prefix = ans = 0
        for x in nums:
            prefix ^= x
            seen = counts.get(prefix,0)
            ans += seen
            counts[prefix] = seen+1
        return ans
