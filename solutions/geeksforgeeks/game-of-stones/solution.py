class Solution:
    def stoneGame(self, n):
        return n%7 not in (0,2)
