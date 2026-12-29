class Solution:
    def longestEqualSubarray(self, nums, k):
        from collections import defaultdict
        positions = defaultdict(list)
        for i,x in enumerate(nums):
            positions[x].append(i)
        best = 0
        for p in positions.values():
            left = 0
            for right,x in enumerate(p):
                while x-p[left]-(right-left)>k:
                    left += 1
                best = max(best,right-left+1)
        return best
