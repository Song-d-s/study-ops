class Solution:
    def duplicateNumbersXOR(self, nums):
        seen = set()
        ans = 0
        for x in nums:
            if x in seen:
                ans ^= x
            seen.add(x)
        return ans
