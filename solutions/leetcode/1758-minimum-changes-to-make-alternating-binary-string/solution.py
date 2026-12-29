class Solution:
    def minOperations(self, s):
        flips = sum(i % 2 != int(c) for i,c in enumerate(s))
        return min(flips, len(s)-flips)
