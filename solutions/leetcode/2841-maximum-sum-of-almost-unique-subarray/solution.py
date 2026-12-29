class Solution:
    def maxSum(self, nums, m, k):
        from collections import Counter
        freq = Counter()
        total = best = 0
        for i,x in enumerate(nums):
            freq[x] += 1
            total += x
            if i>=k:
                y = nums[i-k]
                total -= y
                freq[y] -= 1
                if not freq[y]:
                    del freq[y]
            if i>=k-1 and len(freq)>=m:
                best = max(best,total)
        return best
