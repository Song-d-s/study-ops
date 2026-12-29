class Solution:
    def flipgame(self,fronts,backs):
        bad={x for x,y in zip(fronts,backs) if x==y}
        return min(set(fronts+backs)-bad,default=0)
