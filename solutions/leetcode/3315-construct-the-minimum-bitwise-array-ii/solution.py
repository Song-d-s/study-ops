class Solution:
    def minBitwiseArray(self, nums):
        return [x-(((x+1)&-(x+1))>>1) if x%2 else -1 for x in nums]
