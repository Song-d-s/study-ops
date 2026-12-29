class Solution:
    def findUniquePair(self, arr):
        v = 0
        for x in arr: v ^= x
        bit = v & -v
        a = 0
        for x in arr:
            if x & bit: a ^= x
        return sorted([a,a^v])
