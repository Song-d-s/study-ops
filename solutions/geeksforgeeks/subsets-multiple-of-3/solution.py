class Solution:
    def findGroups(self, arr):
        from math import comb
        c = [0]*3
        for x in arr: c[x%3] += 1
        a,b,d = c
        return comb(a,2)+b*d*(1+a)+sum(comb(x,3) for x in c)
