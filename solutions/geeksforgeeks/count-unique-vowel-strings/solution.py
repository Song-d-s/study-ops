class Solution:
    def vowelCount(self, s):
        from math import factorial,prod
        counts=[s.count(v) for v in 'aeiou' if v in s]
        return factorial(len(counts))*prod(counts) if counts else 0
