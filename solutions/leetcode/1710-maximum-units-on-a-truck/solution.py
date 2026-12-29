class Solution:
    def maximumUnits(self, boxTypes, truckSize):
        total = 0
        for n, units in sorted(boxTypes, key=lambda p:-p[1]):
            take = min(n, truckSize)
            total += take * units
            truckSize -= take
            if not truckSize:
                break
        return total
