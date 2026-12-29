class Solution:
    def hasSameDigits(self, s):
        digits = list(map(int,s))
        while len(digits)>2:
            digits = [(a+b)%10 for a,b in zip(digits,digits[1:])]
        return digits[0] == digits[1]
