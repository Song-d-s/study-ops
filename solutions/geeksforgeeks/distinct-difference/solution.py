class Solution:
    def getDistinctDifference(self, arr):
        from collections import Counter
        r = Counter(arr)
        l = set()
        a = []
        for x in arr:
            r[x] -= 1
            if not r[x]: del r[x]
            a.append(len(l)-len(r))
            l.add(x)
        return a
