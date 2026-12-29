class Solution:
    def alternateDigitSum(self, n):
        return sum(int(c) if i%2 == 0 else -int(c) for i,c in enumerate(str(n)))
