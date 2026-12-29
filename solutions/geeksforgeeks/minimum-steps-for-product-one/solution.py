class Solution:
    def makeProductOne(self, arr):
        cost = sum(abs(abs(x)-1) for x in arr)
        if 0 not in arr and sum(x<0 for x in arr)%2: cost += 2
        return cost
