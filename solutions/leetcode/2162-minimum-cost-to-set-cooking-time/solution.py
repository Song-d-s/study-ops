class Solution:
    def minCostSetTime(self, startAt, moveCost, pushCost, targetSeconds):
        best = float('inf')
        for minutes in range(100):
            seconds = targetSeconds-60*minutes
            if 0<=seconds<=99:
                prev = str(startAt)
                cost = 0
                for digit in str(minutes*100+seconds):
                    cost += pushCost+moveCost*(prev!=digit)
                    prev = digit
                best = min(best,cost)
        return best
