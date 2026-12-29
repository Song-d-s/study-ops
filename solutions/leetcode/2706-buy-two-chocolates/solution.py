class Solution:
    def buyChoco(self, prices, money):
        from heapq import nsmallest
        cost = sum(nsmallest(2,prices))
        return money - cost if money >= cost else money
