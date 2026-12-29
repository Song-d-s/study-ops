class Solution:
    def separateDigits(self, nums):
        return [int(digit) for x in nums for digit in str(x)]
