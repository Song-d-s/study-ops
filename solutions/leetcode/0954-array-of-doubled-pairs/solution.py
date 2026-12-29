class Solution:
    def canReorderDoubled(self,arr):
        from collections import Counter
        c=Counter(arr)
        if c[0]%2: return False
        for x in sorted(c,key=abs):
            if c[x]>c[2*x]: return False
            c[2*x]-=c[x]
        return True
