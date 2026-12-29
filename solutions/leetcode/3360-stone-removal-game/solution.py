class Solution:
    def canAliceWin(self, n):
        take = 10
        while take and n >= take:
            n -= take
            take -= 1
        return take%2 == 1
