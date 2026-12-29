class Solution:
    def maxBalancedShipments(self, weight):
        peak = count = 0
        for x in weight:
            if x<peak:
                count += 1
                peak = 0
            else:
                peak = x
        return count
