class Solution:
    def countQuadruplets(self, nums):
        triples = [0]*len(nums)
        ans = 0
        for l,x in enumerate(nums):
            less = 0
            for j in range(l):
                if nums[j]<x:
                    ans += triples[j]
                    less += 1
                else:
                    triples[j] += less
        return ans
