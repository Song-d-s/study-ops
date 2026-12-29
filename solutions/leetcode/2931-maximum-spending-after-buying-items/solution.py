class Solution:
    def maxSpending(self, values):
        from itertools import chain
        a = sorted(chain.from_iterable(values))
        return sum(i*v for i,v in enumerate(a,1))
