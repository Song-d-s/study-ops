class Solution:
    def getFreq(self, x, n):
        counts = [0]*10
        for i in range(1,n+1):
            for d in str(x**i): counts[int(d)] += 1
        return counts
