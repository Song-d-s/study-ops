class Solution:
    def minimumDistance(self, nums):
        from collections import defaultdict
        indices = defaultdict(list)
        best = float('inf')
        for i,x in enumerate(nums):
            indices[x].append(i)
            if len(indices[x]) >= 3:
                best = min(best,2*(i-indices[x][-3]))
        return -1 if best == float('inf') else best
