class Solution:
    def findKOr(self, nums, k):
        result = 0
        for i in range(max(nums).bit_length()):
            if sum((x>>i)&1 for x in nums) >= k:
                result |= 1<<i
        return result
