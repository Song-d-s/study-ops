class Solution:
    def continuousSubarrays(self, nums):
        from collections import Counter
        freq = Counter()
        left = total = 0
        for right,x in enumerate(nums):
            freq[x] += 1
            while max(freq)-min(freq)>2:
                y = nums[left]
                freq[y] -= 1
                if not freq[y]:
                    del freq[y]
                left += 1
            total += right-left+1
        return total
