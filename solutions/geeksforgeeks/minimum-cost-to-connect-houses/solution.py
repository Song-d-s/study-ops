class Solution:
    def minCost(self, houses):
        cost = {i:float('inf') for i in range(len(houses))}
        cost[0] = 0
        ans = 0
        while cost:
            i = min(cost,key=cost.get)
            ans += cost.pop(i)
            x,y = houses[i]
            for j in cost:
                a,b = houses[j]
                d = abs(x-a)+abs(y-b)
                if d<cost[j]:
                    cost[j] = d
        return ans
