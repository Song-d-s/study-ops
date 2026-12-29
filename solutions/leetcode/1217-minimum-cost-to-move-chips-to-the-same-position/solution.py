class Solution:
    def minCostToMoveChips(self, position):
        odd = sum(x % 2 for x in position)
        return min(odd, len(position) - odd)
