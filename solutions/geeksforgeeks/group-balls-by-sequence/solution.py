class Solution:
    def validgroup(self, arr, k):
        from collections import Counter
        if len(arr)%k: return False
        f=Counter(arr)
        for x in sorted(f):
            count=f[x]
            if count:
                for y in range(x,x+k):
                    if f[y]<count: return False
                    f[y]-=count
        return True
