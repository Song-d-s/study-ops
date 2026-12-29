class Solution:
    def minimumLines(self, stockPrices):
        stockPrices.sort()
        lines = 0
        prev = None
        for (x,y),(a,b) in zip(stockPrices,stockPrices[1:]):
            dx,dy = a-x,b-y
            if prev is None or prev[0]*dy!=prev[1]*dx:
                lines += 1
            prev = dx,dy
        return lines
