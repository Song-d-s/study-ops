class Solution:
    def hasGroupsSizeX(self, deck):
        from collections import Counter
        from math import gcd
        return gcd(*Counter(deck).values()) >= 2
