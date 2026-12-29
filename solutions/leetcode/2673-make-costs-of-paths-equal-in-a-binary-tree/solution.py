class Solution:
    def minIncrements(self, n, cost):
        total = 0
        for i in range(n//2-1,-1,-1):
            a,b = cost[2*i+1],cost[2*i+2]
            total += abs(a-b)
            cost[i] += max(a,b)
        return total
