class Solution:
    def countCompleteDayPairs(self, hours):
        counts = [0]*24
        total = 0
        for h in hours:
            total += counts[-h%24]
            counts[h%24] += 1
        return total
