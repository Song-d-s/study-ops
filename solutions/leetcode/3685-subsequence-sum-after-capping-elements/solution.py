class Solution:
    def subsequenceSumAfterCapping(self, nums, k):
        from collections import Counter
        count = Counter(nums)
        bits = 1
        limit = (1<<(k+1))-1
        remaining = len(nums)
        ans = []
        for cap in range(1,len(nums)+1):
            ans.append(any(bits>>(k-cap*i)&1 for i in range(min(remaining,k//cap)+1)))
            for _ in range(count[cap]):
                bits |= (bits<<cap)&limit
            remaining -= count[cap]
        return ans
