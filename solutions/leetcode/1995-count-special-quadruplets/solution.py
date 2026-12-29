class Solution:
    def countQuadruplets(self, nums):
        from collections import Counter
        diffs = Counter()
        total = 0
        for b in range(len(nums)-3,0,-1):
            c = b+1
            for d in range(c+1,len(nums)):
                diffs[nums[d]-nums[c]] += 1
            for a in range(b):
                total += diffs[nums[a]+nums[b]]
        return total
