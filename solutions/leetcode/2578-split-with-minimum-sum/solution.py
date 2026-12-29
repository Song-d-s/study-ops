class Solution:
    def splitNum(self, num):
        digits = ''.join(sorted(str(num)))
        return int(digits[::2]) + int(digits[1::2])
