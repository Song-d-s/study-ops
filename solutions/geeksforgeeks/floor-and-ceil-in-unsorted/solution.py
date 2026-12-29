class Solution:
    def getFloorAndCeil(self, x, arr):
        return [max((a for a in arr if a<=x),default=-1),min((a for a in arr if a>=x),default=-1)]
