class Solution:
    def matrixSum(self, nums):
        return sum(map(max,zip(*map(sorted,nums))))
