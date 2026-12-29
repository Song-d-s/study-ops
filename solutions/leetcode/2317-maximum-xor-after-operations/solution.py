class Solution:
    def maximumXOR(self, nums):
        result = 0
        for x in nums:
            result |= x
        return result
