class Solution:
    def validDigit(self, n, x):
        s, digit = str(n), str(x)
        return s[0] != digit and digit in s
