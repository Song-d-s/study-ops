class Solution:
    def evenOddBit(self, n):
        s = bin(n)[2:][::-1]
        return [s[::2].count('1'),s[1::2].count('1')]
