class Solution:
    def countGood(self, nums, k):
        from collections import Counter
        counts = Counter()
        left = pairs = ans = 0
        for x in nums:
            pairs += counts[x]
            counts[x] += 1
            while pairs>=k:
                y = nums[left]
                counts[y] -= 1
                pairs -= counts[y]
                left += 1
            ans += left
        return ans
