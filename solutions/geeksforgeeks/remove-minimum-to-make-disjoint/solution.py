class Solution:
    def minRemove(self, a, b):
        from collections import Counter
        return sum((Counter(a)&Counter(b)).values())
