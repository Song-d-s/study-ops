class Solution:
    def evenNumberBitwiseORs(self, nums):
        ans = 0
        for x in nums:
            if x%2 == 0:
                ans |= x
        return ans
