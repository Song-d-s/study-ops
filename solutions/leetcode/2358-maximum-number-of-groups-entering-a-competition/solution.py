class Solution:
    def maximumGroups(self, grades):
        from math import isqrt
        return (isqrt(8*len(grades)+1)-1)//2
