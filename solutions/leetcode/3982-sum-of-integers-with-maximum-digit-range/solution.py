class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        best = -1
        total = 0
        for number in nums:
            digits = str(number)
            spread = ord(max(digits)) - ord(min(digits))
            if spread > best:
                best, total = spread, number
            elif spread == best:
                total += number
        return total
