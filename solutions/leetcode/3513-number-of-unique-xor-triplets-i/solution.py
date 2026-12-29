class Solution:
    def uniqueXorTriplets(self, nums):
        n = len(nums)
        return n if n<3 else 1<<n.bit_length()
