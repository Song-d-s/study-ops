class Solution:
    def countMaxOrSubsets(self, nums):
        counts = {0:1}
        for x in nums:
            for mask,count in list(counts.items()):
                counts[mask|x] = counts.get(mask|x,0)+count
        return counts[max(counts)]
