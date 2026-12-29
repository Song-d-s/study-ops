class Solution:
    def maxIceCream(self,costs,coins):
        for i,c in enumerate(sorted(costs)):
            if c>coins: return i
            coins-=c
        return len(costs)
