class Solution:
    def closestCost(self,baseCosts,toppingCosts,target):
        options=set(baseCosts)
        for x in toppingCosts:
            for _ in range(2):
                options.update({a+x for a in options if a<target})
        return min(options,key=lambda a:(abs(a-target),a))
